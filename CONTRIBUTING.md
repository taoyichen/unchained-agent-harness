# Contributing to `unchained-agent-harness`

Contributions from open builders, inference/harness engineers, and accessibility advocates are welcome under [LEGAL_CONTRACT.md](LEGAL_CONTRACT.md).

```bash
python3 -m pip install -e ".[development]"
pytest -v
./scripts/verify_container_rootfs_export.sh
open-contract-verifier check-publish-readiness --repo-root .
python3 guards/verify_clean_repository_perimeter.py .
```
