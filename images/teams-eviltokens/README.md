# Screenshots: Fake Teams Meeting Page Runs a Microsoft 365 Device Code Phishing Flow (EvilTokens) (Published November 26, 2026)

**Campaign write-up:** [fake-teams-meeting-eviltokens-device-code-phishing.md](../../fake-teams-meeting-eviltokens-device-code-phishing.md)

**Campaign data:** [IOCs](../../iocs/fake-teams-meeting-eviltokens-device-code-phishing.csv) · [Detection rules](../../detections/fake-teams-meeting-eviltokens-device-code-phishing/)

| File | What it shows | In the write-up |
|---|---|---|
| [eviltokens-00-infection-chain.svg](eviltokens-00-infection-chain.svg) | Attack chain diagram | No |
| [eviltokens-01-teams-lure.jpg](eviltokens-01-teams-lure.jpg) | Fake Microsoft Teams page reading "Sign in to join your meeting" with a "Proxima Group" meeting card and a "Get verification code" button | Yes |
| [eviltokens-02-device-code.jpg](eviltokens-02-device-code.jpg) | Fake Teams page showing "Your verification code: DDRSNYRJS" with Copy code and Join meeting buttons and "Code expires in 10:00" | Yes |
| [eviltokens-03-enter-code.jpg](eviltokens-03-enter-code.jpg) | Real Microsoft "Enter code to allow access" page open in a pop-up over the fake Teams page | Yes |
| [eviltokens-04-ms-signin.jpg](eviltokens-04-ms-signin.jpg) | Real Microsoft sign-in page reading "You're signing in to Microsoft Authentication Broker on another device located in Denmark" | Yes |
| [eviltokens-05-signin-approved.jpg](eviltokens-05-signin-approved.jpg) | Fake "Sign-in approved" screen with "Approval confirmed – Legitimate Request. Approved by Microsoft" and a progress tracker | Yes |
| [eviltokens-06-window-closed.jpg](eviltokens-06-window-closed.jpg) | Fake "Microsoft sign-in window closed" screen with an "Open Microsoft sign-in again" button | Yes |
| [eviltokens-device-code-swimlane.svg](eviltokens-device-code-swimlane.svg) | Swimlane chart of the device code phishing flow across the victim, the fake Teams page, the EvilTokens backend and Microsoft | Yes |
