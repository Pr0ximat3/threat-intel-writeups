# Threat Intel Write-ups

Independent threat-intelligence research into malware and phishing campaigns that abuse
trusted platforms — GitHub, YouTube, file hosts, and fake "download" and "verify you are
human" pages — to deliver infostealers, loaders, and credential-phishing flows.

Each write-up traces a campaign from the initial lure to the payload, backed by public
[ANY.RUN](https://any.run) sandbox runs and passive open-source intelligence, and ends
with defanged indicators of compromise.

**Author:** Independent researcher ([github.com/Pr0ximat3](https://github.com/Pr0ximat3)) · research conducted on the side.

## Write-ups

| Published | Write-up | Malware family / type | Lure / audience | Focus | Data |
|---|---|---|---|---|---|
| Dec 3, 2026 | [YouTube "Rob Run cheat" video sideloads a payload vendors label MopsStealer](youtube-robrun-cheat-mopsstealer.md) | Payload labeled MopsStealer by Ikarus (trojan / stealer) | Gamers (YouTube "free undetected cheat" video) | A renamed Notepad++ updater sideloads a bundled libcurl.dll, adds Defender exclusions and drops a fake sihost.exe; MediaFire blocked the archive | [IOCs](iocs/youtube-robrun-cheat-mopsstealer.csv) · [Screenshots](images/robrun-mopsstealer/) · [Rules](detections/youtube-robrun-cheat-mopsstealer/) |
| Dec 2, 2026 | [A "free" HakunaMatata ransomware builder infects its user with BlankGrabber](hakunamatata-builder-blankgrabber.md) | BlankGrabber (Python infostealer) | Ransomware-builder seekers (fake HakunaMatata builder) | A trojanized ransomware builder shows a HakunaMatata builder window while BlankGrabber disables Defender, collects data and contacts Discord | [IOCs](iocs/hakunamatata-builder-blankgrabber.csv) · [Screenshots](images/hakunamatata-blankgrabber/) · [Rules](detections/hakunamatata-builder-blankgrabber/) |
| Nov 29, 2026 | [YouTube "GTA 6 PC download" videos lead to a Go stealer](youtube-gta6-lures-go-stealer.md) | Go infostealer (no family named) | GTA 6 players (YouTube "PC download" videos) | Five YouTube lure campaigns funneling to a Go infostealer; one payload contacts the same server as an earlier GitHub lure | [IOCs](iocs/youtube-gta6-lures-go-stealer.csv) · [Screenshots](images/youtube-gta6/) |
| Nov 28, 2026 | [Fake Cloudflare "Verify You Are Human" ClickFix page delivers ArechClient2](lambardianviews-clickfix-arechclient2.md) | ArechClient2 / SectopRAT (RAT and stealer) | Web visitors (fake Cloudflare human check, ClickFix) | ClickFix social engineering: a fake human-check page tricks the victim into running a command that pulls ArechClient2 | [IOCs](iocs/lambardianviews-clickfix-arechclient2.csv) · [Screenshots](images/lambardianviews-arechclient2/) |
| Nov 27, 2026 | [Fake "GTA 6 Full Build" on GitHub ships a stealer-detected DLL](gta6-github-lure-go-stealer.md) | Go DLL detected as a stealer (no family named) | GTA 6 players (GitHub "Full Build" lure) | A GitHub release hides a malicious DLL alongside a legitimate program | [IOCs](iocs/gta6-github-lure-go-stealer.csv) · [Screenshots](images/gta6-github-cyberleek/) |
| Nov 26, 2026 | [Fake Teams meeting page runs a Microsoft 365 device-code phishing flow (EvilTokens)](fake-teams-meeting-eviltokens-device-code-phishing.md) | EvilTokens (device-code phishing kit) | Microsoft 365 users (fake Teams meeting invite) | OAuth device-code phishing against Microsoft 365 via a spoofed Teams meeting page | [IOCs](iocs/fake-teams-meeting-eviltokens-device-code-phishing.csv) · [Screenshots](images/teams-eviltokens/) · [Rules](detections/fake-teams-meeting-eviltokens-device-code-phishing/) |
| Nov 26, 2026 | [Fake "Ledger Live" on GitHub drops the Pentagon Python stealer](fake-ledger-live-pentagon-stealer.md) | Pentagon (Python infostealer) | Crypto-wallet users (fake Ledger Live on GitHub) | A crypto-wallet lure on GitHub delivering a Python stealer, with the fork network used to spread it | [IOCs](iocs/fake-ledger-live-pentagon-stealer.csv) · [Screenshots](images/ledger-pentagon/) · [Rules](detections/fake-ledger-live-pentagon-stealer/) |

## What's in this repo

| Folder | Contents |
|---|---|
| Write-ups (`*.md` at the top level) | One article per campaign, from the lure to the payload, with sandbox evidence and sources |
| [`iocs/`](iocs/) | Indicators of compromise for each write-up as CSV, ready to search or import. Defanged: replace `[.]` with `.` and `hxxp` with `http` before use. The `caution` column marks legitimate or shared infrastructure that should not be blocked on its own |
| [`detections/`](detections/) | Sigma detection rules from the write-ups, one file per rule |
| [`images/`](images/) | Screenshots and diagrams, one folder per campaign. Each folder links back to its write-up |
| [`scripts/check_defang.py`](scripts/check_defang.py) | Check that runs on every push and fails if a malicious domain, URL, IP or email appears live anywhere in the repo |

## How the research is done

- **Sandboxes only.** Every sample in these write-ups was run in a public sandbox: ANY.RUN for all seven, plus Triage for the HakunaMatata builder. Each write-up links its sandbox runs so the evidence can be checked.
- **Labels are attributed.** Malware family names come from sandboxes or antivirus vendors, and the write-ups say which.

## Tools and techniques

Dynamic sandbox analysis (ANY.RUN, Triage) · multi-engine detection data (VirusTotal) ·
GitHub API collection · infection-chain reconstruction · IOC extraction ·
Sigma detection rules · coordinated abuse reporting and takedown tracking.

> These write-ups are for defensive and educational purposes. Indicators are defanged and
> point to already-public malicious activity.

## License

Write-ups, indicators and rules are licensed under [CC BY 4.0](LICENSE): share and adapt them with credit.
