---
title: "No Honor Among Thieves: a \"Free\" HakunaMatata Ransomware Builder Infects Its User with BlankGrabber (Published December 2, 2026)"
date: 2026-12-02
tags: [malware, stealer, blankgrabber, hakunamatata, ransomware-builder, trojanized-tool, defender-tampering, discord, threat-intel]
---

# No Honor Among Thieves: a "Free" HakunaMatata Ransomware Builder Infects Its User with BlankGrabber (Published December 2, 2026)

![Family](https://img.shields.io/badge/family-BlankGrabber-b91c1c) ![Type](https://img.shields.io/badge/type-infostealer-c2410c) ![Lure](https://img.shields.io/badge/lure-fake%20ransomware%20builder-6d28d9) ![Verdict](https://img.shields.io/badge/ANY.RUN-malicious-b91c1c) ![Triage](https://img.shields.io/badge/Triage-10%2F10-b91c1c) ![Published](https://img.shields.io/badge/published-2026--12--02-1f6feb)

> [!IMPORTANT]
> **Key findings**
> - `HakunaMatataBuilder.exe` opens a working-looking **"Hakuna Matata Ransomware Builder 2.3"** window while it drops the **BlankGrabber** stealer as `%TEMP%\svchost.exe`.
> - About three seconds in, the stealer adds a Defender exclusion for itself, switches off Defender protections and **resets Defender's malware definitions**.
> - It collects system details, Wi-Fi profiles, the clipboard, screenshots and the user's images, packs them with the password **`1234`** and contacts **Discord**.
> - Detection: **52/70** on VirusTotal for the wrapper, **10/10** on Triage, BlankGrabber YARA and network-rule hits on ANY.RUN.

**Contents:** [Summary](#summary) · [Timeline](#timeline) · [Infection chain](#infection-chain) · [What we could not confirm](#what-we-could-not-confirm) · [Indicators of Compromise](#indicators-of-compromise) · [Detection ideas](#detection-ideas) · [Sources](#sources)

**TL;DR:** A file named `HakunaMatataBuilder.exe` presents itself as the **HakunaMatata ransomware builder**. Running it in a sandbox opens a "Hakuna Matata Ransomware Builder 2.3" window. Behind that window it also drops the **BlankGrabber** information stealer into `%TEMP%` as `svchost.exe`, **switches off Microsoft Defender protections and resets its malware definitions**, then collects system details, saved Wi-Fi profiles, the clipboard, screenshots and the user's image files, packs them into a password-protected archive and contacts **Discord**. The person who runs the "builder" is the one infected.

---

## Summary

| | |
|---|---|
| **Lure** | A file presented as the HakunaMatata ransomware builder |
| **File** | `HakunaMatataBuilder.exe`: 6.2 MB, 32-bit .NET, unsigned |
| **Hidden payload** | BlankGrabber (Python stealer packed with PyInstaller), dropped as `%TEMP%\svchost.exe` |
| **Decoy** | `%TEMP%\explorer.exe` (357 KB), started next to the stealer. ANY.RUN's HAKUNAMATATA YARA rule matches it, and VirusTotal lists it as "Hakuna Matata 2.3.exe" |
| **Defense evasion** | Defender exclusion for the stealer, real-time protection and other Defender features turned off, definitions reset |
| **Network** | External IP check via `ip-api[.]com`, then `discord[.]com` |
| **VirusTotal** (Dec 2) | Wrapper 52/70 · BlankGrabber payload 44/70 · decoy 45/68 |
| **Sandbox reports** | [ANY.RUN task 05a337b4](https://app.any.run/tasks/05a337b4-6443-4274-9cb5-af8c3055693c/) (Windows 10 x64, 2026-11-26) · [Triage 261127-gkhgzayw4q](https://tria.ge/261127-gkhgzayw4q) (overall 10/10; per-VM scores 8, 10, 10, 10; 2026-11-27) |

![VirusTotal: HakunaMatataBuilder.exe (payload.exe), 52 of 70 vendors, label trojan.msil/dffz](images/hakunamatata-blankgrabber/05-vt-wrapper-52of70.png)
*Figure 1: The wrapper on VirusTotal (December 2, 2026): 52 of 70 vendors.*

![Triage overview for HakunaMatataBuilder.exe: score 10 of 10, tags BLANKGRABBER, STEALER, DEFENSE_EVASION, CREDENTIAL_ACCESS](images/hakunamatata-blankgrabber/08-triage-overview-10of10.png)
*Figure 2: Triage: overall 10/10, tagged BlankGrabber.*

---

## Timeline

| Date (UTC) | Event |
|---|---|
| Nov 26, 2026 23:52 | `HakunaMatataBuilder.exe` analyzed in a public ANY.RUN run (submitted by someone else) |
| Nov 27, 2026 05:51 | Same file analyzed on Triage across four Windows VMs (submitted by someone else) |
| Dec 2, 2026 | Evidence captured from both sandboxes; VirusTotal lookups for all three files |
| Dec 2, 2026 | Write-up published |

---

## Background: what HakunaMatata is

HakunaMatata is a **ransomware builder**: a tool that generates file-encrypting ransomware and a ransom note. The window shown in the sandbox (below) offers exactly that: an extension list, a ransom-note editor and a "BUILD LOCKER" button.

BlankGrabber is, in ANY.RUN's description, "an infostealer written in Python… an open-source malware, with its code available on GitHub."

In this sample the two are combined: the BlankGrabber stealer is packaged inside a file presented as the HakunaMatata builder.

---

## Infection chain

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 360, "nodeSpacing": 40, "rankSpacing": 35}}}%%
flowchart TB
    U(["<b>Delivery</b><br/>not observed: both sandbox runs<br/>are public submissions by others"])
    U -.-> A
    A(["<b>HakunaMatataBuilder.exe</b><br/>32-bit .NET wrapper, 6.2 MB"])
    subgraph L1["What the user sees"]
        direction TB
        B(["<b>%TEMP%\explorer.exe</b><br/>decoy (HAKUNAMATATA YARA)"])
        B2(["<b>Hakuna Matata Ransomware Builder 2.3</b><br/>extension list, build options,<br/>ransom-note editor"])
        B3(["No files encrypted<br/>in either sandbox"])
        B --> B2 --> B3
    end
    subgraph L2["Behind the window: BlankGrabber"]
        direction TB
        C(["<b>%TEMP%\svchost.exe</b><br/>BlankGrabber, PyInstaller<br/>(BLANKSTEALER YARA)"])
        D(["<b>Defender tampering</b><br/>Add-MpPreference exclusion<br/>Set-MpPreference: protections off<br/>MpCmdRun -RemoveDefinitions -All"])
        E(["<b>Collection</b><br/>processes, antivirus, systeminfo<br/>Wi-Fi profiles, clipboard, screenshots<br/>19 images to a blank-named folder"])
        F(["<b>rar.exe -hp1234</b><br/>password-protected archive"])
        G(["<b>ip-api[.]com</b> IP check<br/>then <b>discord[.]com</b>"])
        C --> D --> E --> F --> G
    end
    A -->|drops + runs| B
    A -->|drops + runs| C
    classDef wrapper fill:#1f2937,stroke:#9ca3af,color:#f9fafb
    classDef decoy fill:#1e3a8a,stroke:#93c5fd,color:#eff6ff
    classDef mal fill:#7f1d1d,stroke:#fca5a5,color:#fef2f2
    classDef unk fill:#111827,stroke:#6b7280,color:#d1d5db,stroke-dasharray:5 5
    class U unk
    class A wrapper
    class B,B2,B3 decoy
    class C,D,E,F,G mal
```

*Chain as recorded in the ANY.RUN run. Dashed: not observed. Grey: wrapper. Blue: what the user sees. Red: BlankGrabber activity.*

### 1. The lure: a builder that seems to work

In the ANY.RUN recording, running `HakunaMatataBuilder.exe` opens a "Hakuna Matata Ransomware Builder 2.3" window with an extension list, build options and a ransom-note editor ("What happened? … How to recover files").

![ANY.RUN: the "Hakuna Matata Ransomware Builder 2.3" window shown after HakunaMatataBuilder.exe ran, with extension list, ransom-note text and BUILD LOCKER button](images/hakunamatata-blankgrabber/01-anyrun-decoy-builder-window.jpg)
*Figure 3: The window the person running the file sees (native sandbox frame).*

The wrapper writes `%TEMP%\explorer.exe` (357 KB) and starts it at the same moment as the stealer. ANY.RUN's HAKUNAMATATA YARA rule matched both the wrapper and this `explorer.exe`, and VirusTotal lists the same hash as `Hakuna Matata 2.3.exe` (45/68, label `trojan.msil/hakunamatata`). **No files were encrypted in either sandbox.**

![VirusTotal: the decoy explorer.exe, listed as Hakuna Matata 2.3.exe, 45 of 68 vendors, label trojan.msil/hakunamatata](images/hakunamatata-blankgrabber/07-vt-decoy-hakunamatata-45of68.png)
*Figure 4: The decoy on VirusTotal.*

The wrapper itself is a small 32-bit .NET program (original file name `payload.exe`). Its debug path is `C:\Users\Administrator\Downloads\AssemblyClonerTool\payload\obj\Debug\payload.pdb`.

### 2. The real payload: BlankGrabber named `svchost.exe`

At the same time, the wrapper writes a 5.8 MB file to `%TEMP%\svchost.exe` and runs it. `svchost.exe` is the name of a core Windows process, which runs from `C:\Windows\System32`; ANY.RUN flags this copy as "System-named executable launched from non-standard directory".

The file is a PyInstaller bundle. It unpacks a full Python 3.10 runtime into `%TEMP%\_MEI####\`, together with:

- `blank.aes`: the encrypted main script, a file name used by BlankGrabber.
- `rar.exe` and `rarreg.key`: WinRAR's command-line tool and a license file; `rar.exe` is later used to pack the collected files.

ANY.RUN's BLANKSTEALER YARA rule, its network rule (`STEALER [ANY.RUN] BlankGrabber (SkochGrabber) Generic External IP Check`) and Triage all identify the family as BlankGrabber. On VirusTotal this file scores 44/70 (label `trojan.znyonm/python`); its last analysis there was about four months ago, under the name `waitfor.exe`.

![ANY.RUN process tree: HakunaMatataBuilder.exe starting a chain of svchost.exe processes tagged blankgrabber, which start cmd and powershell processes](images/hakunamatata-blankgrabber/02-anyrun-process-tree.png)
*Figure 5: The process tree: the wrapper starts `svchost.exe` (tagged blankgrabber), which relaunches itself and then runs the Defender commands.*

![VirusTotal: the dropped svchost.exe, 44 of 70 vendors, label trojan.znyonm/python](images/hakunamatata-blankgrabber/06-vt-blankgrabber-svchost-44of70.png)
*Figure 6: The BlankGrabber payload on VirusTotal.*

### 3. Switching off Microsoft Defender

About three seconds after start, before it copies any files, the stealer runs three Defender commands (as recorded by ANY.RUN):

```
[7904] powershell -Command Add-MpPreference -ExclusionPath 'C:\Users\admin\AppData\Local\Temp\svchost.exe'

[7912] powershell Set-MpPreference -DisableIntrusionPreventionSystem $true -DisableIOAVProtection $true
         -DisableRealtimeMonitoring $true -DisableScriptScanning $true -EnableControlledFolderAccess Disabled
         -EnableNetworkProtection AuditMode -Force -MAPSReporting Disabled -SubmitSamplesConsent NeverSend

[9196] "C:\Program Files\Windows Defender\MpCmdRun.exe" -RemoveDefinitions -All
```

![ANY.RUN process details for the three Defender commands: Add-MpPreference exclusion, Set-MpPreference disabling protections, MpCmdRun RemoveDefinitions](images/hakunamatata-blankgrabber/03-anyrun-defender-tampering.png)
*Figure 7: The three Defender commands in ANY.RUN's process details.*

These add an exclusion for the stealer, switch off real-time, script, download (IOAV) and network-attack (IPS) protection, stop reporting and sample submission to Microsoft, and reset Defender's definitions (ANY.RUN: "Resets Windows Defender malware definitions to the base version"). In the sandbox the stealer ran at high integrity after a UAC consent prompt.

### 4. Collecting data

The stealer then runs these collection steps:

| What | How |
|---|---|
| Running processes and installed antivirus | `tasklist /FO LIST`, `WMIC /Namespace:\\root\SecurityCenter2 Path AntivirusProduct` |
| System details and graphics card | `systeminfo`, WMIC (operating system, computer system, system UUID, video controller), `getmac` |
| Saved Wi-Fi profiles | `netsh wlan show profile` |
| Clipboard | `powershell Get-Clipboard` |
| Screenshots | Base64-encoded PowerShell (ANY.RUN: "Captures screenshot (POWERSHELL)") |
| Personal data and crypto wallets | ANY.RUN flags "Actions looks like stealing of personal data" and "Possible stealing from crypto wallets" for the stealer process |
| The user's files | Copied 19 image files (`.jpg`, `.png`) from the sandbox user's Desktop, Pictures and Downloads folders into a staging folder |
| A map of the user's folders | `tree /A /F` |

**The staging folder has no visible name.** In the ANY.RUN run its name was made only of whitespace and invisible Unicode characters (U+2007, U+200F right-to-left mark, U+2009, U+2001, U+200B zero-width space, U+00A0, U+2008). Copied files went to `%TEMP%\<invisible>\Common Files\Desktop\`, `…\Pictures\` and `…\Downloads\`.

![ANY.RUN file modifications: svchost.exe writing images into Temp\<blank-named folder>\Common Files\Desktop and Pictures](images/hakunamatata-blankgrabber/09-anyrun-staged-user-files.png)
*Figure 8: The stealer copying the sandbox user's images into the blank-named staging folder (19 files in total).*

### 5. Sending it to Discord

The collected files are packed with the bundled `rar.exe` using a fixed password:

```
rar.exe a -r -hp"1234" "%TEMP%\9aIrB.zip" *
```

The stealer then looks up the machine's public IP via `ip-api[.]com` and contacts `discord[.]com` (DNS and TLS SNI), which ANY.RUN reports as "Attempting to use instant messaging service". The Discord webhook URL was not visible in either sandbox's public data, so it is not listed here.

![ANY.RUN network threats: BlankGrabber external IP check rule, ip-api.com lookup and discord.com DNS and TLS SNI from svchost.exe](images/hakunamatata-blankgrabber/04-anyrun-network-threats-blankgrabber-discord.png)
*Figure 9: Network detections in the ANY.RUN run.*

---

## What we could not confirm

> [!NOTE]
> - **How the file is distributed.** Both sandbox runs are public submissions by others (ANY.RUN, November 26; Triage, November 27); neither shows where the file came from.
> - **The Discord webhook.** It was not visible in either sandbox's public data.
> - **What exactly was sent.** The sandbox shows the archive being created and Discord being contacted, not the upload contents.

---

## Indicators of Compromise

### Files

| File | SHA-256 | MD5 |
|---|---|---|
| `HakunaMatataBuilder.exe` (wrapper, 6.2 MB) | `32c17652d98ae3781b562e3dabd5bf31d4722e1f574bb11b2aadb6a7b38dae22` | `1f522589ebd3ffc07919f3b51582122c` |
| `%TEMP%\svchost.exe` (BlankGrabber, 5.8 MB) | `facba0d8115b74521167fcadef2d6ae108cf41bf0c410b141b1c1b232b57720a` | `50c5a0fa2d51eb219191d886eba7892b` |
| `%TEMP%\explorer.exe` (decoy, 357 KB) | `75d671aaef845011c6bb680b9ed4259b79711a57d6f35ded3577b321efa6cee4` | `9cb647e411fae3e3e22733ae173f001f` |

Wrapper SHA-1: `8625e2330c8cbba743cb28edb497b3cfcbba75b2` · imphash: `f34d5f2d4577ed6d9ceec516c1f5a744`

### Static

- PDB path: `C:\Users\Administrator\Downloads\AssemblyClonerTool\payload\obj\Debug\payload.pdb`
- PyInstaller extraction folder containing `blank.aes`, `rar.exe`, `rarreg.key`, `python310.dll`

### Network

| Indicator | Note |
|---|---|
| `ip-api[.]com` | External IP lookup by the stealer (legitimate service) |
| `discord[.]com` | Contacted by the stealer after the IP lookup (legitimate service) |

### Host

- `%TEMP%\svchost.exe` and `%TEMP%\explorer.exe`: Windows process names running from a user Temp folder
- A folder in `%TEMP%` whose name consists only of whitespace and invisible Unicode characters, containing `Common Files\Desktop`, `Pictures`, `Downloads`
- A Defender exclusion path pointing at `%TEMP%\svchost.exe`
- `MpCmdRun.exe -RemoveDefinitions -All`

---

## Detection ideas

<details>
<summary><b>Defender tampering (Microsoft Defender for Endpoint / KQL)</b></summary>

```kql
DeviceProcessEvents
| where Timestamp > ago(7d)
| where (FileName =~ "powershell.exe" and ProcessCommandLine has_any ("Add-MpPreference", "Set-MpPreference")
         and ProcessCommandLine has_any ("-ExclusionPath", "-DisableRealtimeMonitoring", "-DisableIOAVProtection"))
     or (FileName =~ "MpCmdRun.exe" and ProcessCommandLine has "-RemoveDefinitions")
| project Timestamp, DeviceName, AccountName, FileName, ProcessCommandLine,
          InitiatingProcessFileName, InitiatingProcessFolderPath
```

</details>

<details>
<summary><b>Windows process names running from the wrong place</b></summary>

```kql
DeviceProcessEvents
| where Timestamp > ago(7d)
| where FileName in~ ("svchost.exe", "explorer.exe", "lsass.exe", "csrss.exe", "winlogon.exe")
| where FolderPath has @"\AppData\"
| project Timestamp, DeviceName, AccountName, FolderPath, ProcessCommandLine, SHA256,
          InitiatingProcessFileName
```

</details>

<details>
<summary><b>Sigma-style: stealer survey burst from a Temp process</b></summary>

```yaml
title: Stealer-style discovery from process in user Temp
logsource: { product: windows, category: process_creation }
detection:
  parent:
    ParentImage|contains: '\AppData\Local\Temp\'
  child:
    CommandLine|contains:
      - 'netsh wlan show profile'
      - 'Get-Clipboard'
      - 'SecurityCenter2 Path AntivirusProduct'
      - 'tree /A /F'
  condition: parent and child
level: high
```

</details>

<details>
<summary><b>Network</b></summary>

Alert when a process running from `%TEMP%` or `%APPDATA%` contacts `ip-api[.]com` and then `discord[.]com` within a minute or so. On corporate networks, Discord webhook traffic from anything other than the Discord client is worth a look.

</details>

---

## Sources

Credit to the public platforms whose data this write-up relies on:

- **ANY.RUN**: sandbox run of `HakunaMatataBuilder.exe` (frames, process details, files, network threats)  
  https://app.any.run/tasks/05a337b4-6443-4274-9cb5-af8c3055693c
- **ANY.RUN text report**: behavior list, dropped-file hashes, YARA matches  
  https://any.run/report/05a337b4-6443-4274-9cb5-af8c3055693c/summary/html
- **Triage (Recorded Future)**: analysis on four Windows VMs, overall score 10/10  
  https://tria.ge/261127-gkhgzayw4q
- **VirusTotal**: wrapper `HakunaMatataBuilder.exe`, 52/70  
  https://www.virustotal.com/gui/file/32c17652d98ae3781b562e3dabd5bf31d4722e1f574bb11b2aadb6a7b38dae22
- **VirusTotal**: BlankGrabber payload `svchost.exe`, 44/70  
  https://www.virustotal.com/gui/file/facba0d8115b74521167fcadef2d6ae108cf41bf0c410b141b1c1b232b57720a
- **VirusTotal**: decoy `explorer.exe` ("Hakuna Matata 2.3.exe"), 45/68  
  https://www.virustotal.com/gui/file/75d671aaef845011c6bb680b9ed4259b79711a57d6f35ded3577b321efa6cee4
