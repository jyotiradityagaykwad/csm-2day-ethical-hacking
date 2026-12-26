# Topic 20 — System Security Testing & Integrity (Lab)

## Defensive Checklist
- Patch OS & packages regularly
- Least-privilege user accounts & strong MFA
- Verify downloaded software integrity with SHA-256
- Inventory legacy cryptography & prepare for post-quantum migration (`ML-KEM` / `ML-DSA`)

## Hands-On Lab 1 — SHA-256 Integrity Check (Offline)
```bash
python3 labs/hash_checker.py README.md
```
- Recorded SHA-256: `<paste hash>`

## Bonus Instructor Demo — Post-Quantum Crypto Audit (`pq-cbom-scanner`)
```bash
pip install git+https://github.com/jyotiradityagaykwad/pq-cbom-scanner.git
pq-cbom demo --out ~/pq_demo
```
- Readiness Grade observed: `<e.g., CRITICAL>`
- Legacy algorithms spotted: `...`

## Commit Checkpoint
```bash
git add day2/20_system_security_testing_lab.md
git commit -m "notes: complete topic 20 system security lab"
```
