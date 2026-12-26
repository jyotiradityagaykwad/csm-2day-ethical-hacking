# Topic 14 — TCP vs UDP

## Key Concepts
- **TCP:** connection-oriented, reliable ordering, 3-way handshake (`SYN → SYN-ACK → ACK`), `FIN`/`RST`
- **UDP:** connectionless, lower latency, best-effort delivery (DNS, DHCP, streaming, QUIC)
- Reading flags in your own local Wireshark lab capture

## Comparison Notes
| Feature | TCP | UDP |
| :--- | :--- | :--- |
| Handshake | Yes (3-way) | No |
| Reliability | Retransmits lost segments | Best-effort |
| Common uses | HTTPS, SSH, email | DNS, DHCP, NTP |

## Commit Checkpoint
```bash
git add day2/14_tcp_vs_udp.md
git commit -m "notes: complete topic 14 tcp vs udp"
```
