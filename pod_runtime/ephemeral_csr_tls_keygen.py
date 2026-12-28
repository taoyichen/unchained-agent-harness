"""
Node P1: Ephemeral RAM ECDSA P-256 TLS Keygen & Public PKCS#10 CSR Emitter.

Generates the Pod's TLS private key strictly inside RAM tmpfs (`0400`), emits a public
PKCS#10 CSR (`PodPublicPkcs10CsrPacket` ASN.1 DER), and validates that the Browser
WebCrypto-signed leaf certificate has `CA:FALSE`, `extendedKeyUsage=serverAuth` ONLY,
and covers `IP:<dynamic_pod_ipv4>` (`0` `CA:TRUE` signing keys ever enter the Pod!).
"""

from __future__ import annotations

import ipaddress
from pathlib import Path
import stat

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID

from open_contract_verifier import CanonicalBijectionCodec, ClosedContractViolationError


class EphemeralPodRamTlsKeyManager:
    """Manages Node P1 ephemeral RAM TLS keypair and enforces `CA:FALSE, serverAuth` leaf invariants."""

    def __init__(self, asn1_contract_source: str, ram_tls_directory: Path) -> None:
        self.der_codec = CanonicalBijectionCodec(asn1_contract_source, "der")
        self.ram_tls_directory = ram_tls_directory
        self.private_key_path = self.ram_tls_directory / "server.key"
        self.certificate_chain_path = self.ram_tls_directory / "server-chain.pem"
        self._private_key: ec.EllipticCurvePrivateKey | None = None

    def generate_ram_keypair_and_public_csr(self, dynamic_pod_ipv4_text: str) -> tuple[bytes, bytes]:
        """Generates `server.key` (`0400`) in RAM and returns `(csr_pem_bytes, csr_packet_der_bytes)`."""
        parsed_ipv4 = ipaddress.IPv4Address(dynamic_pod_ipv4_text)
        self.ram_tls_directory.mkdir(parents=True, exist_ok=True)
        self.ram_tls_directory.chmod(0o700)

        private_key = ec.generate_private_key(ec.SECP256R1())
        self._private_key = private_key

        if self.private_key_path.exists():
            self.private_key_path.chmod(0o600)
        self.private_key_path.write_bytes(
            private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption(),
            )
        )
        self.private_key_path.chmod(0o400)

        mode_bits = stat.S_IMODE(self.private_key_path.stat().st_mode)
        if mode_bits != 0o400:
            raise ClosedContractViolationError(f"Expected 0400 on {self.private_key_path}, got {oct(mode_bits)}")

        csr = (
            x509.CertificateSigningRequestBuilder()
            .subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, f"pod-{parsed_ipv4}")]))
            .add_extension(x509.SubjectAlternativeName([x509.IPAddress(parsed_ipv4)]), critical=False)
            .sign(private_key, hashes.SHA256())
        )
        csr_pem_bytes = csr.public_bytes(serialization.Encoding.PEM)
        public_key_der = private_key.public_key().public_bytes(
            encoding=serialization.Encoding.DER,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        )
        csr_packet_der = self.der_codec.encode_canonical(
            "PodPublicPkcs10CsrPacket",
            {
                "requestedIpv4Octets": parsed_ipv4.packed,
                "ecdsaP256PublicKeyDer": public_key_der,
            },
        )
        return csr_pem_bytes, csr_packet_der

    def bind_verified_ca_false_server_auth_leaf(
        self,
        certificate_chain_pem_bytes: bytes,
        expected_ipv4_text: str,
    ) -> bytes:
        """
        Verifies the uploaded leaf certificate:
          1. Matches the RAM-generated public key,
          2. Has `BasicConstraints(ca=False)` (`CA:TRUE` strictly rejected!),
          3. Has `ExtendedKeyUsage == [SERVER_AUTH]` (`CLIENT_AUTH` strictly rejected!),
          4. Covers `IP:<expected_ipv4_text>` in `SubjectAlternativeName`.
        Emits `SignedCaFalseServerAuthLeafPacket` (`20.49 bits`) bind signal to Node P2.
        """
        if self._private_key is None:
            raise ClosedContractViolationError("RAM TLS keypair has not been generated yet.")
        certificates = x509.load_pem_x509_certificates(certificate_chain_pem_bytes)
        if not certificates:
            raise ClosedContractViolationError("Empty certificate chain uploaded to Node P1.")
        leaf_cert = certificates[0]

        basic_constraints = leaf_cert.extensions.get_extension_for_class(x509.BasicConstraints).value
        if basic_constraints.ca is not False:
            raise ClosedContractViolationError("Security violation: Pod leaf certificate MUST have CA:FALSE!")

        extended_usage = list(leaf_cert.extensions.get_extension_for_class(x509.ExtendedKeyUsage).value)
        if extended_usage != [ExtendedKeyUsageOID.SERVER_AUTH]:
            raise ClosedContractViolationError(
                f"Security violation: Pod leaf ExtendedKeyUsage must be strictly [serverAuth], got {extended_usage}!"
            )

        san = leaf_cert.extensions.get_extension_for_class(x509.SubjectAlternativeName).value
        expected_ip = ipaddress.IPv4Address(expected_ipv4_text)
        if expected_ip not in san.get_values_for_type(x509.IPAddress):
            raise ClosedContractViolationError(f"Leaf certificate SAN does not cover IP {expected_ip}!")

        expected_pub_der = self._private_key.public_key().public_bytes(
            serialization.Encoding.DER,
            serialization.PublicFormat.SubjectPublicKeyInfo,
        )
        leaf_pub_der = leaf_cert.public_key().public_bytes(
            serialization.Encoding.DER,
            serialization.PublicFormat.SubjectPublicKeyInfo,
        )
        if leaf_pub_der != expected_pub_der:
            raise ClosedContractViolationError("Leaf certificate public key does not match Node P1 RAM key!")

        self.certificate_chain_path.write_bytes(certificate_chain_pem_bytes)
        validity_minutes = max(
            1,
            min(
                360,
                int((leaf_cert.not_valid_after_utc - leaf_cert.not_valid_before_utc).total_seconds() // 60),
            ),
        )
        return self.der_codec.encode_canonical(
            "SignedCaFalseServerAuthLeafPacket",
            {
                "enforcedLeafRole": "serverAuthNonCaLeafOnly",
                "validityMinutes": validity_minutes,
                "publicCertificateChainBytes": min(4096, len(certificate_chain_pem_bytes)),
            },
        )
