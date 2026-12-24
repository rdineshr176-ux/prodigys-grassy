<div align="center">

# 🌱 PRODIGY'S GRASSY

### CYBER LAB AUTOMATION TERMINAL

**DBMS + NETWORK PROGRAMMING | One launcher. Two labs. Zero drama.**

*Grass is greener when the script actually runs.*

</div>

---

> [!NOTE]
> Built around the two supplied laboratory manuals. The Python networking exercises use the Python standard library wherever practical. Oracle SQL*Plus, Wireshark and NS-2 remain external lab tools when an experiment genuinely needs them.

## Launch

1. Install Python 3 on Windows and make sure the py launcher works in Command Prompt.
2. Have Oracle and SQL*Plus installed/configured for the DBMS experiments.
3. Download or clone this repository.
4. Double-click SETUP.bat once, then RUN_LABS.bat whenever you need the menu.

\`\`\`bat
git clone https://github.com/rdineshr176-ux/prodigys-grassy.git
cd prodigys-grassy
SETUP.bat
RUN_LABS.bat
\`\`\`

The launcher creates config/local.env on first run. It is ignored by Git and stores local Oracle connection settings. The lab defaults are username SYSTEM and password oracle. Edit the file if your local Oracle service needs a connect suffix such as @localhost:1521/XEPDB1.

**Never commit config/local.env.** It contains a local password in plain text so the SQL*Plus launcher can run without asking every time. Keep this folder private on your PC.

## Main menu

- **DBMS**: 11 experiment scripts for SQL and PL/SQL.
- **Network Programming**: 10 experiments, with command-line Python implementations.
- **Environment check**: checks Python, SQL*Plus, Wireshark/tshark, WSL and NS-2 availability.
- **Logs**: execution logs are saved under logs/; generated files go to outputs/.

## DBMS experiments

1. Database and table creation, DDL.
2. Insert, delete, update, alter, view.
3. Complex queries, nested queries, functions and set operators.
4. Integrity constraints.
5. SQL joins.
6. ER-model mapping and normalization examples.
7. Procedures and cursors.
8. PL/SQL conditions and loops.
9. Exception handling.
10. Functions and triggers.
11. Payroll schema and database-side connectivity preparation.

The manual's final experiment describes a Visual Basic / ODBC front end. The SQL schema and trigger are included; building or running the old VB desktop forms is not a Command Prompt-only task and requires the corresponding legacy Visual Basic/ODBC environment.

## Network Programming experiments

1. Basic network and configuration commands (read-only inspection by default).
2. HTTP client using TCP sockets.
3. TCP echo client/server and chat.
4. UDP date-time server/client.
5. ARP/RARP simulation; optional real ARP discovery with Scapy.
6. TCP Reno congestion-window learning simulation; NS-2 TCL sample included.
7. TCP/UDP loopback performance comparison; NS-2 TCL/AWK sample included.
8. Distance Vector (Bellman-Ford) and Link State (Dijkstra).
9. PCAP protocol-header exploration.
10. Offline malicious-traffic pattern analysis.

## Dependency philosophy

The networking scripts are intentionally standard-library-first. No pip packages are required for the normal menu path.

- **Required for DBMS**: Oracle Database reachable from the PC and Oracle SQL*Plus in PATH.
- **Optional for experiment 5**: Scapy and administrator privileges for a real ARP broadcast. The simulator works without them.
- **Optional for experiments 6–7**: NS-2, NAM and xgraph (usually through a Linux/WSL setup). Native Python learning simulations work without them.
- **Optional for experiments 9–10**: Wireshark/tshark for GUI/CLI inspection. The included offline PCAP reader uses Python's standard library.

No script performs a scan against an arbitrary network automatically. Real ARP discovery and packet analysis are restricted to networks and PCAPs you own or are authorized to inspect. Experiment 1 avoids disruptive network changes such as DHCP release/renew, route edits and interface shutdown.

## Repository map

\`\`\`text
prodigys-grassy/
├── RUN_LABS.bat
├── SETUP.bat
├── PUBLISH_TO_GITHUB.bat
├── core/
│   └── launcher.py
├── config/
│   └── local.env.example
├── DBMS/
│   └── experiments/             # 01–11 Oracle SQL / PL-SQL scripts
├── NETWORK_PROGRAMMING/
│   ├── experiments/             # 01–10 Python programs
│   └── optional_ns2/            # TCL and AWK samples
├── logs/
└── outputs/
\`\`\`

## Troubleshooting

- sqlplus is not recognized: install Oracle SQL*Plus or add its bin directory to PATH, then open a new Command Prompt.
- Oracle login fails: verify the Oracle service/listener and edit config/local.env with the correct connect suffix.
- Python launcher fails: install Python 3 and enable the Windows Python launcher.
- Wireshark/NS-2 unavailable: use the built-in Python versions for the experiment's core concept; install the optional tool only when the lab specifically requires its GUI/simulator output.

## Disclaimer

Educational lab material. Verify outputs in your own environment. Network testing is only for systems you own or have explicit permission to test.

---

**Made under the Prodigy banner.**  
*Please keep your errors in the terminal, not in production.*
