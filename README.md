# LithOsLibary

A small Python multi-tool library for LTHos. Each script is one file with a text menu:

- `SysTool.py` — system summary, disk use, memory use.
- `NetTool.py` — ping, DNS lookup, port check, local IP.
- `FileTool.py` — SHA-256 hash, largest files, text search, line and word count.
- `SecTool.py` — password generator, strength check, MD5/SHA1/SHA256.
- `TextTool.py` — Base64 encode and decode, count, change case, ROT13.

## Checked GitHub multi-tools

On 2026-12-14 I checked the 20 repositories on the GitHub `multi-tool` topic. I read the code and the README of each one, and I searched for common malware signs: token theft, account nukers, spam and raid code, password or cookie stealers, hidden Base64 code, persistence, miners, and downloaded payloads. A static check cannot prove that a program is safe.

I did not copy code from these repositories. Most are abuse or malware tools. The clean ones are not single-file Python scripts, and code without a license cannot be reused here.

| Repository | What it is | Result |
| --- | --- | --- |
| rmusser01/tldw_server | Research notebook server in Python | No malware found. A full server app, not a single script. |
| VatosV2/Nexus-MultiTool | Discord token tool | Malware signs: token use, nuker, spam, captcha farm. Skipped. |
| Yozoxir/TraceEye | Discord multi-tool | Malware signs: token raid, mass DM, webhook abuse. Skipped. |
| grdashark/BLEShark | ESP-32 pentest device | No malware found. Hardware firmware, not Python. |
| SirDank/dank.tool | Windows all-in-one tool | Unclear: ships binaries and key-listener code. Windows only. Skipped. |
| VatosV2/Discord-Gen-Bot | Discord account generator | Abuse: account and captcha farming. Skipped. |
| maxi-schaefer/Chronos-Nuker | Discord account nuker | Malware: nukes accounts. Skipped. |
| Cyb3rtch/Cyb3rtech-Tool | French general multi-tool | Malware signs: nuker, token tools, webhook spam. Skipped. |
| RPxGoon/3TH1C4L-MultiTool | OSINT and Discord tool | Abuse: token scripts, raid and mass DM. Skipped. |
| AtomTools/Multi-tools | "Development" toolkit | Malware signs: nuker, phishing pages, DDOS, obfuscator. Skipped. |
| Hackerd-825/RedTiger-Tools | Pentest and OSINT tool | Malware signs: phishing, AV bypass, token tools. Skipped. |
| DAWA0/Dawa-Multitools | Stub that opens a Discord invite | Unverified and abusive feature list (token, site clone). Skipped. |
| eggy22/Bottle-Multitool | Discord multi-tool | Malware signs: nuker and stealer code. Skipped. |
| pwn0sec/PwnChecker | Account checker in shell | Abuse: checks stolen accounts. Skipped. |
| Xooppp/Cypher-MINITOOL | Windows batch "hacking" tool | Unverified: content is a RAR file. Not Python. Skipped. |
| Uncover-it/webhook-multitool | Discord webhook tool | Abuse: message spam. Skipped. |
| dropalways/netcry-nuker | Discord nuker | Malware: nuke and raid code. Skipped. |
| vynazevedo/first-plan | Rust AI coding helper | No malware found. Rust, not Python. |
| wetware/ww | Decentralized OS in Rust | No malware found. Rust, not Python. |
| dynomp/venus | Paid "beamer" tool | No source in the repo. Nothing to check or use. |

Result: no repository from the topic was added. The 5 tools above stay as the library.
