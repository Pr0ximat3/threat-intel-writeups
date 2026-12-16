---
title: "Fake \"GTA 6 Full Build\" on GitHub Ships a Stealer-Detected DLL Beside a Legitimate Program (Published November 27, 2026)"
date: 2026-11-27
tags: [stealer, golang, dll, github, github-pages, gta6, malware-distribution, threat-intel]
---

# Fake "GTA 6 Full Build" on GitHub Ships a Stealer-Detected DLL Beside a Legitimate Program (Published November 27, 2026)

![family](https://img.shields.io/badge/family-not%20named-4b5563) ![type](https://img.shields.io/badge/type-stealer--detected%20DLL-c2410c) ![lure](https://img.shields.io/badge/lure-fake%20GTA%206%20build%20on%20GitHub-6d28d9) ![audience](https://img.shields.io/badge/audience-gamers-4b5563) ![ANY.RUN](https://img.shields.io/badge/ANY.RUN-malicious-b91c1c) ![published](https://img.shields.io/badge/published-2026--11--27-1f6feb)

> [!IMPORTANT]
> **Key findings**
> - A GitHub organization page advertising a 209 GB **"GTA 6 CyberLeek Full Build"** sends visitors through three redirects, one a GitHub Pages site, to a ZIP file.
> - The ZIP holds a legitimate copy of **PotterDraw** renamed `install.exe` (0/68) and `d3dx9_26.dll`, a Go DLL that **38 of 67** engines detect, several as a stealer.
> - The `install.exe` process accessed the browser's cookie, autofill and history files and uploaded **656 KB** to `vibhe0[.]tattoo`.
> - It dropped a second executable that runs from the **Startup folder**.

**Contents:** [Summary](#summary) · [Infection chain](#infection-chain) · [Status (rechecked December 8, 2026, 19:50 UTC)](#status-rechecked-december-8-2026-1950-utc) · [Indicators of Compromise](#indicators-of-compromise) · [Sources](#sources)

**TL;DR:** A GitHub organization page advertising a 209 GB "GTA 6 CyberLeek Full Build" sends visitors through three redirects, one of them a GitHub Pages site, to a ZIP file. The ZIP contains a legitimate copy of the 3D modeling program **PotterDraw** renamed `install.exe`, and a malicious `d3dx9_26.dll` placed next to it. The DLL is a Go file that 38 of 67 antivirus engines detect, several of them as a stealer; no specific family is named. In the sandbox, the `install.exe` process accessed the browser's cookie, autofill and history files, uploaded about 650 KB to a server behind Cloudflare, and dropped a second executable that is run from the Startup folder.

> [!CAUTION]
> **There is no PC download of GTA 6.** Any "full build", "installer" or "launcher" for it is malware or a scam.

> **Campaign:** GitHub organization "GTA 6 CyberLeek Full Build" (images in [`images/gta6-github-cyberleek/`](images/gta6-github-cyberleek/)). This is a separate campaign from the YouTube lures (campaigns A to E) in [YouTube "GTA 6 PC Download" Videos Lead to a Go Stealer](youtube-gta6-lures-go-stealer.md); that write-up compares the two in its section A7.

---

## Summary

| | |
|---|---|
| **Lure** | `github[.]com/GTA-6-CyberLeek-Full-Build` (organization profile README) |
| **Redirect chain** | `shanxisaide[.]com` → `yiwvywwuxkaz.github[.]io` → `sh-mylike[.]com` |
| **Download** | `app-V521GGC0.zip` |
| **Loader** | `install.exe`: legitimate PotterDraw 1.0.8.0 (0/68 on VirusTotal, first seen 2021) |
| **Detected file** | `d3dx9_26.dll`: Go DLL, 38/67 on VirusTotal (several engines: stealer); no family named |
| **Technique** | DLL placed beside a legitimate program (the DLL load itself was not confirmed in the module list) |
| **C2** | `vibhe0[.]tattoo`, `buggergame[.]onl` (both behind Cloudflare) |
| **Persistence** | Dropped `RNyZi8Ng5asPa9DPaim9s.exe`, run from the Startup folder |
| **Sandbox report** | [ANY.RUN task 8b1af66c](https://app.any.run/tasks/8b1af66c-f658-4c40-a083-f48488d83e86/) (Windows 10 x64, 2026-11-23, verdict: malicious) |

---

## Infection chain


```mermaid
%%{init: {"flowchart": {"wrappingWidth": 360, "nodeSpacing": 40, "rankSpacing": 35}}}%%
flowchart TB
    subgraph LU["Lure"]
        direction TB
        L1(["<b>github[.]com/GTA-6-CyberLeek-Full-Build</b><br/>organization README: 209 GB full build,<br/>DOWNLOAD INSTALL.EXE badge"])
        L2(["<b>shanxisaide[.]com/s/file</b><br/>redirector"])
        L3(["<b>yiwvywwuxkaz.github[.]io/warrior/</b><br/>#quot;Package Setup#quot; on GitHub Pages"])
        L4(["<b>sh-mylike[.]com/kl/Warrior-Pearl</b><br/>download"])
        L5(["<b>app-V521GGC0.zip</b><br/>138 MB unpacked"])
        L1 --> L2 --> L3 --> L4 --> L5
    end
    subgraph G["Legitimate program"]
        direction TB
        G1(["<b>install.exe</b><br/>PotterDraw 1.0.8.0, VirusTotal 0/68"])
        G2(["<b>PotterDraw window</b><br/>shown to the user"])
        G1 --> G2
    end
    subgraph M["Placed beside it"]
        direction TB
        M1(["<b>d3dx9_26.dll</b><br/>Go DLL, VirusTotal 38/67"])
        M2(["<b>install.exe process</b><br/>accesses browser cookies,<br/>autofill and history"])
        M3(["<b>Uploads</b><br/>656 KB to vibhe0[.]tattoo<br/>4 KB to buggergame[.]onl"])
        M4(["<b>RNyZi8Ng5asPa9DPaim9s.exe</b><br/>run from the Startup folder"])
        M1 --> M2 --> M3
        M2 --> M4
    end
    L5 --> G1
    L5 --> M1
    class L1,L3,L4,L5 lure
    class L2 lure
    class G1 legit
    class G2 decoy
    class M1,M2,M3,M4 mal
    classDef lure fill:#4c1d95,stroke:#c4b5fd,color:#f5f3ff
    classDef legit fill:#374151,stroke:#9ca3af,color:#f9fafb
    classDef decoy fill:#1e3a8a,stroke:#93c5fd,color:#eff6ff
    classDef mal fill:#7f1d1d,stroke:#fca5a5,color:#fef2f2
    classDef unk fill:#111827,stroke:#6b7280,color:#d1d5db,stroke-dasharray:5 5
```

*Infection chain as recorded in the ANY.RUN run. `install.exe` is legitimate PotterDraw and should not be blocked by hash alone; file hashes are in the IOC section. Purple: lure. Grey: legitimate file or service. Blue: what the user sees. Red: malicious activity.*

<details>
<summary>Text version of the chain</summary>

```
github[.]com/GTA-6-CyberLeek-Full-Build/.github        lure page
  └─ hxxps://shanxisaide[.]com/s/file                 redirector
       └─ hxxps://yiwvywwuxkaz.github[.]io/warrior/      "Package Setup" (GitHub Pages)
            └─ hxxps://sh-mylike[.]com/kl/Warrior-Pearl     download
                 └─ app-V521GGC0.zip                 opened in WinRAR (138 MB unpacked)
                      ├─ install.exe                 legitimate PotterDraw (renamed)
                      ├─ d3dx9_26.dll                malicious DLL, side-loaded
                      └─ data.bin                    ~125 MB
                           install.exe + d3dx9_26.dll
                             ├─ chrome.exe (×10)
                             └─ RNyZi8Ng5asPa9DPaim9s.exe → Startup folder
```

</details>

### 1. The lure

The organization's only repository is `.github`, so its README is shown as the organization's profile page. Its description reads:

> How to install the ready files package: unpack, run install.exe as admin, pick a short path, let the stub stream and verify all 209 GB. Every game file lands now; the executable follows on November 23.

The page shows a "DOWNLOAD INSTALL.EXE" badge and badges reading "BY CYBERLEEK", "ONLINE INSTALLER", "BUILD FULL", "EXE NOV 23" and "PAYLOAD 209 GB".

### 2. Redirects

The download badge leads off GitHub to `shanxisaide[.]com/s/file`. From there the browser is passed to a GitHub Pages site with a random name, `yiwvywwuxkaz.github[.]io/warrior/`, and then to `sh-mylike[.]com/kl/Warrior-Pearl`, which serves the archive. Routing through GitHub Pages puts a trusted domain in the middle of the chain.

The Pages site is a page titled "Package Setup" that hides its destination in Base64 and forwards the visitor with JavaScript:

```javascript
const targetUrl = atob(targetUrlBase64)   // aHR0cHM6Ly9zaC1teWxpa2UuY29tL2tsL1dhcnJpb3ItUGVhcmw=
...
window.location.replace(destination)      // hxxps://sh-mylike[.]com/kl/Warrior-Pearl
```

It is published from the GitHub organization `yiwvywwuxkaz`, created on October 31, 2026. The organization holds two Pages repositories, `warrior` (created Nov 15) and `huang` (created Nov 14). Each contains only a README reading "GET YOUR DOWNLOAD HERE" and the same `index.html`, and both decode to the same `sh-mylike[.]com` address. The commit history of `warrior` is three commits in one minute: "Initial commit", "Upload project files" and "Add GitHub Pages download link".

### 3. The archive

`app-V521GGC0.zip` is saved to Downloads and opened in WinRAR. It holds three files that unpack to 138,227,616 bytes:

| File | Size | MD5 | VirusTotal |
|---|---|---|---|
| `install.exe` | 5.35 MB | `8a3871a90593aa3d4e57b33cefe9f070` | 0/68, first seen May 24, 2021 |
| `d3dx9_26.dll` | 8.05 MB | `d284a70a3ec8e18f637feebc66919db4` | **38/67**, first seen Nov 22, 2026 |
| `data.bin` | ~124.9 MB | not recorded | not checked |

The large `data.bin` makes the package look like real game data and pushes the unpacked size past the upload limits of many scanners.

![GitHub CyberLeek campaign: ANY.RUN: WinRAR showing the three files, and the browser panel showing the redirect chain](images/gta6-github-cyberleek/cyberleek-01-archive-and-chain.jpg)
*Figure 1: GitHub CyberLeek campaign: WinRAR extracting `app-V521GGC0.zip` (left) and ANY.RUN's browser panel recording the lure page, `shanxisaide[.]com/s/file`, the "Package Setup" page on `yiwvywwuxkaz.github[.]io/warrior/` and `sh-mylike[.]com/kl/Warrior-Pearl` (right).*

`install.exe` is run from inside WinRAR's temporary folder (`%TEMP%\Rar$EXa6672.26880\install.exe`). It was started twice during the run.

### 4. The legitimate program and the DLL

`install.exe` is not malicious on its own. Its file properties are those of **PotterDraw 1.0.8.0**, an open-source pottery modeling program, and VirusTotal has seen this exact file since 2021 under names such as `PotterDraw.exe` and `setup.exe`, with no detections.

Observed: the clean, five-year-old executable; a detected DLL with a Direct3D file name (`d3dx9_26.dll`) in the same folder; and the malicious behavior recorded inside the `install.exe` process. Windows searches a program's own folder for DLLs before the system folders. The load of `d3dx9_26.dll` was not confirmed in the module list.

The PotterDraw window opened and then stopped responding.

![GitHub CyberLeek campaign: ANY.RUN: the PotterDraw window and the install.exe process details](images/gta6-github-cyberleek/cyberleek-02-potterdraw-window.jpg)
*Figure 2: GitHub CyberLeek campaign: The "PotterDraw (Not Responding)" window on the sandbox desktop, with ANY.RUN's process details for `install.exe` (score 100/100).*

### 5. What the install.exe process did

`d3dx9_26.dll` is detected by 38 of 67 engines on VirusTotal. Several name it a stealer, but only generically:

| Engine | Detection |
|---|---|
| Malwarebytes | `Spyware.Stealer.GO` |
| ESET-NOD32 | `WinGo/Kryptik.AHZ Trojan` |
| Kaspersky | `Trojan.Win64.Goblin.j` |
| AliCloud | `Trojan[stealer]:Win/Convagent.gyf` |
| Antiy-AVL | `Trojan[PSW]/Win32.Convagent` |
| Microsoft | `Trojan:Win32/Ravartar!rfn` |

VirusTotal's consensus label is `trojan.yogi/convagent` with the categories trojan and spyware. No engine names a known stealer family.

In the sandbox, the `install.exe` process, running the DLL's code, did the following.

**Observed:**

- accessed the Edge profile's `History`, `Web Data` (autofill entries, addresses and saved payment cards) and `Network\Cookies` files. The saved-password store, `Login Data`, does not appear in the list of files it touched, although ANY.RUN still flags "Steals credentials from Web Browsers";
- launched Chrome with about ten child processes, a common way for stealers to read cookies through the browser itself;
- listed installed software through the registry.

**Flagged by ANY.RUN as possible (heuristic):**

- access to crypto wallet browser extensions (multiple wallet extension IDs found in the sample);
- access to password managers, 2FA apps, VPN clients, messengers, notes, FTP clients, email clients and cloud storage data;
- screenshot capability (YARA match).

ANY.RUN maps this to ATT&CK T1555.003 (Credentials from Web Browsers), T1552.001 (Credentials in Files), T1217 (Browser Information Discovery) and T1518 (Software Discovery).

### 6. Exfiltration

The `install.exe` process opened two HTTPS connections:

| Domain | IP | Data sent |
|---|---|---|
| `vibhe0[.]tattoo` | 172.67.140.245 (Cloudflare) | 656 KB |
| `buggergame[.]onl` | 172.67.177.239 (Cloudflare) | 4 KB |

The traffic is encrypted, so its contents are not visible. The 656 KB upload to `vibhe0[.]tattoo`, a domain registered four days earlier, started right after the browser files were accessed. Both domains sit behind Cloudflare, so the IP addresses are shared and should not be blocked on their own.

### 7. Persistence

Fifteen seconds after starting, the `install.exe` process wrote a 953 KB executable, `RNyZi8Ng5asPa9DPaim9s.exe` (MD5 `7107adefdc607e8e3a6dfe7102d0e07f`), to `%TEMP%`. That file then created a file in the **Startup folder** and was launched from there, so it runs at every logon. A second randomly named executable, `aeygaRFR0yePLcqVmTmLmTess3NcDR.exe`, also ran.

---

## Status (rechecked December 8, 2026, 19:50 UTC)

*Checked through registry records and the GitHub API. The sites were not visited.*

| Component | Status |
|---|---|
| Lure organization `GTA-6-CyberLeek-Full-Build` | Removed by GitHub (returns "not found") |
| Copy of the lure, `GTA-6-CyberLeek-Full-Build-Install` | Reported 2026-11-28; returns "not found" on 2026-11-30 |
| GitHub Pages redirectors `yiwvywwuxkaz/warrior` and `yiwvywwuxkaz/huang` | Reported November 28; account and repositories return "not found" |
| `shanxisaide[.]com`, `sh-mylike[.]com` | Still registered, no hold |
| `vibhe0[.]tattoo`, `buggergame[.]onl` | Still registered, no hold |

Removing the lure page does not break the chain. Other lures can link to the same domains.

---

## Indicators of Compromise

### Network

| Indicator | Role |
|---|---|
| `github[.]com/GTA-6-CyberLeek-Full-Build` | Lure |
| `hxxps://shanxisaide[.]com/s/file` | Redirector |
| `hxxps://yiwvywwuxkaz.github[.]io/warrior/` | Redirector (GitHub Pages) |
| `hxxps://yiwvywwuxkaz.github[.]io/huang/` | Redirector (GitHub Pages, same target) |
| `github[.]com/yiwvywwuxkaz` | GitHub organization hosting both Pages sites |
| `hxxps://sh-mylike[.]com/kl/Warrior-Pearl` | Download |
| `vibhe0[.]tattoo` | C2 / exfiltration |
| `buggergame[.]onl` | C2 |

### Files

| File | Hash | Verdict |
|---|---|---|
| `d3dx9_26.dll` (8.05 MB) | SHA-256 `a9011124354bae6560dfeedd67d661fd1f8aef82ba46c8140e8589b0eb6cb367`<br>MD5 `d284a70a3ec8e18f637feebc66919db4` | 38/67 on VirusTotal; several engines detect it as a stealer |
| `RNyZi8Ng5asPa9DPaim9s.exe` (953 KB) | MD5 `7107adefdc607e8e3a6dfe7102d0e07f` | Malicious (dropped, persists) |
| `install.exe` (5.35 MB) | SHA-256 `496d1c75257ec33af07d2095084736d71837f5191615ca6b166ca12097e30863`<br>MD5 `8a3871a90593aa3d4e57b33cefe9f070` | **Legitimate** PotterDraw; abused as loader. Do not block by hash alone |
| `app-V521GGC0.zip` | not recorded | Archive name in this run |

### Host

- PotterDraw (`install.exe`) running from `%TEMP%\Rar$EX*\` or `Downloads` with `d3dx9_26.dll` in the same folder
- That process reading `%LOCALAPPDATA%\Microsoft\Edge\User Data\Default\Network\Cookies`, `Web Data` and `History`
- That process starting `chrome.exe`
- A randomly named executable in `%TEMP%` that writes to the Startup folder

---

## Sources

Credit to the public platforms whose data this write-up relies on:

- **ANY.RUN**: sandbox run of the "GTA 6 Full Build" GitHub lure and download chain  
  https://app.any.run/tasks/8b1af66c-f658-4c40-a083-f48488d83e86
- **VirusTotal**: `d3dx9_26.dll`, 38/67 at publication (40/67 on December 2)  
  https://www.virustotal.com/gui/file/a9011124354bae6560dfeedd67d661fd1f8aef82ba46c8140e8589b0eb6cb367
- **VirusTotal**: `install.exe` (legitimate PotterDraw), 0/68  
  https://www.virustotal.com/gui/file/496d1c75257ec33af07d2095084736d71837f5191615ca6b166ca12097e30863
