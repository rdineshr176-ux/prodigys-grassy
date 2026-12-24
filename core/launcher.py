from __future__ import annotations
import os, shutil, subprocess, sys
from pathlib import Path
from datetime import datetime
from getpass import getpass
from animation import animations_enabled, play_startup, set_animations

ROOT=Path(__file__).resolve().parents[1]
DB=ROOT/"DBMS"/"experiments"
NET=ROOT/"NETWORK_PROGRAMMING"/"experiments"
LOG=ROOT/"logs"
CFG=ROOT/"config"/"local.env"
G="\033[92m"; C="\033[96m"; Y="\033[93m"; R="\033[91m"; Z="\033[0m"
DBMS=[
"Create database objects and DDL","Insert / Delete / Update / Alter / Views",
"Complex queries and nested queries","Integrity constraints","SQL joins",
"ER model and normalization","Procedures and cursors","PL/SQL conditions and loops",
"PL/SQL exception handling","Functions and triggers","Payroll schema and database connectivity"]
NETWORK=[
"Basic network commands","HTTP web client using TCP","TCP echo client/server and chat",
"UDP date-time server/client","ARP / RARP","TCP Reno congestion control",
"TCP / UDP performance","Distance Vector and Link State routing",
"Wireshark protocol headers (PCAP)","Malicious traffic analysis (offline PCAP)"]

def say(s,color=G): print(color+s+Z)
def config():
    CFG.parent.mkdir(exist_ok=True)
    if not CFG.exists():
        CFG.write_text("ORACLE_USER=SYSTEM\nORACLE_PASSWORD=\nORACLE_CONNECT_SUFFIX=\n",encoding="utf-8")
        say("[PRIVATE] Created blank config/local.env. Run SETUP.bat to save Oracle credentials.",Y)
    d={}
    for line in CFG.read_text(encoding="utf-8").splitlines():
        line=line.strip()
        if line and not line.startswith("#") and "=" in line:
            k,v=line.split("=",1); d[k.strip()]=v.strip()
    return d

def banner():
    os.system("title PRODIGY'S GRASSY - CYBER LAB TERMINAL")
    print(G+r"""
  ____  ____   ___  ____ ___ ____ __   __
 |  _ \|  _ \ / _ \|  _ \_ _/ ___|\ \ / /
 | |_) | |_) | | | | | | | | |  _  \ V /
 |  __/|  _ <| |_| | |_| | | | |_| |  | |
 |_|   |_| \_\\___/|____/___\____|  |_|
           P R O D I G Y ' S   G R A S S Y
"""+Z)
    say(" CYBER LAB AUTOMATION // DBMS + NETWORK PROGRAMMING",C)
    say(" Grass is greener when your code actually runs.",Y)
    print()

def menu(title,items):
    say("\n  "+title,C)
    for i,item in enumerate(items,1): print(f"  [{i:02}] {item}")
    print("  [00] Back")
    while True:
        v=input("  Select: ").strip()
        if v.isdigit() and 0<=int(v)<=len(items): return int(v)
        say("  Invalid selection. The keyboard is not a suggestion box.",R)

def run(command,logname):
    LOG.mkdir(exist_ok=True)
    print("\n[RUN] "+" ".join(map(str,command)))
    code=0
    with (LOG/logname).open("a",encoding="utf-8",errors="replace") as f:
        f.write("\n===== "+datetime.now().isoformat()+" =====\n")
        try:
            p=subprocess.Popen(command,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors="replace")
            for line in p.stdout:
                print(line,end=""); f.write(line)
            code=p.wait()
        except FileNotFoundError:
            say("[MISSING] Executable not found: "+str(command[0]),R); code=127
        f.write(f"\n[exit code {code}]\n")
    say(f"\n[DONE] Exit code {code}. Log saved in logs/{logname}",G if code==0 else Y)

def choose_db(n):
    exe=shutil.which("sqlplus")
    if not exe:
        say("[MISSING] SQL*Plus is not in PATH. Oracle experiments need SQL*Plus.",R)
        input("Press Enter..."); return
    d=config(); user=d.get("ORACLE_USER","SYSTEM")
    password=d.get("ORACLE_PASSWORD","")
    if not password:
        password=getpass(f"Oracle password for {user}: ")
        if password:
            lines=CFG.read_text(encoding="utf-8").splitlines()
            lines=[line for line in lines if not line.startswith("ORACLE_PASSWORD=")]
            lines.append("ORACLE_PASSWORD="+password)
            CFG.write_text("\n".join(lines)+"\n",encoding="utf-8")
    if not password:
        say("[CANCELLED] No Oracle password provided.",Y); input("Press Enter..."); return
    connect=user+"/"+password+d.get("ORACLE_CONNECT_SUFFIX","")
    path=DB/f"exp{n:02}.sql"
    run([exe,"-L",connect,"@"+str(path)],f"dbms_exp{n:02}.log")
    input("\nPress Enter...")

def choose_net(n):
    path=NET/f"exp{n:02}.py"
    run([sys.executable,str(path)],f"network_exp{n:02}.log")
    input("\nPress Enter...")

def envcheck():
    print("\nENVIRONMENT CHECK")
    for name,exe in [("Python",sys.executable),("SQL*Plus",shutil.which("sqlplus")),("Wireshark",shutil.which("wireshark")),("TShark",shutil.which("tshark")),("Git",shutil.which("git")),("WSL",shutil.which("wsl"))]:
        say("[FOUND] "+name+": "+str(exe)) if exe else say("[OPTIONAL / MISSING] "+name,Y)
    say("No pip dependencies required for normal Python experiments.")
    input("\nPress Enter...")

def logs():
    LOG.mkdir(exist_ok=True)
    items=sorted(LOG.glob("*.log"),key=lambda p:p.stat().st_mtime,reverse=True)
    for p in items[:20]: print(p.name,datetime.fromtimestamp(p.stat().st_mtime))
    name=input("Filename to open (Enter to return): ").strip(); p=LOG/name
    if name and p.is_file() and p.parent==LOG:
        os.startfile(p) if os.name=="nt" else subprocess.run(["less",str(p)])

def animation_settings():
    while True:
        state="ON" if animations_enabled() else "OFF"
        say("\n  ANIMATION SETTINGS",C)
        print(f"  Current startup animation: {state}")
        print("  [1] Turn animations ON")
        print("  [2] Turn animations OFF")
        print("  [3] Preview animation")
        print("  [0] Back")
        choice=input("  Choose: ").strip()
        if choice=="1":
            set_animations(True); say("[SAVED] Animations enabled for future launches.")
            play_startup()
        elif choice=="2":
            set_animations(False); say("[SAVED] Animations disabled. Straight to business.",Y)
        elif choice=="3":
            say("[PREVIEW] Press S during the intro to skip.")
            play_startup()
        elif choice=="0":
            return
        else:
            say("Invalid choice. Even the animation menu has standards.",R)

def main():
    for p in [LOG,ROOT/"outputs",ROOT/"inputs"]: p.mkdir(exist_ok=True)
    config()
    skip_requested="--skip-animation" in sys.argv[1:] or os.environ.get("GRASSY_SKIP_ANIMATION")=="1"
    if not skip_requested and animations_enabled():
        play_startup()
    while True:
        banner()
        state="ON" if animations_enabled() else "OFF"
        print("  [1] DBMS LAB\n  [2] NETWORK PROGRAMMING LAB\n  [3] ENVIRONMENT CHECK\n  [4] EXECUTION LOGS")
        print(f"  [5] ANIMATION SETTINGS [{state}]\n  [0] EXIT")
        v=input("\n  Prodigy, choose your weapon: ").strip()
        if v=="1":
            n=menu("DATABASE MANAGEMENT SYSTEM",DBMS)
            if n: choose_db(n)
        elif v=="2":
            n=menu("NETWORK PROGRAMMING",NETWORK)
            if n: choose_net(n)
        elif v=="3": envcheck()
        elif v=="4": logs()
        elif v=="5": animation_settings()
        elif v=="0": say("\n[GRASSY] Session closed. Touch grass, then commit code.",Y); return
        else: say("Enter 0-5. This is not an OSINT guessing challenge.",R)

if __name__=="__main__":
    try: main()
    except KeyboardInterrupt: say("\n[GRASSY] Ctrl+C. Even the terminal needs boundaries.",Y)
