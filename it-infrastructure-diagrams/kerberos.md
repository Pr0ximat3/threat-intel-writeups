# How Kerberos Works, Beginning to End (Published December 6, 2026)

Kerberos lets a user prove who they are without sending their password over the network. The domain controller, acting as the Key Distribution Center (KDC), issues sealed tickets. Each ticket can only be opened by whoever holds the right key.

This page covers a standard Active Directory password logon.

**Interactive version:** download [kerberos-interactive.html](kerberos-interactive.html) (use the "Download raw file" button) and open it in a browser. It steps through each message and has an attack view. It is a single file that loads nothing from the internet.

## The flow

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant K as KDC (domain controller)
    participant S as Target service
    Note over C: Password is turned into the user key
    rect rgba(127, 119, 221, 0.15)
    Note over C,K: Log in once
    C->>K: AS-REQ: username + timestamp locked with user key
    K->>C: AS-REP: TGT + session key 1
    end
    rect rgba(29, 158, 117, 0.15)
    Note over C,K: Ask for a service
    C->>K: TGS-REQ: TGT + authenticator + service name
    K->>C: TGS-REP: service ticket + session key 2
    end
    rect rgba(216, 90, 48, 0.15)
    Note over C,S: Use the service
    C->>S: AP-REQ: service ticket + authenticator
    S-->>C: AP-REP: client timestamp (optional)
    end
    Note over S: Compares PAC groups with its own permissions
```

## What locks each part

| Message | Contents | Locked with |
|---|---|---|
| AS-REQ | Timestamp (pre-authentication) | User key |
| AS-REP | TGT: identity, PAC, session key 1 | `krbtgt` key |
| AS-REP | Client copy of session key 1 | User key |
| TGS-REQ | Authenticator | Session key 1 |
| TGS-REP | Service ticket: identity, PAC, session key 2 | Service key |
| TGS-REP | Client copy of session key 2 | Session key 1, or a subkey the client sent |
| AP-REQ | Authenticator | Session key 2 |
| AP-REP | Timestamp copied from the authenticator | Session key 2 |

The PAC (Privilege Attribute Certificate) carries the user's SID and group SIDs.

## Where it gets attacked

<details>
<summary><b>Show attacks and what to look for</b></summary>

| Step | Attack | What to look for |
|---|---|---|
| Log on | Overpass-the-hash: use a stolen user key to request tickets | Unusual access to LSASS memory (Sysmon 10) |
| AS-REQ | Password spraying | Many 4771 failures with code 0x18 from one source |
| AS-REP | AS-REP roasting of accounts that do not require pre-authentication | 4768 with pre-authentication type 0 |
| TGS-REQ | Golden ticket: forge a TGT with the `krbtgt` key | 4769 with no earlier matching 4768 |
| TGS-REP | Kerberoasting: crack a service-account password offline | One user requesting many services in 4769; RC4 tickets (0x17) |
| AP-REQ | Silver ticket: forge a service ticket with the service key | Kerberos 4624 on the server with no matching 4769 |

These are starting points, not proof. A missing 4768 or 4769 can also mean that auditing is off, or that logs are not collected from every domain controller. Cached tickets and renewals can also break a simple match.

</details>

## Details the diagram leaves out

- **First AS-REQ:** Windows usually sends it without the timestamp. The KDC answers "pre-authentication required" and the client tries again.
- **Clocks:** computers must be within 5 minutes of each other by default.
- **Ticket lifetime:** the default is 10 hours for both ticket types. A TGT can be renewed for up to 7 days.
- **PAC checks:** a service may ask a domain controller to verify the PAC signature. This does not happen for every service.
- **RC4:** Windows updates from April 2026 make AES the default for service tickets when an account has no explicit encryption setting. RC4 can still appear where it is configured. AES tickets can still be attacked offline if the password is weak.
- **Not covered:** smart cards, delegation, FAST armoring and trusts between domains.

## Sources

- **IETF:** Kerberos V5 message formats and keys
  - https://www.rfc-editor.org/rfc/rfc4120.html
- **Microsoft:** events 4768, 4769 and 4771
  - https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4768
  - https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4769
  - https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4771
- **Microsoft:** Kerberos policy defaults
  - https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/jj852258(v=ws.11)
- **Microsoft:** PAC validation
  - https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-apds/1d1f2b0c-8e8a-4d2a-8665-508d04976f84
- **Microsoft:** RC4 changes (CVE-2026-20833)
  - https://support.microsoft.com/en-us/topic/how-to-manage-kerberos-kdc-usage-of-rc4-for-service-account-ticket-issuance-changes-related-to-cve-2026-20833-1ebcda33-720a-4da8-93c1-b0496e1910dc
- **MITRE ATT&CK:** Kerberos ticket attacks and detection
  - https://attack.mitre.org/versions/v16/techniques/T1558/001/
  - https://attack.mitre.org/detectionstrategies/DET0157/
  - https://attack.mitre.org/detectionstrategies/DET0113
