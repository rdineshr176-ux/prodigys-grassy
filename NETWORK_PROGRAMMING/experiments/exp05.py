ARP_TABLE={"192.168.1.1":"AA:BB:CC:00:00:01","192.168.1.10":"AA:BB:CC:00:00:10","192.168.1.20":"AA:BB:CC:00:00:20","192.168.1.30":"AA:BB:CC:00:00:30"}
RARP_TABLE={mac:ip for ip,mac in ARP_TABLE.items()}
def arp(ip):
    print(f"ARP request: Who has {ip}? Tell the sender.")
    print("ARP reply:",f"{ip} is at {ARP_TABLE[ip]}" if ip in ARP_TABLE else f"No host found with IP {ip}")
def rarp(mac):
    mac=mac.upper(); print(f"RARP request: My MAC is {mac}. What is my IP?")
    print("RARP reply:",RARP_TABLE.get(mac,"No entry for this MAC."))
def real_scan():
    print("REAL ARP DISCOVERY - authorized LANs only.")
    if input("Type I HAVE PERMISSION to continue: ").strip()!="I HAVE PERMISSION":
        print("Cancelled. Network remains undisturbed."); return
    subnet=input("Target subnet (e.g. 192.168.1.0/24): ").strip()
    try: from scapy.all import ARP,Ether,srp
    except ImportError:
        print("Scapy missing; simulator still works. Optional: py -3 -m pip install scapy"); return
    try:
        ans,_=srp(Ether(dst="ff:ff:ff:ff:ff:ff")/ARP(pdst=subnet),timeout=2,verbose=0)
        print("IP Address        MAC Address")
        for _,reply in ans: print(f"{reply.psrc:<17} {reply.hwsrc}")
    except PermissionError: print("Run Command Prompt as Administrator.")
    except Exception as exc: print("Scan error:",exc)
def main():
    while True:
        print("\nEXPERIMENT 05 | ARP / RARP\n[1] ARP simulator\n[2] RARP simulator\n[3] Optional real ARP discovery\n[0] Back")
        v=input("Choose: ").strip()
        if v=="1": arp(input("IP address: ").strip())
        elif v=="2": rarp(input("MAC address: ").strip())
        elif v=="3": real_scan()
        elif v=="0": return
        else: print("Invalid choice.")
if __name__=="__main__": main()
