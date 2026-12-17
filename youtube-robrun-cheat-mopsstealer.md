---
title: "Highjacked YouTube Channel - \"Rob Run Cheat\" Video Sideloads a Payload Vendors Label MopsStealer (Published December 3, 2026)"
date: 2026-12-03
tags: [malware, stealer, mopsstealer, youtube, game-cheat, dll-sideloading, mediafire, threat-intel]
---

# YouTube "Rob Run Cheat" Video Sideloads a Payload Vendors Label MopsStealer (Published December 3, 2026)

![family](https://img.shields.io/badge/family-MopsStealer%20(Ikarus%20label)-b91c1c) ![type](https://img.shields.io/badge/type-trojan%20%2F%20stealer-c2410c) ![lure](https://img.shields.io/badge/lure-YouTube%20%22free%20cheat%22-6d28d9) ![audience](https://img.shields.io/badge/audience-gamers-4b5563) ![published](https://img.shields.io/badge/published-2026--12--03-1f6feb)

> [!IMPORTANT]
> **Key findings**
> - A YouTube video on a 541K-subscriber channel offers a free "Rob Run cheat" and links a password-protected archive on MediaFire. The description tells viewers to disable their antivirus and Windows SmartScreen.
> - The archive holds a renamed **Notepad++ updater (WinGup)**, its `gup.xml`, and a bundled `libcurl.dll`. Running the updater loads the DLL (DLL sideloading).
> - Hidden PowerShell then adds **Microsoft Defender exclusions** for `C:\ProgramData`, `C:\ProgramData\Windows\Microsoft`, `C:\ProgramData\Microsoft\Windows` and `%TEMP%`, and drops a payload disguised as `sihost.exe`.
> - The payload is detected by **32 of 61** vendors on VirusTotal. Ikarus names it `Trojan-Spy.Win64.MopsStealer`, and a THOR YARA rule for a CMSTPLUA **UAC bypass** matches it.
> - On December 3, 2026, MediaFire **blocked the archive** as malicious.

**Contents:** [Summary](#summary) · [Infection chain](#infection-chain) · [What we did not observe](#what-we-did-not-observe) · [Link to published TrojanPony research](#link-to-published-trojanpony-research) · [Indicators of Compromise](#indicators-of-compromise) · [Detection ideas](#detection-ideas) · [Sources](#sources)

**TL;DR:** A YouTube video titled "Rob Run Cheat 2026: Free Undetected Cheat Showcase and Download Guide (PC, Hack)" links `RobRun.rar` on MediaFire (password `rob`). Inside is `LeagueClient.exe`, which is really the Notepad++ updater WinGup, next to a `libcurl.dll` that it loads on start. In two public sandbox runs, that chain silently added Defender exclusions through hidden PowerShell and dropped a 782 KB executable into `%TEMP%` under a random name. That file poses as the Windows `sihost.exe`, is detected by 32 of 61 VirusTotal vendors, and is labeled MopsStealer by Ikarus. The same three-file kit (renamed WinGup, `gup.xml`, malicious `libcurl.dll`) is what AIR Security describes in its "TrojanPony" report on fake AI coding-agent skills.

> [!WARNING]
> **Status (YouTube checked December 8, 2026; MediaFire checked December 3).** MediaFire shows "File Access Blocked: This file has been blocked for security reasons" for `RobRun.rar`, with a warning that the file "has been detected as malicious". The YouTube video is no longer available: its page shows "Video unavailable". It had 25,151 views when we reported it on December 3.

> [!CAUTION]
> **Be wary of free "undetected" cheats that ask you to disable your antivirus.** This one adds Microsoft Defender exclusions as soon as it runs.

---

## Summary

| | |
|---|---|
| **Lure** | YouTube video `NNcCTGRlc2g`, "Rob Run Cheat 2026: Free Undetected Cheat Showcase and Download Guide (PC, Hack)", channel Povagowani (541K subscribers) |
| **Download** | `mediafire[.]com/folder/9h8macsc72pgs/RobRun` → `RobRun.rar` (1.4 MB, password `rob`); backup link `bit[.]ly/3XKFDgK` (not followed) |
| **Loader** | `LeagueClient.exe` = WinGup for Notepad++ 5.31 (expired signature), sideloading the bundled `libcurl.dll` |
| **Defense evasion** | Hidden PowerShell `Add-MpPreference -ExclusionPath` for four folders, then `gpupdate /force` |
| **Payload** | `%TEMP%\<8 random characters>.exe`, SHA-256 `c124ff59…6b56`, poses as `sihost.exe` |
| **Classification** | VirusTotal 32/61, popular label `trojan.knotweed/fakems`; Ikarus `Trojan-Spy.Win64.MopsStealer`; THOR YARA `HKTL_UAC_Bypass_CMSTPLUA_COM_May21` |
| **Status** | MediaFire file blocked (December 3, 2026); YouTube video unavailable (December 8, 2026) |
| **Sandbox reports** | [ANY.RUN f0979be1](https://app.any.run/tasks/f0979be1-3b73-4b8e-acc2-dd4a38f31ef5) and [ANY.RUN 0eaa845b](https://app.any.run/tasks/0eaa845b-3170-4046-b205-b2489f38a32e) (Windows 10 x64, December 3, 2026), both "Malicious activity" |

---

## Infection chain

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 360, "nodeSpacing": 40, "rankSpacing": 35}}}%%
flowchart TB
    subgraph LU["Lure"]
        direction TB
        L1(["<b>YouTube NNcCTGRlc2g</b><br/>#quot;Rob Run Cheat 2026#quot;, Povagowani,<br/>541K subscribers"])
        L2(["<b>mediafire[.]com/folder/9h8macsc72pgs</b><br/>RobRun.rar, password #quot;rob#quot;"])
        L1 -->|description link| L2
    end
    subgraph LO["Loader"]
        direction TB
        P1(["<b>LeagueClient.exe</b><br/>renamed WinGup for Notepad++ 5.31"])
        P2(["<b>libcurl.dll</b><br/>14.4 MB, loaded from the same folder"])
        P1 -->|DLL sideloading| P2
    end
    subgraph EV["Defense evasion"]
        direction TB
        E1(["<b>powershell.exe (hidden)</b><br/>Add-MpPreference -ExclusionPath<br/>C:\ProgramData, ...\Windows\Microsoft,<br/>...\Microsoft\Windows, %TEMP%"])
        E2(["<b>gpupdate /force</b>"])
        E1 --> E2
    end
    D(["<b>%TEMP%\JUr3pAdA.exe</b> (random name)<br/>poses as sihost.exe, VirusTotal 32/61,<br/>Ikarus: MopsStealer"])
    L2 --> P1
    P2 --> E1
    E2 --> D
    class L1,L2 lure
    class P1 legit
    class P2,E1,E2,D mal
    classDef lure fill:#4c1d95,stroke:#c4b5fd,color:#f5f3ff
    classDef legit fill:#374151,stroke:#9ca3af,color:#f9fafb
    classDef mal fill:#7f1d1d,stroke:#fca5a5,color:#fef2f2
```

*Infection chain as recorded in two ANY.RUN runs on December 3, 2026. Purple: lure. Grey: legitimate signed program. Red: malicious activity.*

<details>
<summary>Text version of the chain</summary>

```
YouTube NNcCTGRlc2g  ("Rob Run Cheat 2026", Povagowani)
        │  description: MediaFire link, password "rob", "Disable / remove antivirus"
        ▼
hxxps://www.mediafire[.]com/file/is03j2ql6cji4gx/RobRun.rar/file
        │  RobRun\gup.xml, RobRun\LeagueClient.exe, RobRun\libcurl.dll
        ▼
LeagueClient.exe   (WinGup for Notepad++ 5.31, expired signature)
        │  loads libcurl.dll from its own folder   ← "Potential DLL sideloading"
        ▼
powershell.exe -WindowStyle Hidden ... Add-MpPreference -ExclusionPath
        ├─ C:\ProgramData
        ├─ C:\ProgramData\Windows\Microsoft
        ├─ C:\ProgramData\Microsoft\Windows
        └─ $env:TEMP
gpupdate /force
        ▼
%TEMP%\VG2JtZex.exe  (run 1)  /  %TEMP%\JUr3pAdA.exe  (run 2)
        same SHA-256 c124ff59e1be8cb5938c6b01c6e35e21e2741f3a664125310d3968d15b176b56
```

</details>

### 1. Lure: a "free undetected cheat" video
The video was uploaded on December 2, 2026 to the channel Povagowani, which shows 541K subscribers and a verification checkmark. By December 3 it had 23,968 views. The description gives a MediaFire folder link, a Bitly "Backup Link", the archive password `rob`, and a support address, `RobRunSecret@gmail[.]com`. It also tells viewers what to do if the download fails:

> 1. Disable / remove antivirus (files are completely clean)
> ...
> 3. Disable Windows Smart Screen, as well as update the Visual C++ package

![YouTube video "Rob Run Cheat 2026" on the Povagowani channel with the MediaFire link, password and antivirus instructions](images/robrun-mopsstealer/robrun-01-youtube-lure.jpg)
*Figure 1: The lure video and its description. Source: YouTube.*

### 2. Download: a password-protected RAR on MediaFire
The folder `9h8macsc72pgs/RobRun` holds `RobRun.rar` (1.4 MB). The MediaFire file page says it was "Uploaded from Morocco on December 2, 2026 at 7:07 PM". The archive contains three files dated December 2, 2026, 8:06:

| File | Size |
|---|---|
| `RobRun\gup.xml` | 4,608 bytes |
| `RobRun\LeagueClient.exe` | 804,688 bytes |
| `RobRun\libcurl.dll` | 14,410,488 bytes |

![WinRAR showing gup.xml, LeagueClient.exe and libcurl.dll inside RobRun.rar, and the ANY.RUN file log showing LeagueClient.exe writing JUr3pAdA.exe](images/robrun-mopsstealer/robrun-02-archive-and-drop.jpg)
*Figure 2: The three files inside `RobRun.rar`. The file log below shows `LeagueClient.exe` writing the 782 KB `JUr3pAdA.exe` to `%TEMP%` at 123 seconds. Source: [ANY.RUN 0eaa845b](https://app.any.run/tasks/0eaa845b-3170-4046-b205-b2489f38a32e).*

### 3. Loader: the Notepad++ updater loads a bundled libcurl.dll
`LeagueClient.exe` is not a game client. Its file details read "WinGup for Notepad++ 5.31", and its code signature has expired. WinGup is the auto-updater that ships with Notepad++, and it loads `libcurl.dll` from its own folder. Placing a malicious `libcurl.dll` next to it means the trusted program runs the attacker's code. ANY.RUN flagged this as "Potential DLL sideloading behavior".

### 4. Defense evasion: Defender exclusions through hidden PowerShell
Right after the DLL loads, the chain starts PowerShell with a hidden window and runs `Add-MpPreference -ExclusionPath` for four locations: `C:\ProgramData`, `C:\ProgramData\Windows\Microsoft`, `C:\ProgramData\Microsoft\Windows` and `$env:TEMP`. It then runs `gpupdate /force`. Microsoft Defender does not scan files in excluded folders.

### 5. Payload: a fake sihost.exe
`LeagueClient.exe` then writes a 782 KB executable to `%TEMP%` with a random eight-character name (`VG2JtZex.exe` in the first run, `JUr3pAdA.exe` in the second; the SHA-256 is identical). Its version information claims to be a Microsoft file:

| Field | Value |
|---|---|
| Description | Operating System Service Module |
| Product | Microsoft Runtime Service |
| Original filename | `sihost.exe` |
| Version | 10.4.11642.862 |
| Signature | none |
| Compiled | December 3, 2026, 01:00:48 UTC |
| Imphash | `694a10f92efdb5ba9c32ad08fff67a41` |

The real `sihost.exe` (Shell Infrastructure Host) lives in `C:\Windows\System32` and is signed by Microsoft. On VirusTotal, 32 of 61 vendors flag the file. Labels include `Trojan-Spy.Win64.MopsStealer` (Ikarus), `Win64/Agent.CTJ` (ESET) and many `HackTool.Knotweed` variants; the popular threat label is `trojan.knotweed/fakems`. A VirusTotal community comment from THOR reports a match on the YARA rule `HKTL_UAC_Bypass_CMSTPLUA_COM_May21` (Florian Roth, Nextron Systems), which "detects UAC bypass using CMSTPLUA COM interface". VirusTotal lists `RobRun.rar` (21/60) and `RobRun.zip` (26/64) among the file's execution parents.

![VirusTotal showing 32 of 61 vendors flagging c124ff59... as malicious, file name sihost.exe, popular label trojan.knotweed/fakems](images/robrun-mopsstealer/robrun-04-virustotal-32-61.jpg)
*Figure 3: The dropped payload on VirusTotal. Source: [VirusTotal](https://www.virustotal.com/gui/file/c124ff59e1be8cb5938c6b01c6e35e21e2741f3a664125310d3968d15b176b56).*

### 6. MediaFire blocks the file
When we reran the chain on December 3, 2026, the MediaFire file page showed "File Access Blocked" and "PROCEED WITH CAUTION". Downloading now requires ticking "I understand this file has been detected as malicious".

![MediaFire page for RobRun.rar showing File Access Blocked, uploaded from Morocco on December 2, 2026](images/robrun-mopsstealer/robrun-03-mediafire-blocked.jpg)
*Figure 4: MediaFire's block page for `RobRun.rar`. Source: [ANY.RUN 0eaa845b](https://app.any.run/tasks/0eaa845b-3170-4046-b205-b2489f38a32e).*

---

## What we did not observe

In both sandbox runs the dropped payload ran for about half a second, read the computer name and the system languages, and then did nothing for the rest of the session (about 200 seconds in the second run). We saw:

- no network connections from the payload,
- no files written by the payload,
- no scheduled tasks created (the only `schtasks.exe` processes in the second run were our own queries), and
- no file named `RuntimeBroker.exe` under `C:\ProgramData\Windows\Microsoft`.

We therefore cannot show what the payload steals or where it sends data. The MopsStealer name is a vendor label (Ikarus), not something we confirmed by behavior.

---

## Link to published TrojanPony research

AIR Security's "TrojanPony" report describes fake AI coding-agent skills on GitHub that carry a renamed, signed Notepad++ updater, its stock `gup.xml`, and a malicious `libcurl.dll`. According to AIR, the DLL adds Defender exclusions and installs MopsStealer as `C:\ProgramData\Windows\Microsoft\RuntimeBroker.exe`. AIR also lists four scheduled tasks with Microsoft-style names, the mutex `Global\RuntimeBrokerAds`, and command-and-control on TCP ports 406 and 408. StepSecurity's follow-up repeats these and credits them to the original report.

The Rob Run archive uses the same three-file structure, and the Defender exclusions it adds include `C:\ProgramData\Windows\Microsoft`. The persistence and network indicators in those reports did not appear in our runs (see above), so this is a match on the delivery kit, not on payload behavior.

---

## Indicators of Compromise

> IOCs are defanged. Replace `[.]` with `.` before using them in tooling.

### Delivery
```
hxxps://www.youtube[.]com/watch?v=NNcCTGRlc2g          (channel Povagowani, UClmv858NOZjiVfuZMTFWC8w)
hxxps://www.mediafire[.]com/folder/9h8macsc72pgs/RobRun
hxxps://www.mediafire[.]com/file/is03j2ql6cji4gx/RobRun.rar/file
hxxps://bit[.]ly/3XKFDgK                                (listed as "Backup Link"; not followed)
RobRunSecret@gmail[.]com                                (support address in the video description)
```

### Files
```
RobRun.rar                      password: rob
RobRun\LeagueClient.exe         WinGup for Notepad++ 5.31, 804,688 bytes
RobRun\libcurl.dll              14,410,488 bytes
RobRun\gup.xml                  4,608 bytes

Dropped payload (random name in %TEMP%, e.g. VG2JtZex.exe, JUr3pAdA.exe)
  MD5     706dfed6fb828056765d164a44ed5efe
  SHA-1   81b58dfba54cb4943cd0c3c9648f6cdf8f5d367c
  SHA-256 c124ff59e1be8cb5938c6b01c6e35e21e2741f3a664125310d3968d15b176b56
  Imphash 694a10f92efdb5ba9c32ad08fff67a41
```

Hashes for `LeagueClient.exe`, `libcurl.dll` and the archive are in the IOC tabs of the ANY.RUN reports.

### Host artifacts
```
Defender exclusions: C:\ProgramData
                     C:\ProgramData\Windows\Microsoft
                     C:\ProgramData\Microsoft\Windows
                     %TEMP%
%TEMP%\<8 random letters and digits>.exe   (version info "Operating System Service Module", OriginalFilename sihost.exe)
```

### Behavioral
- A file named like a game client (`LeagueClient.exe`) whose version info is WinGup / Notepad++, running from a user or temp folder
- `libcurl.dll` loaded by `gup.exe`-type binaries outside `Program Files\Notepad++`
- `powershell.exe -WindowStyle Hidden` running `Add-MpPreference -ExclusionPath`, followed by `gpupdate /force`
- An executable in `%TEMP%` whose OriginalFilename is `sihost.exe`

---

## Detection ideas

<details>
<summary><b>Show detection rules</b></summary>

```yaml
title: WinGup (Notepad++ updater) running outside Notepad++ folder
logsource: { category: process_creation, product: windows }
detection:
  sel:
    Product|contains: 'Notepad++'
    Description|contains: 'WinGup'
  filter:
    Image|contains: '\Notepad++\'
  condition: sel and not filter
level: high
```

```yaml
title: Hidden PowerShell adds Defender exclusion for ProgramData or TEMP
logsource: { category: process_creation, product: windows }
detection:
  sel:
    Image|endswith: '\powershell.exe'
    CommandLine|contains: 'Add-MpPreference'
    CommandLine|contains: '-ExclusionPath'
  paths:
    CommandLine|contains:
      - 'ProgramData'
      - 'TEMP'
  condition: sel and paths
level: high
```

```yaml
title: Executable masquerading as sihost.exe outside System32
logsource: { category: process_creation, product: windows }
detection:
  sel:
    OriginalFileName: 'sihost.exe'
  filter:
    Image|startswith: 'C:\Windows\System32\'
  condition: sel and not filter
level: high
```

</details>

---

## Sources

Credit to the public platforms and research this write-up relies on:

- **ANY.RUN**: first sandbox run of `RobRun.rar` (DLL sideloading, Defender exclusions, dropped payload)  
  https://app.any.run/tasks/f0979be1-3b73-4b8e-acc2-dd4a38f31ef5
- **ANY.RUN**: second sandbox run (archive contents, MediaFire block page, second payload drop, scheduled-task check)  
  https://app.any.run/tasks/0eaa845b-3170-4046-b205-b2489f38a32e
- **VirusTotal**: detections, version info, imphash, execution parents and THOR YARA comment for the payload  
  https://www.virustotal.com/gui/file/c124ff59e1be8cb5938c6b01c6e35e21e2741f3a664125310d3968d15b176b56
- **AIR Security**: "TrojanPony" report on the renamed Notepad++ updater / `libcurl.dll` kit and MopsStealer (scheduled tasks, mutex, C2 ports)  
  https://www.air.security/blog-posts/trojanpony
- **StepSecurity**: TrojanPony fork analysis  
  https://www.stepsecurity.io/blog/trojanpony-fake-ai-agent-skill-forks-analysis
- **Splunk Security Content**: background on CMLUA / CMSTPLUA UAC bypass detection  
  https://research.splunk.com/endpoint/f87b5062-b405-11eb-a889-acde48001122
