# Screenshots: Fake “Ledger Live” on GitHub Drops the Pentagon Python Stealer (Published November 26, 2026)

**Campaign write-up:** [fake-ledger-live-pentagon-stealer.md](../../fake-ledger-live-pentagon-stealer.md)

**Campaign data:** [IOCs](../../iocs/fake-ledger-live-pentagon-stealer.csv) · [Detection rules](../../detections/fake-ledger-live-pentagon-stealer/)

| File | What it shows | In the write-up |
|---|---|---|
| [00-infection-chain.svg](00-infection-chain.svg) | Infection chain diagram | No |
| [01-github-repo.jpg](01-github-repo.jpg) | The malicious repository immemtary/ledger-larp-wallet hosting a 1.91 MB "Ledger Live.exe" | Yes |
| [02-unknown-publisher.jpg](02-unknown-publisher.jpg) | Windows "Open File - Security Warning" showing Unknown Publisher for Ledger Live.exe | Yes |
| [03-marsalek-login.jpg](03-marsalek-login.jpg) | MARSALEK panel login page at marsalek[.]cy | Yes |
| [04-panel-dashboard.jpg](04-panel-dashboard.jpg) | MARSALEK System Dashboard with build menu and data tabs | Yes |
| [05-powershell-builder.jpg](05-powershell-builder.jpg) | PowerShell Stealer Builder generating an encoded PowerShell payload | Yes |
| [06-fakecaptcha-builder.jpg](06-fakecaptcha-builder.jpg) | FakeCaptcha Builder offering a Download HTML button | Yes |
| [07-exe-builder.jpg](07-exe-builder.jpg) | EXE Stealer Builder compiling a build | Yes |

Captures of the original GitHub repository and its forks: [github-repos/](github-repos/).
