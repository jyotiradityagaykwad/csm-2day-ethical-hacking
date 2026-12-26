# Topic 15 — Common Ports Reference

## Fill in Protocol & Defensive Note
| Port | Transport | Service | Defensive Best Practice |
| ---: | :---: | :--- | :--- |
| `22` | TCP | SSH | Key-based auth, disable password/root login |
| `53` | UDP/TCP | DNS | DNSSEC / DoH/DoT awareness |
| `67/68` | UDP | DHCP | Rogue-server monitoring on campus LAN |
| `80` | TCP | HTTP | Redirect to HTTPS (HSTS) |
| `443` | TCP/UDP | HTTPS | TLS 1.3, valid certs, hybrid PQC readiness |
| `3306` | TCP | MySQL | Never expose directly to the internet |

## Commit Checkpoint
```bash
git add day2/15_common_ports.md
git commit -m "notes: complete topic 15 common ports"
```
