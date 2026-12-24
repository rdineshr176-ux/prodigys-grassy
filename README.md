<div align="center">

# 🌱 PRODIGY'S GRASSY

### CYBER LAB AUTOMATION TERMINAL

**DBMS + NETWORK PROGRAMMING | One launcher. Two labs. Zero drama.**

*Grass is greener when your code actually runs.*

</div>

---

Built around the two supplied laboratory manuals. The networking programs use Python's standard library wherever practical. Oracle SQL*Plus, Wireshark and NS-2 are used only where an experiment genuinely needs them.

## Get it from a firewall-restricted lab PC using Command Prompt

This repository is public, so GitHub does **not** need your GitHub username/password to download it. A ZIP download through curl is a source snapshot, not a Git clone with commit history.

**Direct download (no Git required):**

```cmd
curl.exe -L --fail --retry 2 -o prodigys-grassy-main.zip https://github.com/rdineshr176-ux/prodigys-grassy/archive/refs/heads/main.zip
tar -xf prodigys-grassy-main.zip
cd prodigys-grassy-main
SETUP.bat
RUN_LABS.bat
```

Or double-click `DOWNLOAD_WITH_CURL.bat`. It can ask for your approved lab proxy URL and proxy username; curl requests the proxy password interactively. The password is not written to the batch file.

If your institution has a proxy, use only the address and credentials issued by the lab administrator. Example manual command:

```cmd
curl.exe --proxy http://proxy-host:port --proxy-user YOUR_PROXY_USERNAME -L --fail -o prodigys-grassy-main.zip https://github.com/rdineshr176-ux/prodigys-grassy/archive/refs/heads/main.zip
```

Replace the proxy host, port and username with the approved values. When the proxy challenges for a password, enter it in curl's prompt. If the network blocks GitHub, ask the lab administrator to allow the approved GitHub domains or provide an approved internal mirror. Do not disable the firewall, use credential-sharing workarounds, or add `-k/--insecure` to ignore TLS certificate errors.

If the credentials you have are for **Oracle Database**, they are not GitHub or proxy credentials. The Oracle login is entered during SETUP.bat and used only for SQL*Plus.

## Launch on Windows

1. Install Python 3 and make sure the py launcher works in Command Prompt.
2. Have Oracle Database and SQL*Plus installed/configured for DBMS experiments.
3. Download/extract this repo or clone it with Git where permitted.
4. Double-click SETUP.bat once. It asks for Oracle username/password and saves them in ignored config/local.env.
5. Double-click RUN_LABS.bat to open the branded terminal menu.

```bat
git clone https://github.com/rdineshr176-ux/prodigys-grassy.git
cd prodigys-grassy
SETUP.bat
RUN_LABS.bat
```

The local credentials file is excluded from Git. Do not share or commit config/local.env. If your Oracle service needs a connection descriptor, SETUP lets you enter an optional suffix such as @localhost:1521/XEPDB1.

## Animated terminal

The startup has a green ASCII boot sequence, growing-seed frames, spinner, progress animation, status messages and a tiny terminal-rain flourish. It uses Python and ANSI terminal rendering; no animation package is installed.

- Normal launch: `RUN_LABS.bat`
- Skip this launch's intro: `RUN_LABS.bat --skip-animation`
- Persistent animation preference: Main menu → `[5] ANIMATION SETTINGS`
- Press `S` during the intro to skip it immediately.

Animation preferences are local in config/preferences.env and are ignored by Git.

## Main menu

- DBMS: 11 SQL / PL-SQL experiments.
- Network Programming: 10 command-line experiments.
- Environment check: detects Python, SQL*Plus, Wireshark/tshark, Git and WSL.
- Logs: execution logs are saved under logs/; generated files go to outputs/.
- Animation settings: turn startup effects on/off or preview them.

## DBMS experiments

1. Database/table creation and DDL.
2. Insert, delete, update, alter and views.
3. Complex queries, nested queries, functions and set operators.
4. Integrity constraints.
5. SQL joins.
6. ER model mapping and normalization.
7. Procedures and cursors.
8. PL/SQL conditions and loops.
9. Exception handling.
10. Functions and triggers.
11. Payroll schema and database connectivity preparation.

Experiment 11 includes the SQL schema and payroll trigger. The manual's Visual Basic / ODBC desktop forms need a legacy GUI development environment and are not a Command Prompt-only task.

## Network Programming experiments

1. Basic network commands and configuration inspection.
2. HTTP client using TCP sockets.
3. TCP echo client/server and chat.
4. UDP date-time client/server.
5. ARP/RARP simulation; optional real ARP discovery using Scapy.
6. TCP Reno congestion-window simulation; optional NS-2 TCL sample.
7. TCP/UDP loopback performance benchmark; optional NS-2 TCL/AWK sample.
8. Distance Vector (Bellman-Ford) and Link State (Dijkstra).
9. Offline PCAP protocol-header analysis.
10. Offline malicious-traffic indicators from a PCAP.

## Dependency philosophy

The regular Python networking scripts use only the Python standard library. No pip installation is required for the normal menu path.

- Required for DBMS: Oracle Database reachable from the PC and Oracle SQL*Plus in PATH.
- Optional for Experiment 05: Scapy and administrator privileges for a real ARP broadcast. The simulator works without Scapy.
- Optional for Experiments 06–07: NS-2, NAM and xgraph. Built-in Python simulations work without NS-2.
- Optional for Experiments 09–10: Wireshark/tshark for GUI/CLI inspection. The included offline PCAP reader is standard-library Python and supports classic Ethernet PCAP.

No script automatically scans arbitrary hosts or changes your network configuration. Perform packet analysis only on captures you own or are authorized to inspect. Experiment 01 avoids disruptive actions such as DHCP release/renew, route edits and interface shutdown.

## Chat experiment note

For a two-terminal chat test, start the menu and choose Experiment 03, then choose chat server. In a second Command Prompt opened at the repository folder, run:

```bat
py -3 NETWORK_PROGRAMMING\experiments\exp03.py --chat-client
```

## Troubleshooting

- sqlplus is not recognized: add the Oracle SQL*Plus bin directory to PATH, then reopen Command Prompt.
- Oracle login fails: check the Oracle service/listener and the connect suffix in config/local.env.
- Python launcher missing: install Python 3 and enable the Windows Python Launcher.
- GitHub download blocked: ask the lab administrator for the approved proxy or an internal GitHub mirror.
- PCAPNG is not supported by the built-in reader: export/convert it to classic PCAP using Wireshark.

## Disclaimer

Educational lab material. Verify outputs in your own environment. Network testing is only for systems you own or have explicit permission to test.

**Made under the Prodigy banner.**  
*Please keep your errors in the terminal, not in production.*
