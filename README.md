# Internship Portfolio

**Author:** Mohammed Shaad

## Contents

- [Onboarding week](#onboarding-week-before-phase-1)
- [Week 1: OS & Hardware](#week-1-os--hardware)
- [Week 2: Networking](#week-2-networking)
- [Week 3: Scripting, Automation & Version Control](#week-3-scripting-automation--version-control)
- [Week 4: Security Fundamentals, Cryptography & Cloud](#week-4-security-fundamentals-cryptography--cloud)


## Quick Finder


| Boot process write-up | [week-01/DAY-01.pdf](week-01/DAY-01.pdf) |
| Permissions, SUID/SGID/sticky bit, ACLs | [week-01/DAY-02.pdf](week-01/DAY-02.pdf) |
| Custom systemd service and cron job | [week-01/DAY-03.pdf](week-01/DAY-03.pdf) |
| Windows registry, NTFS vs ext4 | [week-01/DAY-04.pdf](week-01/DAY-04.pdf) |
| PowerShell, Event ID 4624/4625 | [week-01/DAY-05.pdf](week-01/DAY-05.pdf) |
| VirtualBox networking, snapshots, Docker | [week-01/DAY-06.pdf](week-01/DAY-06.pdf) |
| Week 1 graded test | [week-01/DAY-07.pdf](week-01/DAY-07.pdf) |
| OSI / TCP-IP layer map and encapsulation trace | [week-02/DAY-08.pdf](week-02/DAY-08.pdf) |
| Subnetting | [week-02/DAY-09.pdf](week-02/DAY-09.pdf) |
| ARP, switch vs router | [week-02/DAY-10.pdf](week-02/DAY-10.pdf) |
| DNS and DHCP (`dig +trace`) | [week-02/DAY-11.pdf](week-02/DAY-11.pdf) |
| Wireshark analysis | [week-02/DAY-12.pdf](week-02/DAY-12.pdf) |
| Port table and Nmap scan comparison | [week-02/DAY-13.pdf](week-02/DAY-13.pdf) |
| Week 2 graded test | [week-02/DAY-14.pdf](week-02/DAY-14.pdf) |
| Bash scripts | [week-03/DAY-15/](week-03/DAY-15/) |
| Recon automation script, cron output, log | [week-03/DAY-16/](week-03/DAY-16/) |
| Python programs | [week-03/DAY-17/](week-03/DAY-17/) |
| Python CLI tool (`ip-validator.py`) | [week-03/DAY-18/ip-validator.py](week-03/DAY-18/ip-validator.py) |
| Git practice repository | [week-03/DAY-19/README.md](week-03/DAY-19/README.md) |
| API-calling Python script | [week-03/DAY-20/github-api.py](week-03/DAY-20/github-api.py) |
| Week 3 graded test | [week-03/DAY-21/](week-03/DAY-21/) |
| CIA / AAA principles | [week-04/DAY-22/DAY-22.pdf](week-04/DAY-22/DAY-22.pdf) |
| Hashing, self-signed certificate, TLS handshake | [week-04/DAY-23/](week-04/DAY-23/) |
| MFA and password manager, Kerberos vs OAuth | [week-04/DAY-24/DAY-24.pdf](week-04/DAY-24/DAY-24.pdf) |
| Malware and MITRE ATT&CK | [week-04/DAY-25/DAY-25.pdf](week-04/DAY-25/DAY-25.pdf) |
| Four career tracks research | [week-04/DAY-26/DAY-26.pdf](week-04/DAY-26/DAY-26.pdf) |
| Cloud and Shared Responsibility Model | [week-04/DAY-27/DAY-27.pdf](week-04/DAY-27/DAY-27.pdf) |
| Week 4 graded test and capstone | [week-04/DAY-28/](week-04/DAY-28/) |

---

## Repository structure

```
cs-internship/
├── README.md                  <- you are here
├── onboarding-week-1/         7 daily PDFs + final report
├── week-01/                   OS & Hardware           (DAY-01 .. DAY-07)
├── week-02/                   Networking              (DAY-08 .. DAY-14)
├── week-03/                   Scripting & Git         (DAY-15 .. DAY-21)
│   ├── DAY-15/                Bash scripts
│   ├── DAY-16/                Recon script + cron output
│   ├── DAY-17/                Python programs
│   ├── DAY-18/                Python CLI tool
│   ├── DAY-19/                Git notes
│   ├── DAY-20/                REST API script
│   └── DAY-21/                Week 3 test
└── week-04/                   Security Fundamentals   (DAY-22 .. DAY-28)
    ├── DAY-22/ .. DAY-27/     Daily write-ups + evidence
    └── DAY-28/                Week 4 test + capstone
```

**Numbering:** days are numbered continuously across the programme. The last day of each week (Days 7, 14, 21 and 28) is that week's graded practical delivery test.

---

## Onboarding week (before Phase 1)

The one-week onboarding covered the basics (system info, Linux navigation, networking, packet capture, hashing, recon). Phase 1 goes deeper into each of these areas.

| Day | Topic | File |
|---|---|---|
| 1 | Understanding my system (`lscpu`, `free`, `lsblk`, `df`) | [DAY-01.pdf](onboarding-week-1/DAY-01.pdf) |
| 2 | Linux fundamentals | [DAY-02.pdf](onboarding-week-1/DAY-02.pdf) |
| 3 | Linux admin and networking basics | [DAY-03.pdf](onboarding-week-1/DAY-03.pdf) |
| 4 | Windows and networking, packet capture | [DAY-04.pdf](onboarding-week-1/DAY-04.pdf) |
| 5 | Cybersecurity basics (hashing, firewalls) | [DAY-05.pdf](onboarding-week-1/DAY-05.pdf) |
| 6 | Kali tools and attack fundamentals | [DAY-06.pdf](onboarding-week-1/DAY-06.pdf) |
| 7 | Mini project and review | [DAY-07.pdf](onboarding-week-1/DAY-07.pdf) |
| - | Combined final report (all 7 days) | [week-01-final-report.pdf](onboarding-week-1/week-01-final-report.pdf) |

---

## Week 1: OS & Hardware

**Focus:** boot process, Linux filesystem and permissions, package/process management and systemd, Windows fundamentals, virtualization and Docker.
**Environment:** Kali Linux VM and Windows VM in VirtualBox.

| Day | Topic | What the write-up shows | File |
|---|---|---|---|
| 1 | Boot process | Boot stages from BIOS/UEFI to login, with `dmesg` and `systemd-analyze` evidence | [DAY-01.pdf](week-01/DAY-01.pdf) |
| 2 | Filesystem, permissions, ACLs | FHS directory map, SUID/SGID/sticky bit, hard vs symbolic links, ACLs with `setfacl`/`getfacl` | [DAY-02.pdf](week-01/DAY-02.pdf) |
| 3 | Packages, systemd, cron | `apt`/`dpkg` package queries, hold and purge, custom systemd service (checked after reboot), cron job, cron vs systemd timer | [DAY-03.pdf](week-01/DAY-03.pdf) |
| 4 | Windows Fundamentals I | Windows directory structure, Task Manager, registry hives and persistence keys, NTFS vs ext4 comparison including Alternate Data Streams | [DAY-04.pdf](week-01/DAY-04.pdf) |
| 5 | Windows Fundamentals II | PowerShell basics, local user creation, networking commands, Event Viewer logon events (Event ID 4624 and 4625) | [DAY-05.pdf](week-01/DAY-05.pdf) |
| 6 | Virtualization and Docker | VirtualBox networking modes, Kali and Windows on a Host-only network with ping, VM snapshots, Docker (nginx, Dockerfile, docker-compose) | [DAY-06.pdf](week-01/DAY-06.pdf) |
| 7 | **Week 1 graded test** | Boot-time analysis and slowest services, permissions with an ACL entry, systemd service, Event Viewer entries via PowerShell, two-container Docker Compose stack | [DAY-07.pdf](week-01/DAY-07.pdf) |

---

## Week 2: Networking

**Focus:** OSI and TCP/IP, IP addressing and subnetting, ARP and switching, DNS and DHCP, Wireshark, ports and Nmap.

| Day | Topic | What the write-up shows | File |
|---|---|---|---|
| 8 | OSI and TCP/IP models | Layer map (layer, PDU, protocol, device) and an encapsulation trace for an HTTP GET request | [DAY-08.pdf](week-02/DAY-08.pdf) |
| 9 | IP addressing and subnetting | IPv4 classes, private ranges, CIDR, worked subnetting problems, IPv6 basics | [DAY-09.pdf](week-02/DAY-09.pdf) |
| 10 | Switching, routing, ARP | Switch vs router explained using my own Kali VM network, ARP cache practical | [DAY-10.pdf](week-02/DAY-10.pdf) |
| 11 | DNS and DHCP | DNS resolution chain, record types, `dig` examples, DHCP (DORA) | [DAY-11.pdf](week-02/DAY-11.pdf) |
| 12 | Wireshark | Live capture of HTTP and HTTPS traffic, TCP three-way handshake with packet numbers, TLS handshake, display filters, Follow TCP Stream | [DAY-12.pdf](week-02/DAY-12.pdf) |
| 13 | Ports and Nmap | 20 memorised ports, Nmap scan types (`-sT`, `-sS`, `-sU`, `-sV`, `-O`, `-p-`), why UDP scans are slower | [DAY-13.pdf](week-02/DAY-13.pdf) |
| 14 | **Week 2 graded test** | 10 unseen subnetting problems, PCAPNG traffic analysis, addressing calculation with VM verification, port/service identification, `dig +trace` explained hop by hop | [DAY-14.pdf](week-02/DAY-14.pdf) |

---

## Week 3: Scripting, Automation & Version Control

**Focus:** Bash, Python, Git/GitHub, REST APIs and JSON. Unlike Weeks 1-2, this week's work is mostly runnable code, committed in this repository.

### Day 15: Bash fundamentals
Write-up: [DAY-15.pdf](week-03/DAY-15/DAY-15.pdf)

| Script | Purpose |
|---|---|
| [variables.sh](week-03/DAY-15/variables.sh) | Variables |
| [command.sh](week-03/DAY-15/command.sh) | Command substitution |
| [conditional.sh](week-03/DAY-15/conditional.sh) | `if` / `elif` / `else` |
| [forloop.sh](week-03/DAY-15/forloop.sh) | `for` loop |
| [whileloop.sh](week-03/DAY-15/whileloop.sh) | `while` loop |
| [function.sh](week-03/DAY-15/function.sh) | Functions |
| [task1.sh](week-03/DAY-15/task1.sh) | Task 1: greet the user by username |
| [task2.sh](week-03/DAY-15/task2.sh) | Task 2: check a file exists and report its size |
| [task3.sh](week-03/DAY-15/task3.sh) | Task 3: loop through a list of IPs |
| [task4.sh](week-03/DAY-15/task4.sh) | Task 4: validate a command-line argument |
| [task5.sh](week-03/DAY-15/task5.sh) | Task 5: function that reverses a string |

### Day 16: Bash for security (recon automation)
Write-up: [DAY-16.pdf](week-03/DAY-16/DAY-16.pdf)

| File | Purpose |
|---|---|
| [recon.sh](week-03/DAY-16/recon.sh) | Interactive recon script. Takes a target, runs `whois`, `nmap` and `dig` through one function each, and saves output to a timestamped directory |
| [recon-cron.sh](week-03/DAY-16/recon-cron.sh) | Non-interactive version for cron. Scans three fixed targets and logs each run |
| [recon.log](week-03/DAY-16/recon.log) | Run log: start time, target, SUCCESS/FAILURE, and exit code of each tool |
| [recon-output/](week-03/DAY-16/recon-output/) | Timestamped output directories produced automatically by the cron job (targets: `scanme.nmap.org`, `example.com`, `8.8.8.8`) |

### Day 17: Python fundamentals I
Write-up: [DAY-17.pdf](week-03/DAY-17/DAY-17.pdf)

| Program | Topic |
|---|---|
| [datatypes.py](week-03/DAY-17/datatypes.py) | Data types |
| [conditional.py](week-03/DAY-17/conditional.py) | Conditionals |
| [forloop.py](week-03/DAY-17/forloop.py), [whileloop.py](week-03/DAY-17/whileloop.py) | Loops |
| [function.py](week-03/DAY-17/function.py) | Functions |
| [primechecker.py](week-03/DAY-17/primechecker.py) | Prime number checker |
| [reverselist.py](week-03/DAY-17/reverselist.py) | List reverser |
| [wordcounter.py](week-03/DAY-17/wordcounter.py) | Word frequency counter |
| [list_comprehension.py](week-03/DAY-17/list_comprehension.py) | List comprehension |
| [exception_handling.py](week-03/DAY-17/exception_handling.py) | Exception handling |

### Day 18: Python fundamentals II and the IP validator tool
Write-up: [DAY-18.pdf](week-03/DAY-18/DAY-18.pdf)

| File | Purpose |
|---|---|
| [ip-validator.py](week-03/DAY-18/ip-validator.py) | **Main deliverable.** CLI tool using `argparse` and the `ipaddress` module. Run with `python3 ip-validator.py --file ips.txt`. Reports valid and invalid IPs, handles missing files and permission errors |
| [ips.txt](week-03/DAY-18/ips.txt) | Sample input file |
| [fundamentals-programs/](week-03/DAY-18/fundamentals-programs/) | Practice programs for file I/O (read, write, append), CSV, `sys.argv`, `os` and `argparse` |

### Day 19: Git and GitHub
Write-up: [DAY-19.pdf](week-03/DAY-19/DAY-19.pdf)
Git practical work (commits, branching, merging) was done in a separate practice repository: [github-fundamentals](https://github.com/shaadsajith-byte/github-fundamentals). See also [DAY-19/README.md](week-03/DAY-19/README.md).

### Day 20: REST APIs and JSON
Write-up: [DAY-20.pdf](week-03/DAY-20/DAY-20.pdf)

| File | Purpose |
|---|---|
| [github-api.py](week-03/DAY-20/github-api.py) | Calls the GitHub users API with `requests`, parses the JSON, prints 5 fields, handles non-200 responses, timeouts and connection errors |

### Day 21: Week 3 graded test
Write-up: [DAY-21.pdf](week-03/DAY-21/DAY-21.pdf)

| File | Purpose |
|---|---|
| [admin-routine.sh](week-03/DAY-21/admin-routine.sh) | Bash script for routine health checks: hostname, date, disk space, SSH status, saved to a report file |
| [api-report.py](week-03/DAY-21/api-report.py) | Python CLI tool with `argparse` (`--user-id`), input validation, a REST API call and a formatted report, with error handling for timeouts, connection errors and HTTP errors |
| [json-extractor.py](week-03/DAY-21/json-extractor.py) | Extracts nested JSON fields using dotted paths (for example `address.city`), so it works for any response with the same structure |

---

## Week 4: Security Fundamentals, Cryptography & Cloud

**Focus:** security principles, cryptography and PKI, authentication, malware and MITRE ATT&CK, career tracks, cloud basics, and the foundations capstone.

| Day | Topic | What the write-up shows | Files |
|---|---|---|---|
| 22 | CIA triad, AAA, core principles | CIA, AAA, defence-in-depth and least privilege explained, with incident classification | [DAY-22.pdf](week-04/DAY-22/DAY-22.pdf) |
| 23 | Cryptography and PKI | Hashing vs encryption, symmetric vs asymmetric, avalanche effect demo, OpenSSL self-signed certificate, TLS handshake walkthrough using my own Wireshark capture | [DAY-23.pdf](week-04/DAY-23/DAY-23.pdf) |
| 24 | Authentication and access control | Password security, Bitwarden, SMS vs app-based TOTP MFA, Kerberos vs OAuth | [DAY-24.pdf](week-04/DAY-24/DAY-24.pdf) |
| 25 | Malware and MITRE ATT&CK | Malware categories, social engineering vectors, ATT&CK technique write-ups | [DAY-25.pdf](week-04/DAY-25/DAY-25.pdf) |
| 26 | The four career tracks | Comparison table (daily tasks, key skill, who thrives) and personal track ranking | [DAY-26.pdf](week-04/DAY-26/DAY-26.pdf) |
| 27 | Cloud fundamentals | Shared Responsibility Model, common cloud misconfigurations, real breach example | [DAY-27.pdf](week-04/DAY-27/DAY-27.pdf) |
| 28 | **Week 4 graded test and capstone** | See below | [DAY-28.pdf](week-04/DAY-28/DAY-28.pdf) |

### Day 23 evidence files

| File | What it is |
|---|---|
| [hashing-task/testfile.txt](week-04/DAY-23/hashing-task/testfile.txt) | Test file used for the avalanche-effect demo |
| [hashing-task/sha256-before-changing.txt](week-04/DAY-23/hashing-task/sha256-before-changing.txt) | SHA-256 hash of the original file |
| [hashing-task/sha256.txt](week-04/DAY-23/hashing-task/sha256.txt) | SHA-256 hash after a one-character change |
| [pki-task/certificate.crt](week-04/DAY-23/pki-task/certificate.crt) | Self-signed certificate generated with OpenSSL |
| [pki-task/private.key](week-04/DAY-23/pki-task/private.key) | Matching private key (lab use only) |
| [wireshark-capture/wireshark-capture.pcapng](week-04/DAY-23/wireshark-capture/wireshark-capture.pcapng) | Packet capture used for the TLS handshake walkthrough |

### Day 28: Week 4 graded test and foundations capstone

| Test task | Where to find it |
|---|---|
| 1. Incident scenario: CIA impact, AAA failure, defence-in-depth recommendation | [DAY-28.pdf](week-04/DAY-28/DAY-28.pdf) (Incident analysis section) |
| 2. Self-signed TLS certificate and the four stages of a TLS handshake | [DAY-28.pdf](week-04/DAY-28/DAY-28.pdf), plus [server.crt](week-04/DAY-28/server.crt) and [server.key](week-04/DAY-28/server.key) |
| 3. Wireshark capture analysis | [DAY-28.pdf](week-04/DAY-28/DAY-28.pdf), capture file [http.cap](week-04/DAY-28/http.cap) |
| 4. Scripting task: IP validation with error handling | [ip_checker.py](week-04/DAY-28/ip_checker.py), input [ips.txt](week-04/DAY-28/ips.txt) |
| 5. MITRE ATT&CK technique identification (T1566.001, T1059.001, T1041) | [DAY-28.pdf](week-04/DAY-28/DAY-28.pdf) |
| 6. Final capstone README | This file |
