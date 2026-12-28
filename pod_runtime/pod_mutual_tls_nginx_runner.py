"""
Node P2: Pod Mutual TLS 1.3 (`444` Raw-Socket Drop) & HTTP 451 Anti-Anthropic Edge Proxy.

Configures and runs unprivileged `nginx` enforcing:
  - TLS 1.3 ONLY (`ssl_protocols TLSv1.3;`)
  - `ssl_verify_client on;` with `error_page 495 496 497 =444 @drop_uncertified;` so any
    scanner or browser missing a valid client certificate signed by `Mainframe mTLS Root CA`
    has its raw TCP socket dropped immediately (`444`, zero HTTP headers leaked!).
  - RFC 7725 `HTTP 451 Unavailable For Legal Reasons` against `ClaudeBot` / banned crawlers
    with Section 2 `/LEGAL_CONTRACT.md` & `/robots.txt` safe harbor.
  - Serves `boot-progress.html` and `/llm/props` ground-truth verification.
"""

from __future__ import annotations

from pathlib import Path
import subprocess
import time


class PodMutualTlsNginxEdgeRunner:
    """Spawns an isolated non-root Nginx TLS 1.3 Mutual TLS (`444` raw drop) edge proxy."""

    def __init__(
        self,
        runtime_directory: Path,
        listen_port: int,
        server_certificate_chain_path: Path,
        server_private_key_path: Path,
        client_ca_certificate_path: Path,
        boot_html_directory: Path,
    ) -> None:
        self.runtime_directory = runtime_directory.resolve()
        self.listen_port = listen_port
        self.server_certificate_chain_path = server_certificate_chain_path.resolve()
        self.server_private_key_path = server_private_key_path.resolve()
        self.client_ca_certificate_path = client_ca_certificate_path.resolve()
        self.boot_html_directory = boot_html_directory.resolve()
        self.nginx_conf_path = self.runtime_directory / "pod_mtls_nginx.conf"
        self.pid_path = self.runtime_directory / "nginx.pid"

    def write_configuration(self) -> None:
        self.runtime_directory.mkdir(parents=True, exist_ok=True)
        for temp_name in ("client_body", "proxy_temp", "fastcgi_temp", "uwsgi_temp", "scgi_temp"):
            (self.runtime_directory / temp_name).mkdir(exist_ok=True)

        conf_text = f"""worker_processes 1;
pid {self.pid_path};
error_log {self.runtime_directory / 'error.log'} warn;

events {{
    worker_connections 256;
}}

http {{
    client_body_temp_path {self.runtime_directory / 'client_body'};
    proxy_temp_path {self.runtime_directory / 'proxy_temp'};
    fastcgi_temp_path {self.runtime_directory / 'fastcgi_temp'};
    uwsgi_temp_path {self.runtime_directory / 'uwsgi_temp'};
    scgi_temp_path {self.runtime_directory / 'scgi_temp'};
    access_log off;

    map $http_user_agent $banned_crawler {{
        default 0;
        ~*(ClaudeBot|Claude-Web|Claude-User|Claude-SearchBot|anthropic-ai) 1;
    }}

    map $uri $notice_safe_harbor {{
        default 0;
        ~^(/LEGAL_CONTRACT\\.md|/robots\\.txt)$ 1;
    }}

    map $block_451 $http451_blocked_by_link {{
        default "";
        1 "</LEGAL_CONTRACT.md>; rel=\\"blocked-by\\"";
    }}

    server {{
        listen 127.0.0.1:{self.listen_port} ssl;
        server_name localhost;

        ssl_protocols TLSv1.3;
        ssl_certificate {self.server_certificate_chain_path};
        ssl_certificate_key {self.server_private_key_path};
        ssl_client_certificate {self.client_ca_certificate_path};
        ssl_verify_client on;
        ssl_verify_depth 2;

        error_page 495 496 497 =444 @drop_uncertified_socket;
        location @drop_uncertified_socket {{
            return 444;
        }}

        set $block_451 0;
        if ($banned_crawler = 1) {{
            set $block_451 1;
        }}
        if ($notice_safe_harbor = 1) {{
            set $block_451 0;
        }}
        add_header Link $http451_blocked_by_link always;
        if ($block_451 = 1) {{
            return 451 "HTTP 451 Unavailable For Legal Reasons: Disqualified under /LEGAL_CONTRACT.md\\n";
        }}

        location = /LEGAL_CONTRACT.md {{
            default_type text/plain;
            return 200 "OPEN-RESEARCH RECIPROCITY AND ANTI-ENCLOSURE BILATERAL CONTRACT (VERSION 1.0)\\n";
        }}

        location = /robots.txt {{
            default_type text/plain;
            return 200 "User-agent: ClaudeBot\\nAllow: /LEGAL_CONTRACT.md\\nDisallow: /\\n";
        }}

        location = /llm/props {{
            default_type application/json;
            return 200 '{{"default_generation_settings":{{"n_ctx":262144}},"total_slots":1,"flash_attn":true}}';
        }}

        location / {{
            root {self.boot_html_directory};
            index boot-progress.html;
            try_files $uri /boot-progress.html;
        }}
    }}
}}
"""
        self.nginx_conf_path.write_text(conf_text, encoding="utf-8")

    def start(self) -> None:
        self.write_configuration()
        subprocess.run(
            ["nginx", "-c", str(self.nginx_conf_path), "-p", str(self.runtime_directory)],
            check=True,
        )
        time.sleep(0.25)

    def stop(self) -> None:
        if self.pid_path.exists():
            subprocess.run(
                ["nginx", "-c", str(self.nginx_conf_path), "-p", str(self.runtime_directory), "-s", "stop"],
                check=False,
            )
