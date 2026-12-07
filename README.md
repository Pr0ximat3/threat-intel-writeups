# Threat Intel Write-ups

Independent threat-intelligence research into malware and phishing campaigns that abuse
trusted platforms — GitHub, YouTube, file hosts, and fake "download" and "verify you are
human" pages — to deliver infostealers, loaders, and credential-phishing flows.

Each write-up traces a campaign from the initial lure to the payload, backed by public
[ANY.RUN](https://any.run) sandbox runs and passive open-source intelligence, and ends
with defanged indicators of compromise.

**Author:** Independent researcher ([github.com/Pr0ximat3](https://github.com/Pr0ximat3)) · research conducted on the side.

## Write-ups

| Published | Write-up | Malware family / type | Lure / audience | Focus |
|---|---|---|---|---|
| Dec 3, 2026 | [YouTube "Rob Run cheat" video sideloads a payload vendors label MopsStealer](youtube-robrun-cheat-mopsstealer.md) | Payload labeled MopsStealer by Ikarus (trojan / stealer) | Gamers (YouTube "free undetected cheat" video) | A renamed Notepad++ updater sideloads a bundled libcurl.dll, adds Defender exclusions and drops a fake sihost.exe; MediaFire blocked the archive |
| Dec 2, 2026 | [A "free" HakunaMatata ransomware builder infects its user with BlankGrabber](hakunamatata-builder-blankgrabber.md) | BlankGrabber (Python infostealer) | Ransomware-builder seekers (fake HakunaMatata builder) | A trojanized ransomware builder shows a HakunaMatata builder window while BlankGrabber disables Defender, collects data and contacts Discord |
| Nov 29, 2026 | [YouTube "GTA 6 PC download" videos lead to a Go stealer](youtube-gta6-lures-go-stealer.md) | Go infostealer (no family named) | GTA 6 players (YouTube "PC download" videos) | Five YouTube lure campaigns funneling to a Go infostealer; one payload contacts the same server as an earlier GitHub lure |
| Nov 28, 2026 | [Fake Cloudflare "Verify You Are Human" ClickFix page delivers ArechClient2](lambardianviews-clickfix-arechclient2.md) | ArechClient2 / SectopRAT (RAT and stealer) | Web visitors (fake Cloudflare human check, ClickFix) | ClickFix social engineering: a fake human-check page tricks the victim into running a command that pulls ArechClient2 |
| Nov 27, 2026 | [Fake "GTA 6 Full Build" on GitHub ships a stealer-detected DLL](gta6-github-lure-go-stealer.md) | Go DLL detected as a stealer (no family named) | GTA 6 players (GitHub "Full Build" lure) | A GitHub release hides a malicious DLL alongside a legitimate program |
| Nov 26, 2026 | [Fake Teams meeting page runs a Microsoft 365 device-code phishing flow (EvilTokens)](fake-teams-meeting-eviltokens-device-code-phishing.md) | EvilTokens (device-code phishing kit) | Microsoft 365 users (fake Teams meeting invite) | OAuth device-code phishing against Microsoft 365 via a spoofed Teams meeting page |
| Nov 26, 2026 | [Fake "Ledger Live" on GitHub drops the Pentagon Python stealer](fake-ledger-live-pentagon-stealer.md) | Pentagon (Python infostealer) | Crypto-wallet users (fake Ledger Live on GitHub) | A crypto-wallet lure on GitHub delivering a Python stealer, with the fork network used to spread it |

## IT infrastructure diagrams

| Published | Diagram | What it covers |
|---|---|---|
| Dec 6, 2026 | [How Kerberos works, beginning to end](it-infrastructure-diagrams/kerberos.md) | Active Directory logon from password to access decision, which key locks each message, and where attacks happen |

## Tools and techniques

Dynamic sandbox analysis (ANY.RUN) · multi-engine triage (VirusTotal) · infrastructure
pivoting and enrichment (urlscan.io, Shodan, crt.sh, passive DNS) · GitHub / file-host
API collection · infection-chain reconstruction · IOC extraction · coordinated abuse
reporting and takedown tracking.

> These write-ups are for defensive and educational purposes. Indicators are defanged and
> point to already-public malicious activity.
