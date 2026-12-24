<div align="center">

# 🌱 PRODIGY'S GRASSY

### CYBER LAB AUTOMATION TERMINAL

**DBMS + NETWORK PROGRAMMING | One launcher. Two labs. Zero drama.**

*Grass is greener when your code actually runs.*

</div>

---

Built around the two supplied laboratory manuals. The networking programs use Python's standard library wherever practical. Oracle SQL*Plus, Wireshark and NS-2 are used only where an experiment genuinely needs them.

## Launch on Windows

1. Install Python 3 and make sure the py launcher works in Command Prompt.
2. Have Oracle Database and SQL*Plus installed/configured for DBMS experiments.
3. Clone this repo and open its folder.
4. Double-click SETUP.bat once. It asks for the Oracle username/password and saves them in ignored config/local.env.
5. Double-click RUN_LABS.bat to open the branded terminal menu.

```bat
git clone https://github.com/rdineshr176-ux/prodigys-grassy.git
cd prodigys-grassy
SETUP.bat
RUN_LABS.bat
```

The local credentials file is excluded from Git. Do not share or commit config/local.env. If your Oracle service needs a connection descriptor, SETUP lets you enter an optional suffix such as @localhost:1521/XEPDB1.

## Main menu

- DBMS: 11 SQL / PL-SQL experiments.
- Network Programming: 10 command-line experiments.
- Environment check: detects Python, SQL*Plus, Wireshark/tshark, Git and WSL.
- Logs: execution logs are saved under logs/; generated files go to outputs/.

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

## Repository layout

```text
prodigys-grassy/
├── RUN_LABS.bat
├── SETUP.bat
├── PUBLISH_TO_GITHUB.bat
├── core/                       # terminal launcher and local setup
├── config/                     # local.env is ignored by Git
├── DBMS/experiments/            # SQL*Plus scripts 01–11
└── NETWORK_PROGRAMMING/
    ├── experiments/             # Python scripts 01–10 + PCAP reader
    └── optional_ns2/             # TCL and AWK samples
```

## Chat experiment note

For a two-terminal chat test, start the menu and choose Experiment 03, then choose chat server. In a second Command Prompt opened at the repository folder, run:

```bat
py -3 NETWORK_PROGRAMMING\experiments\exp03.py --chat-client
```

## Troubleshooting

- sqlplus is not recognized: add the Oracle SQL*Plus bin directory to PATH, then reopen Command Prompt.
- Oracle login fails: check the Oracle service/listener and the connect suffix in config/local.env.
- Python launcher missing: install Python 3 and enable the Windows Python Launcher.
- PCAPNG is not supported by the built-in reader: export/convert it to classic PCAP using Wireshark.

## Disclaimer

Educational lab material. Verify outputs in your own environment. Network testing is only for systems you own or have explicit permission to test.

**Made under the Prodigy banner.**  
*Please keep your errors in the terminal, not in production.*
