import platform, shutil, subprocess

def run(label, cmd):
    print("\n"+"="*65+"\n"+label+"\n$ "+" ".join(cmd))
    if not shutil.which(cmd[0]):
        print("[SKIP] Command not found."); return
    try: subprocess.run(cmd,check=False,timeout=25)
    except subprocess.TimeoutExpired: print("[TIMEOUT] Command took too long.")

def main():
    print("EXPERIMENT 01 | BASIC NETWORK COMMANDS")
    print("Read-only diagnostics. We inspect the network; we do not redecorate it.")
    if platform.system().lower()=="windows":
        cmds=[
        ("Full IP configuration",["ipconfig","/all"]),
        ("Loopback connectivity",["ping","-n","4","127.0.0.1"]),
        ("DNS lookup",["nslookup","example.com"]),
        ("Route path",["tracert","-d","-h","8","8.8.8.8"]),
        ("Connections and listening ports",["netstat","-an"]),
        ("ARP cache",["arp","-a"]),("Routing table",["route","print"]),
        ("Hostname",["hostname"]),("MAC addresses",["getmac","/v"])]
    else:
        cmds=[
        ("Interfaces",["ip","addr"]),("Loopback",["ping","-c","4","127.0.0.1"]),
        ("DNS lookup",["nslookup","example.com"]),("Route path",["traceroute","-m","8","8.8.8.8"]),
        ("Connections",["ss","-tulpen"]),("ARP neighbours",["ip","neigh"]),
        ("Routing table",["ip","route"]),("Hostname",["hostname"]),("MAC addresses",["ip","link"])]
    for label,cmd in cmds: run(label,cmd)
    print("\nDone. DHCP release/renew, route edits and interface shutdown are deliberately not automatic.")
if __name__=="__main__": main()
