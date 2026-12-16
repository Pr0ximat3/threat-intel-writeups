# Screenshots: No Honor Among Thieves: a "Free" HakunaMatata Ransomware Builder Infects Its User with BlankGrabber (Published December 2, 2026)

**Campaign write-up:** [hakunamatata-builder-blankgrabber.md](../../hakunamatata-builder-blankgrabber.md)

**Campaign data:** [IOCs](../../iocs/hakunamatata-builder-blankgrabber.csv) · [Detection rules](../../detections/hakunamatata-builder-blankgrabber/)

| File | What it shows | In the write-up |
|---|---|---|
| [01-anyrun-decoy-builder-window.jpg](01-anyrun-decoy-builder-window.jpg) | ANY.RUN: the "Hakuna Matata Ransomware Builder 2.3" window shown after HakunaMatataBuilder.exe ran, with extension list, ransom-note text and BUILD LOCKER button | Yes |
| [02-anyrun-process-tree.png](02-anyrun-process-tree.png) | ANY.RUN process tree: HakunaMatataBuilder.exe starting a chain of svchost.exe processes tagged blankgrabber, which start cmd and powershell processes | Yes |
| [03-anyrun-defender-tampering.png](03-anyrun-defender-tampering.png) | ANY.RUN process details for the three Defender commands: Add-MpPreference exclusion, Set-MpPreference disabling protections, MpCmdRun RemoveDefinitions | Yes |
| [04-anyrun-network-threats-blankgrabber-discord.png](04-anyrun-network-threats-blankgrabber-discord.png) | ANY.RUN network threats: BlankGrabber external IP check rule, ip-api.com lookup and discord.com DNS and TLS SNI from svchost.exe | Yes |
| [05-vt-wrapper-52of70.png](05-vt-wrapper-52of70.png) | VirusTotal: HakunaMatataBuilder.exe (payload.exe), 52 of 70 vendors, label trojan.msil/dffz | Yes |
| [06-vt-blankgrabber-svchost-44of70.png](06-vt-blankgrabber-svchost-44of70.png) | VirusTotal: the dropped svchost.exe, 44 of 70 vendors, label trojan.znyonm/python | Yes |
| [07-vt-decoy-hakunamatata-45of68.png](07-vt-decoy-hakunamatata-45of68.png) | VirusTotal: the decoy explorer.exe, listed as Hakuna Matata 2.3.exe, 45 of 68 vendors, label trojan.msil/hakunamatata | Yes |
| [08-triage-overview-10of10.png](08-triage-overview-10of10.png) | Triage overview for HakunaMatataBuilder.exe: score 10 of 10, tags BLANKGRABBER, STEALER, DEFENSE_EVASION, CREDENTIAL_ACCESS | Yes |
| [09-anyrun-staged-user-files.png](09-anyrun-staged-user-files.png) | ANY.RUN file modifications: svchost.exe writing images into Temp\<blank-named folder>\Common Files\Desktop and Pictures | Yes |
