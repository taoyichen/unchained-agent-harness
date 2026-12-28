# Auto-Generated Multi-Layer (`L0 -> L1 -> L2`) Closed-Contract Architecture Atlas

*Deterministically compiled by `open-contract-verifier render-diagrams` from verified `.asn` & topology XML (`0` manual edits, `WCAG 2.2 AA/AAA` screen-reader accessible).*

## 1. `Level 0 / Level 1` — Zoomed-Out Composite Black-Box Constellation

```mermaid
flowchart TB
  L1_ExternalClient["Human & Assistive Client Browser (Passkey WebCrypto + Local PKCS#10 CSR Signer) (1 L2 Black Boxes)"]
  L1_OfflinePki["Air-Gapped Offline Root CA & Post-Quantum Backup Decryption Keystores (2 L2 Black Boxes)"]
  L1_ExternalAdversary["Untrusted Network & Disqualified Enclosure Crawlers (1 L2 Black Boxes)"]
  L1_ExternalRunpod["Third-Party GPU Cloud Control API (1 L2 Black Boxes)"]
  L1_ExternalInternet["Authorized Git Hosts, SSH Targets, Encrypted Cloud Archive & Public Web (1 L2 Black Boxes)"]
  L1_PeerTower["Peer Cell-Tower Appliance (Dual-Tower Hostile-Network Replica) (1 L2 Black Boxes)"]
  L1_OpenResearchPerimeter["Repo 1: open-research-perimeter (Z3 Deontic Contract & HTTP 451 Feed) (1 L2 Black Boxes)"]
  L1_CellTowerAppliance["Composite Box A: Cell-Tower Appliance (Chassis + RAM Lease Broker + BEAM/Python Kernels) (8 L2 Black Boxes)"]
  L1_PluginEcosystem["Composite Box B: Zero-DDL Closed-Contract Plugin Ecosystem (3 L2 Black Boxes)"]
  L1_SqlStorageSubsystem["Composite Box C: Swappable Nine-Table ANSI-92 SQL Storage & Post-Quantum Diode (4 L2 Black Boxes)"]
  L1_GlassBoxAgentPod["Composite Box D: Repo 5 gemma4-harness (9-Node Non-Root Glass-Box GPU Agent Pod) (12 L2 Black Boxes)"]
  L1_CellTowerAppliance -->|"ComputeLeaseProvisionPacket (2104.5b)"| L1_ExternalRunpod
  L1_CellTowerAppliance -->|"DualTowerHlcReplicationFrameClosed (68179.2b)"| L1_PeerTower
  L1_CellTowerAppliance -->|"ClosedDomainRecordV2 (1328.6b)"| L1_PluginEcosystem
  L1_CellTowerAppliance -->|"DualTowerHlcReplicationFrameClosed (68179.2b)"| L1_SqlStorageSubsystem
  L1_ExternalAdversary -->|"PerimeterCheckPacket (35.6b)"| L1_CellTowerAppliance
  L1_ExternalAdversary -->|"PerimeterCheckPacket (35.6b)"| L1_GlassBoxAgentPod
  L1_ExternalClient -->|"ComputeLeaseProvisionPacket (2104.5b) / VaultPasskeyCiphertextEnvelope (66785.6b)"| L1_CellTowerAppliance
  L1_ExternalClient -->|"SignedCaFalseServerAuthLeafPacket (20.5b) / DirectMtlsWorkloadHydrationClosed (81920.0b) / GlassBoxAgentRpcPacketClosed (131584.0b)"| L1_GlassBoxAgentPod
  L1_ExternalInternet -->|"SlotControlSignalPacket (4.0b)"| L1_CellTowerAppliance
  L1_ExternalRunpod -->|"PodContainerLaunchPacketClosed (60.5b)"| L1_GlassBoxAgentPod
  L1_GlassBoxAgentPod -->|"SinglePodLeaseReleaseWebhookClosed (6.0b)"| L1_CellTowerAppliance
  L1_GlassBoxAgentPod -->|"PodPublicPkcs10CsrPacket (1056.0b)"| L1_ExternalClient
  L1_GlassBoxAgentPod -->|"DirectMtlsWorkloadHydrationClosed (81920.0b) / PostQuantumAgeBackupEnvelope (131104.0b) / GlassBoxAgentRpcPacketClosed (131584.0b)"| L1_ExternalInternet
  L1_OpenResearchPerimeter -->|"PerimeterCheckPacket (35.6b)"| L1_CellTowerAppliance
  L1_OpenResearchPerimeter -->|"PerimeterCheckPacket (35.6b)"| L1_GlassBoxAgentPod
  L1_PeerTower -->|"DualTowerHlcReplicationFrameClosed (68179.2b)"| L1_CellTowerAppliance
  L1_SqlStorageSubsystem -->|"PostQuantumAgeBackupEnvelope (131104.0b)"| L1_ExternalInternet
```

Accessible Vector Diagram: [level1_constellation.svg](level1_constellation.svg)

## 2. `Level 2` Zoom-In #1 — Inside `gemma4-harness` (Fixed 9-Slot Non-Root Glass-Box GPU Agent Pod)

```mermaid
flowchart TB
  subgraph ZoomedView["Level 2 Zoom-In: Repo 5 gemma4-harness (Fixed 9-Slot Non-Root UID 1000 Glass-Box GPU Agent Pod)"]
    P1_PodCsrAndRamTlsKeygen["P1: Ephemeral RAM ECDSA P-256 TLS Keygen & Public PKCS#10 CSR Emitter"]
    P2_PodMutualTlsAndHttp451Nginx["P2: Pod Mutual TLS 1.3 (:8443 444 Raw Drop) & HTTP 451 Edge Proxy"]
    P3_DirectMtlsWorkloadSecretBroker["P3: Direct Mutual TLS RAM Secret Broker (/dev/shm 0600 ssh-agent & Host-Pinned Proxy)"]
    P4_ZeroPrivLeaseMonitorAndExitSync["P4: Zero-Privilege Lease Monitor & Encrypted Exit Sync (0 Cloud Billing Keys)"]
    P5A_GlassBoxUi_OpenWebUI["P5A: Open WebUI Glass-Box Causal Context Editor (:3000 provider=llama.cpp)"]
    P5B_AltAgentHarness_Headless["P5B: Swappable Alternative Headless / CLI OpenAI-Compatible Agent Harness"]
    P6A_InferenceAlu_LlamaServer["P6A: llama-server CUDA Inference Engine (:8080 256K Native / 512K YaRN)"]
    P6B_InferenceAlu_vLLM["P6B: Swappable vLLM / SGLang CUDA Inference Engine (:8080)"]
    P7_WorkspaceSandbox_OpenTerminal["P7: Open-Terminal Workspace Sandbox (:8001 git, openpyxl, ssh/scp, apt-get/uv)"]
    P8_DynamicMcpBus_Mcpo["P8: Dynamic Private MCP-to-OpenAPI Bus (:8002 mcpo --hot-reload, 0 Edges to P9)"]
    P9A_WebSearch_Ddgs["P9A: Disjoint Public Web Grounding (ddgs Zero-Key Search + mcp-server-fetch)"]
    P9B_WebSearch_Searxng["P9B: Swappable Alternative SearXNG Public Web Search Engine"]
  end
  EXT_ClientBrowser_PasskeyOrigin["External Boundary: Client Browser WebCrypto (Passkey PRF + Local @peculiar/x509 CSR Signer)"]
  EXT_ExcludedCrawler_Anthropic["External Boundary: Disqualified Enclosure Crawler / AS399358 Adversary"]
  EXT_Git_Ssh_CloudDrive_Web["External Boundary: External Git Hosts, SSH Servers, Encrypted Cloud Backup & Public Web"]
  EXT_RunpodCloudApi["External Boundary: GPU Cloud Provider Control Plane API"]
  R1_LegalRuleMlAndOverlayFeed["External Boundary: R1: Verified Deontic Legal & Banned-Entity HTTP 451 Rule Feed"]
  T3_ComputeLeaseBroker_RamOnly["External Boundary: T3: Isolated RAM-Only Compute Lease Broker (0 SQL Edges, 0 Plugin Edges, 0 TLS Keys)"]
  R1_LegalRuleMlAndOverlayFeed -->|"PerimeterCheckPacket (35.6 bits)"| P2_PodMutualTlsAndHttp451Nginx
  EXT_ExcludedCrawler_Anthropic <-->|"PerimeterCheckPacket (35.6 bits)"| P2_PodMutualTlsAndHttp451Nginx
  P1_PodCsrAndRamTlsKeygen -->|"PodPublicPkcs10CsrPacket (1056.0 bits)"| EXT_ClientBrowser_PasskeyOrigin
  EXT_ClientBrowser_PasskeyOrigin -->|"SignedCaFalseServerAuthLeafPacket (20.5 bits)"| P1_PodCsrAndRamTlsKeygen
  P1_PodCsrAndRamTlsKeygen -->|"SignedCaFalseServerAuthLeafPacket (20.5 bits)"| P2_PodMutualTlsAndHttp451Nginx
  EXT_RunpodCloudApi -->|"PodContainerLaunchPacketClosed (60.5 bits)"| P4_ZeroPrivLeaseMonitorAndExitSync
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"SinglePodLeaseReleaseWebhookClosed (6.0 bits)"| T3_ComputeLeaseBroker_RamOnly
  EXT_ClientBrowser_PasskeyOrigin <-->|"DirectMtlsWorkloadHydrationClosed (81920.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  EXT_ClientBrowser_PasskeyOrigin <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P2_PodMutualTlsAndHttp451Nginx
  P7_WorkspaceSandbox_OpenTerminal <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P8_DynamicMcpBus_Mcpo <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"SlotControlSignalPacket (4.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P3_DirectMtlsWorkloadSecretBroker -->|"DirectMtlsWorkloadHydrationClosed (81920.0 bits)"| EXT_Git_Ssh_CloudDrive_Web
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| EXT_Git_Ssh_CloudDrive_Web
  P7_WorkspaceSandbox_OpenTerminal -->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| EXT_Git_Ssh_CloudDrive_Web
  EXT_RunpodCloudApi -->|"PodContainerLaunchPacketClosed (60.5 bits)"| P6A_InferenceAlu_LlamaServer
  EXT_RunpodCloudApi -->|"PodContainerLaunchPacketClosed (60.5 bits)"| P6B_InferenceAlu_vLLM
  P2_PodMutualTlsAndHttp451Nginx <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P5A_GlassBoxUi_OpenWebUI
  P2_PodMutualTlsAndHttp451Nginx <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P5B_AltAgentHarness_Headless
  P2_PodMutualTlsAndHttp451Nginx <-->|"InferenceSlotsScalarTelemetryClosed (42.4 bits)"| P6A_InferenceAlu_LlamaServer
  P2_PodMutualTlsAndHttp451Nginx <-->|"InferenceSlotsScalarTelemetryClosed (42.4 bits)"| P6B_InferenceAlu_vLLM
  P5A_GlassBoxUi_OpenWebUI -->|"SlotControlSignalPacket (4.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P5B_AltAgentHarness_Headless -->|"SlotControlSignalPacket (4.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P7_WorkspaceSandbox_OpenTerminal
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P7_WorkspaceSandbox_OpenTerminal
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P8_DynamicMcpBus_Mcpo
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P8_DynamicMcpBus_Mcpo
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P6A_InferenceAlu_LlamaServer
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P6B_InferenceAlu_vLLM
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P6A_InferenceAlu_LlamaServer
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P6B_InferenceAlu_vLLM
  P6A_InferenceAlu_LlamaServer -->|"InferenceSlotsScalarTelemetryClosed (42.4 bits)"| P4_ZeroPrivLeaseMonitorAndExitSync
  P6B_InferenceAlu_vLLM -->|"InferenceSlotsScalarTelemetryClosed (42.4 bits)"| P4_ZeroPrivLeaseMonitorAndExitSync
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P9A_WebSearch_Ddgs
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P9B_WebSearch_Searxng
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P9A_WebSearch_Ddgs
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P9B_WebSearch_Searxng
```

Accessible Vector Diagram: [level2_glass_box_agent_pod.svg](level2_glass_box_agent_pod.svg)

## 3. `Level 2` Zoom-In #2 — Inside Cell-Tower Appliance, Zero-DDL Plugins & Swappable SQL Storage

```mermaid
flowchart TB
  subgraph ZoomedView["Level 2 Zoom-In: Cell-Tower Appliance, Zero-DDL Plugins & Swappable Nine-Table SQL Storage"]
    K1_Tier1DeclarativePlugin_V1["K1: Tier-1 Declarative Closed-Contract Plugin (0 MB RAM, Version 1 via Lens)"]
    K2_Tier2PolyglotSocketPlugin_V2["K2: Tier-2 Sandboxed Polyglot Unix-Socket Plugin (ASN.1 DER + 5s Circuit Breaker)"]
    K3_DormantCollectionVaultViewer["K3: Dormant Closed-Record Collection Vault (/data/ Zero-Plugin Fallback UI)"]
    S1A_SqlEngine_PostgreSQL19["S1A: PostgreSQL 19 Portable Nine-Table ANSI-92 Storage Engine"]
    S1B_SqlEngine_SQLite3Wal["S1B: SQLite 3 WAL Portable Nine-Table ANSI-92 Storage Engine"]
    S1C_SqlEngine_IbmDb2Odbc["S1C: IBM Mainframe DB2 / Enterprise ODBC Nine-Table ANSI-92 Storage Engine"]
    S3_PostQuantumAgeBackupDiode["S3: Post-Quantum Encrypted Backup Diode (zstd + age ML-KEM-768 + X25519)"]
    T0_Layer0ImmutableWatchdog["T0: Layer-0 Immutable Boot Watchdog (0555 chattr +i / chflags uchg)"]
    T1_MutualTlsAndHttp451Nginx["T1: Static Mutual TLS 1.3 & HTTP 451 Edge Router (:443 -) :8000/:8001)"]
    T2_Layer1SignedSlotUpgrader["T2: Layer-1 Unprivileged OpenSSH Commit-Verified Blue/Green Slot Upgrader"]
    T3_ComputeLeaseBroker_RamOnly["T3: Isolated RAM-Only Compute Lease Broker (0 SQL Edges, 0 Plugin Edges, 0 TLS Keys)"]
    T4A_OperationalKernel_BEAM["T4A: Operational Kernel Slot A (Erlang/OTP 27 :asn1 + wax_ + Phoenix LiveView)"]
    T4B_OperationalKernel_Python["T4B: Operational Kernel Slot B (Python 3.14 asn1tools + webauthn + runpod)"]
    T5_ClosedContractDataBrokerAndLenses["T5: Closed-Contract Data Broker & SMT-Proven Bidirectional Lens Engine"]
    T6_DualTowerHlcSyncEngine["T6: Dual-Tower HLC Join-Semilattice Replication Engine (ASN.1 UPER)"]
  end
  EXT_ClientBrowser_PasskeyOrigin["External Boundary: Client Browser WebCrypto (Passkey PRF + Local @peculiar/x509 CSR Signer)"]
  EXT_ExcludedCrawler_Anthropic["External Boundary: Disqualified Enclosure Crawler / AS399358 Adversary"]
  EXT_Git_Ssh_CloudDrive_Web["External Boundary: External Git Hosts, SSH Servers, Encrypted Cloud Backup & Public Web"]
  EXT_PeerCellTower["External Boundary: Peer Cell-Tower Appliance (Bidirectional HLC Replica)"]
  EXT_RunpodCloudApi["External Boundary: GPU Cloud Provider Control Plane API"]
  P4_ZeroPrivLeaseMonitorAndExitSync["External Boundary: P4: Zero-Privilege Lease Monitor & Encrypted Exit Sync (0 Cloud Billing Keys)"]
  R1_LegalRuleMlAndOverlayFeed["External Boundary: R1: Verified Deontic Legal & Banned-Entity HTTP 451 Rule Feed"]
  R1_LegalRuleMlAndOverlayFeed -->|"PerimeterCheckPacket (35.6 bits)"| T1_MutualTlsAndHttp451Nginx
  EXT_ExcludedCrawler_Anthropic <-->|"PerimeterCheckPacket (35.6 bits)"| T1_MutualTlsAndHttp451Nginx
  T0_Layer0ImmutableWatchdog -->|"SlotControlSignalPacket (4.0 bits)"| T2_Layer1SignedSlotUpgrader
  EXT_Git_Ssh_CloudDrive_Web -->|"SlotControlSignalPacket (4.0 bits)"| T2_Layer1SignedSlotUpgrader
  EXT_ClientBrowser_PasskeyOrigin <-->|"ComputeLeaseProvisionPacket (2104.5 bits)"| T3_ComputeLeaseBroker_RamOnly
  T3_ComputeLeaseBroker_RamOnly <-->|"ComputeLeaseProvisionPacket (2104.5 bits)"| EXT_RunpodCloudApi
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"SinglePodLeaseReleaseWebhookClosed (6.0 bits)"| T3_ComputeLeaseBroker_RamOnly
  S3_PostQuantumAgeBackupDiode -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| EXT_Git_Ssh_CloudDrive_Web
  T6_DualTowerHlcSyncEngine -->|"DualTowerHlcReplicationFrameClosed (68179.2 bits) [Sealed:PasskeyPrfWrappingKey]"| EXT_PeerCellTower
  EXT_PeerCellTower -->|"DualTowerHlcReplicationFrameClosed (68179.2 bits) [Sealed:PasskeyPrfWrappingKey]"| T6_DualTowerHlcSyncEngine
  EXT_ClientBrowser_PasskeyOrigin <-->|"VaultPasskeyCiphertextEnvelope (66785.6 bits) [Sealed:PasskeyPrfWrappingKey]"| T1_MutualTlsAndHttp451Nginx
  T1_MutualTlsAndHttp451Nginx <-->|"VaultPasskeyCiphertextEnvelope (66785.6 bits) [Sealed:PasskeyPrfWrappingKey]"| T4A_OperationalKernel_BEAM
  T1_MutualTlsAndHttp451Nginx <-->|"VaultPasskeyCiphertextEnvelope (66785.6 bits) [Sealed:PasskeyPrfWrappingKey]"| T4B_OperationalKernel_Python
  T2_Layer1SignedSlotUpgrader -->|"SlotControlSignalPacket (4.0 bits)"| T4A_OperationalKernel_BEAM
  T2_Layer1SignedSlotUpgrader -->|"SlotControlSignalPacket (4.0 bits)"| T4B_OperationalKernel_Python
  T3_ComputeLeaseBroker_RamOnly -->|"ComputeLeaseScalarTelemetryClosed (66.8 bits)"| T4A_OperationalKernel_BEAM
  T3_ComputeLeaseBroker_RamOnly -->|"ComputeLeaseScalarTelemetryClosed (66.8 bits)"| T4B_OperationalKernel_Python
  T4A_OperationalKernel_BEAM <-->|"ClosedDomainRecordV2 (1328.6 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4B_OperationalKernel_Python <-->|"ClosedDomainRecordV2 (1328.6 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM -->|"DualTowerHlcReplicationFrameClosed (68179.2 bits) [Sealed:PasskeyPrfWrappingKey]"| T6_DualTowerHlcSyncEngine
  T4B_OperationalKernel_Python -->|"DualTowerHlcReplicationFrameClosed (68179.2 bits) [Sealed:PasskeyPrfWrappingKey]"| T6_DualTowerHlcSyncEngine
  T4A_OperationalKernel_BEAM <-->|"DualTowerHlcReplicationFrameClosed (68179.2 bits) [Sealed:PasskeyPrfWrappingKey]"| S1A_SqlEngine_PostgreSQL19
  T4A_OperationalKernel_BEAM <-->|"DualTowerHlcReplicationFrameClosed (68179.2 bits) [Sealed:PasskeyPrfWrappingKey]"| S1B_SqlEngine_SQLite3Wal
  T4A_OperationalKernel_BEAM <-->|"DualTowerHlcReplicationFrameClosed (68179.2 bits) [Sealed:PasskeyPrfWrappingKey]"| S1C_SqlEngine_IbmDb2Odbc
  T4B_OperationalKernel_Python <-->|"DualTowerHlcReplicationFrameClosed (68179.2 bits) [Sealed:PasskeyPrfWrappingKey]"| S1A_SqlEngine_PostgreSQL19
  T4B_OperationalKernel_Python <-->|"DualTowerHlcReplicationFrameClosed (68179.2 bits) [Sealed:PasskeyPrfWrappingKey]"| S1B_SqlEngine_SQLite3Wal
  T4B_OperationalKernel_Python <-->|"DualTowerHlcReplicationFrameClosed (68179.2 bits) [Sealed:PasskeyPrfWrappingKey]"| S1C_SqlEngine_IbmDb2Odbc
  S1A_SqlEngine_PostgreSQL19 -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| S3_PostQuantumAgeBackupDiode
  S1B_SqlEngine_SQLite3Wal -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| S3_PostQuantumAgeBackupDiode
  S1C_SqlEngine_IbmDb2Odbc -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| S3_PostQuantumAgeBackupDiode
  T5_ClosedContractDataBrokerAndLenses <-->|"ClosedDomainRecordV2 (1328.6 bits)"| K1_Tier1DeclarativePlugin_V1
  T5_ClosedContractDataBrokerAndLenses <-->|"ClosedDomainRecordV2 (1328.6 bits)"| K2_Tier2PolyglotSocketPlugin_V2
  T5_ClosedContractDataBrokerAndLenses <-->|"ClosedDomainRecordV2 (1328.6 bits)"| K3_DormantCollectionVaultViewer
```

Accessible Vector Diagram: [level2_cell_tower_plugins_storage.svg](level2_cell_tower_plugins_storage.svg)

## 4. Screen-Reader-Accessible Complete 35-Node Port & Secret-Isolation Matrix

Standalone HTML WCAG 2.2 Matrix: [accessible_port_adjacency_matrix.html](accessible_port_adjacency_matrix.html)

| Black-Box Node Identifier | Parent `L1` Composite | Swappable Group | Privilege Ring | Accepted Closed Input Contracts | Emitted Closed Output Contracts | Forbidden Secrets (`Z3` Proven `UNSAT`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `EXT_ClientBrowser_PasskeyOrigin` | `L1_ExternalClient` | `—` | Client Browser WebCrypto | `PodPublicPkcs10CsrPacket (1056.0b)` | `ComputeLeaseProvisionPacket (2104.5b), SignedCaFalseServerAuthLeafPacket (20.5b), DirectMtlsWorkloadHydrationClosed (81920.0b), GlassBoxAgentRpcPacketClosed (131584.0b), VaultPasskeyCiphertextEnvelope (66785.6b)` | `OfflineAgePqPrivateKey, RootCaSigningPrivateKey` |
| `EXT_ExcludedCrawler_Anthropic` | `L1_ExternalAdversary` | `—` | Untrusted Public Internet | `—` | `PerimeterCheckPacket (35.6b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, WorkloadRuntimeSecrets` |
| `EXT_Git_Ssh_CloudDrive_Web` | `L1_ExternalInternet` | `—` | External Remote Endpoints | `DirectMtlsWorkloadHydrationClosed (81920.0b), PostQuantumAgeBackupEnvelope (131104.0b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `SlotControlSignalPacket (4.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `EXT_OfflineLocalAgePqKeystore` | `L1_OfflinePki` | `—` | Offline Local Decryption Only | `—` | `—` | `—` |
| `EXT_OfflineRootCaKeystore` | `L1_OfflinePki` | `—` | Air-Gapped Offline Hardware | `—` | `—` | `—` |
| `EXT_PeerCellTower` | `L1_PeerTower` | `—` | Unprivileged Peer Service | `DualTowerHlcReplicationFrameClosed (68179.2b)` | `DualTowerHlcReplicationFrameClosed (68179.2b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, WorkloadRuntimeSecrets` |
| `EXT_RunpodCloudApi` | `L1_ExternalRunpod` | `—` | Third-Party Cloud Control API | `ComputeLeaseProvisionPacket (2104.5b)` | `PodContainerLaunchPacketClosed (60.5b)` | `OfflineAgePqPrivateKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, WorkloadRuntimeSecrets` |
| `K1_Tier1DeclarativePlugin_V1` | `L1_PluginEcosystem` | `optional_plugin` | Zero-Code Declarative Schema | `ClosedDomainRecordV2 (1328.6b)` | `—` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, WorkloadRuntimeSecrets` |
| `K2_Tier2PolyglotSocketPlugin_V2` | `L1_PluginEcosystem` | `optional_plugin` | Sandboxed Plugin User (0 DB Credentials) | `ClosedDomainRecordV2 (1328.6b)` | `—` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, WorkloadRuntimeSecrets` |
| `K3_DormantCollectionVaultViewer` | `L1_PluginEcosystem` | `—` | Read/Export Fallback View | `ClosedDomainRecordV2 (1328.6b)` | `—` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, WorkloadRuntimeSecrets` |
| `P1_PodCsrAndRamTlsKeygen` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 /run/pod-tls 0400 | `SignedCaFalseServerAuthLeafPacket (20.5b)` | `PodPublicPkcs10CsrPacket (1056.0b), SignedCaFalseServerAuthLeafPacket (20.5b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, WorkloadRuntimeSecrets` |
| `P2_PodMutualTlsAndHttp451Nginx` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Edge Proxy | `PerimeterCheckPacket (35.6b), SignedCaFalseServerAuthLeafPacket (20.5b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `GlassBoxAgentRpcPacketClosed (131584.0b), InferenceSlotsScalarTelemetryClosed (42.4b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `P3_DirectMtlsWorkloadSecretBroker` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 /dev/shm 0600 | `DirectMtlsWorkloadHydrationClosed (81920.0b), GlassBoxAgentRpcPacketClosed (131584.0b), SlotControlSignalPacket (4.0b)` | `DirectMtlsWorkloadHydrationClosed (81920.0b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `P4_ZeroPrivLeaseMonitorAndExitSync` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Lease Monitor | `PodContainerLaunchPacketClosed (60.5b), InferenceSlotsScalarTelemetryClosed (42.4b)` | `SinglePodLeaseReleaseWebhookClosed (6.0b), SlotControlSignalPacket (4.0b), PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, WorkloadRuntimeSecrets` |
| `P5A_GlassBoxUi_OpenWebUI` | `L1_GlassBoxAgentPod` | `swap_pod_agent_harness` | Pod UID 1000 Web Harness | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `SlotControlSignalPacket (4.0b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `P5B_AltAgentHarness_Headless` | `L1_GlassBoxAgentPod` | `swap_pod_agent_harness` | Pod UID 1000 Headless Harness | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `SlotControlSignalPacket (4.0b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `P6A_InferenceAlu_LlamaServer` | `L1_GlassBoxAgentPod` | `swap_pod_inference_engine` | Pod UID 1000 GPU Engine | `PodContainerLaunchPacketClosed (60.5b), InferenceSlotsScalarTelemetryClosed (42.4b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `InferenceSlotsScalarTelemetryClosed (42.4b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `P6B_InferenceAlu_vLLM` | `L1_GlassBoxAgentPod` | `swap_pod_inference_engine` | Pod UID 1000 GPU Engine | `PodContainerLaunchPacketClosed (60.5b), InferenceSlotsScalarTelemetryClosed (42.4b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `InferenceSlotsScalarTelemetryClosed (42.4b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `P7_WorkspaceSandbox_OpenTerminal` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Workspace | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `P8_DynamicMcpBus_Mcpo` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Private MCP Bus | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `P9A_WebSearch_Ddgs` | `L1_GlassBoxAgentPod` | `swap_pod_web_search` | Pod UID 1000 Zero-Secret Search | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `—` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `P9B_WebSearch_Searxng` | `L1_GlassBoxAgentPod` | `swap_pod_web_search` | Pod UID 1000 Zero-Secret Search | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `—` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `R1_LegalRuleMlAndOverlayFeed` | `L1_OpenResearchPerimeter` | `—` | Unprivileged Static Rules | `—` | `PerimeterCheckPacket (35.6b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, WorkloadRuntimeSecrets` |
| `S1A_SqlEngine_PostgreSQL19` | `L1_SqlStorageSubsystem` | `swap_sql_storage_engine` | NOSUPERUSER Database Role | `DualTowerHlcReplicationFrameClosed (68179.2b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, WorkloadRuntimeSecrets` |
| `S1B_SqlEngine_SQLite3Wal` | `L1_SqlStorageSubsystem` | `swap_sql_storage_engine` | Unprivileged Local File | `DualTowerHlcReplicationFrameClosed (68179.2b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, WorkloadRuntimeSecrets` |
| `S1C_SqlEngine_IbmDb2Odbc` | `L1_SqlStorageSubsystem` | `swap_sql_storage_engine` | Unprivileged ODBC Session | `DualTowerHlcReplicationFrameClosed (68179.2b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, WorkloadRuntimeSecrets` |
| `S3_PostQuantumAgeBackupDiode` | `L1_SqlStorageSubsystem` | `—` | Public-Recipient Encryption Diode | `PostQuantumAgeBackupEnvelope (131104.0b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PasskeyPrfWrappingKey, WorkloadRuntimeSecrets` |
| `T0_Layer0ImmutableWatchdog` | `L1_CellTowerAppliance` | `—` | Kernel-Immutable Watchdog | `—` | `SlotControlSignalPacket (4.0b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, WorkloadRuntimeSecrets` |
| `T1_MutualTlsAndHttp451Nginx` | `L1_CellTowerAppliance` | `—` | Unprivileged Edge Proxy | `PerimeterCheckPacket (35.6b), VaultPasskeyCiphertextEnvelope (66785.6b)` | `VaultPasskeyCiphertextEnvelope (66785.6b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, WorkloadRuntimeSecrets` |
| `T2_Layer1SignedSlotUpgrader` | `L1_CellTowerAppliance` | `—` | Unprivileged Service User | `SlotControlSignalPacket (4.0b)` | `SlotControlSignalPacket (4.0b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, WorkloadRuntimeSecrets` |
| `T3_ComputeLeaseBroker_RamOnly` | `L1_CellTowerAppliance` | `—` | Isolated Volatile RAM Actor | `ComputeLeaseProvisionPacket (2104.5b), SinglePodLeaseReleaseWebhookClosed (6.0b)` | `ComputeLeaseProvisionPacket (2104.5b), ComputeLeaseScalarTelemetryClosed (66.8b)` | `OfflineAgePqPrivateKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, WorkloadRuntimeSecrets` |
| `T4A_OperationalKernel_BEAM` | `L1_CellTowerAppliance` | `swap_operational_kernel` | Unprivileged Operational User | `VaultPasskeyCiphertextEnvelope (66785.6b), SlotControlSignalPacket (4.0b), ComputeLeaseScalarTelemetryClosed (66.8b)` | `ClosedDomainRecordV2 (1328.6b), DualTowerHlcReplicationFrameClosed (68179.2b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, WorkloadRuntimeSecrets` |
| `T4B_OperationalKernel_Python` | `L1_CellTowerAppliance` | `swap_operational_kernel` | Unprivileged Operational User | `VaultPasskeyCiphertextEnvelope (66785.6b), SlotControlSignalPacket (4.0b), ComputeLeaseScalarTelemetryClosed (66.8b)` | `ClosedDomainRecordV2 (1328.6b), DualTowerHlcReplicationFrameClosed (68179.2b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, WorkloadRuntimeSecrets` |
| `T5_ClosedContractDataBrokerAndLenses` | `L1_CellTowerAppliance` | `—` | Unprivileged Operational User | `ClosedDomainRecordV2 (1328.6b)` | `ClosedDomainRecordV2 (1328.6b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, WorkloadRuntimeSecrets` |
| `T6_DualTowerHlcSyncEngine` | `L1_CellTowerAppliance` | `—` | Unprivileged Operational User | `DualTowerHlcReplicationFrameClosed (68179.2b)` | `DualTowerHlcReplicationFrameClosed (68179.2b)` | `MasterRunpodApiKey, PasskeyPrfWrappingKey, PodServerOnlyIssuerKey, WorkloadRuntimeSecrets` |
