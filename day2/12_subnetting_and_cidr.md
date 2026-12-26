# Topic 12 — Subnetting, Network ANDing & CIDR

## Key Concepts
- CIDR prefix notation (`/8`, `/16`, `/24`, `/25`, `/26`, `/28`, `/30`, `/32`)
- Bitwise **ANDing**: `IP AND Subnet Mask = Network ID`
- Calculating Broadcast address & usable host count (`2^(32 - prefix) - 2` for `/0../30`)

## Hands-On Labs (Run Offline!)
```bash
python3 labs/binary_anding.py 10.20.30.45 255.255.240.0
python3 labs/subnet_calc.py 192.168.10.45/26
```

## Practice Table
| CIDR | Network ID | Broadcast | Usable Hosts |
| :--- | :--- | :--- | ---: |
| `192.168.10.45/24` | `...` | `...` | `...` |
| `192.168.10.45/26` | `...` | `...` | `...` |
| `10.0.5.12/28` | `...` | `...` | `...` |

## Commit Checkpoint
```bash
git add day2/12_subnetting_and_cidr.md
git commit -m "notes: complete topic 12 subnetting and cidr"
```
