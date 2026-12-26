# Instructor Guide — Running the 2-Day GitHub Portfolio Track

**Program:** Cyber Shadow Matrix — 2-Day Ethical Hacking Workshop (6 hrs/day)  
**GitHub Setup (One-Time):** Enable **Settings → General → Template repository** on this repo before the workshop so students can click **Use this template**.

## Minute-1 Checklist (Avoids 90% of Classroom Git Issues)
1. Confirm every student has a **verified GitHub email** (check `github.com/settings/emails`).
2. Have the entire hall run simultaneously:
   ```bash
   git config --global user.name "Student Name"
   git config --global user.email "their-verified-email@example.com"
   ```
   *(If skipped, GitHub will not credit their commits on their contribution graph.)*
3. Remind students to **fork / use template**, NOT push to the instructor repo.
4. Explain `.gitignore` before any lab screenshots or files are created — zero passwords, tokens, real captures, or personal data.

## Suggested Commit Checkpoints (Students Leave With 10–25 Real Commits)
- **Day 1 Mid-Break:** Topics `01–04` notes committed & pushed (`4` commits)
- **Day 1 End:** Topics `05–11` notes + `labs/binary_anding.py` run output (`7–8` commits)
- **Day 2 Mid-Break:** Topics `12–17` notes + `labs/subnet_calc.py` check (`6–7` commits)
- **Day 2 Lab Session:** Topics `18–21` authorized local VM notes + `labs/hash_checker.py` + optional live demos (`pq-cbom demo` & `trace-p0 demo`)
- **Day 2 Finale (Last 20 mins):** Topic `22` CTF write-up + verify green **GitHub Actions** checkmark + update `README.md` checkboxes + optional LinkedIn post linking their own repo!

## Safe Companion Open-Source Demos (Instructor-Led, Synthetic Data Only)
- **Topic 20 (Post-Quantum / Crypto Audit):** `pip install git+https://github.com/jyotiradityagaykwad/pq-cbom-scanner.git` → `pq-cbom demo`
- **Topic 21 (Android DFIR Lineage):** `pip install git+https://github.com/jyotiradityagaykwad/trace-p0.git` → `trace-p0 demo`
- **Keep private HTML slide decks private** — share only this clean Markdown/lab template publicly.

## Emergency Reporting Resource (India — Always Cover in Q&A)
- **National Cyber Crime Helpline:** `1930`
- **Portal:** `https://cybercrime.gov.in`
