from getpass import getpass
from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
CFG=ROOT/"config"/"local.env"
def main():
    for folder in ("config","logs","outputs","inputs"):
        (ROOT/folder).mkdir(exist_ok=True)
    print("\n+-------------------------------------------------------+")
    print("|              PRODIGY'S GRASSY - SETUP                |")
    print("|       No dependency parade. Just the essentials.     |")
    print("+-------------------------------------------------------+")
    if CFG.exists():
        choice=input("Local Oracle config already exists. Reconfigure it? [y/N]: ").strip().lower()
        if choice!="y":
            print("[OK] Keeping existing local config.")
            return
    print("\nOracle credentials are stored only in config/local.env.")
    print("That file is ignored by Git. Do not share it.")
    user=input("Oracle username [SYSTEM]: ").strip() or "SYSTEM"
    password=getpass("Oracle password (enter the one used in your lab): ")
    suffix=input("Optional connect suffix [blank for local default; e.g. @localhost:1521/XEPDB1]: ").strip()
    if not password:
        print("[SKIP] No password saved. The DBMS menu can ask for it later.")
    CFG.write_text(
        "# Local-only credentials. This file is ignored by Git.\n"
        f"ORACLE_USER={user}\n"
        f"ORACLE_PASSWORD={password}\n"
        f"ORACLE_CONNECT_SUFFIX={suffix}\n",
        encoding="utf-8",
    )
    print("[SAVED] Local Oracle config created.")
    print("[CHECK] SQL*Plus:", shutil.which("sqlplus") or "not found in PATH (required for DBMS)")
    print("[READY] Run RUN_LABS.bat")
if __name__=="__main__":
    main()
