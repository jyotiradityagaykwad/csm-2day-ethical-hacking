# Topic 07 — Kali Linux Installation

## Key Concepts
- Downloading official images only from `https://www.kali.org/get-kali/`
- **Always verify the SHA-256 checksum** before booting/importing any ISO or VM image
- Default non-root user (`kali`) and why least privilege matters
- First steps: update package lists, take a clean VM snapshot

## Checksum Verification Log
- Official SHA-256: `<paste from kali.org>`
- Local SHA-256: `<output of sha256sum / Get-FileHash>`
- Match? `[ ] Yes   [ ] No`

## Commit Checkpoint
```bash
git add day1/07_kali_linux_installation.md
git commit -m "notes: complete topic 07 kali linux installation"
```
