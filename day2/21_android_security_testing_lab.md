# Topic 21 — Android Security Testing (Defensive Lab)

## Personal Mobile Hardening Checklist (Your Own Device)
- [ ] OS & Google Play security patch up to date
- [ ] Review **Accessibility Services**, **Device Admin**, and **Notification Listener** grants
- [ ] Review **Install Unknown Apps** (sideloading) permissions
- [ ] Enable Play Protect, Screen Lock, and 2FA on primary email/banking accounts
- [ ] Keep WhatsApp/UPI app lock & Two-Step Verification enabled

## Bonus Instructor Demo — Android Image Lineage (`trace-p0`, Synthetic Data Only)
```bash
pip install git+https://github.com/jyotiradityagaykwad/trace-p0.git
trace-p0 demo --out ~/trace_demo
trace-p0 verify ~/trace_demo/output/sealed_manifest.json --trusted-pubkey-file ~/trace_demo/output/demo_trusted_pubkey.hex
```
- Probable Patient 0 identified in synthetic demo: `...`
- Why messaging apps strip EXIF metadata: `...`

## Commit Checkpoint
```bash
git add day2/21_android_security_testing_lab.md
git commit -m "notes: complete topic 21 android security lab"
```
