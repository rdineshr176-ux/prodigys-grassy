from collections import defaultdict
from pathlib import Path
from pcap_utils import read_pcap
ROOT=Path(__file__).resolve().parents[2]
def main():
    print("EXPERIMENT 10 | MALICIOUS TRAFFIC ANALYSIS")
    print("Offline indicators only. Alerts are not proof of compromise.")
    print("Use only a PCAP you own or are authorized to inspect.")
    default=ROOT/"inputs"/"malicious.pcap"; raw=input(f"PCAP path [{default}]: ").strip()
    path=Path(raw).expanduser() if raw else default
    if not path.is_absolute(): path=(Path.cwd()/path).resolve()
    if not path.exists(): print("Not found:",path); print("Place an authorized training PCAP at inputs/malicious.pcap."); return
    try: packets=read_pcap(path)
    except Exception as e: print("PCAP error:",e); return
    synports=defaultdict(set); syncount=defaultdict(int); icmp=defaultdict(set); arp=defaultdict(set); dns=[]; clear=[]
    for p in packets:
        if "TCP" in p["protocols"]:
            flags=p.get("tcp_flags",0)
            if flags&2 and not flags&16:
                synports[p["src"]].add(p.get("dport")); syncount[p["dst"]]+=1
        if "ICMP" in p["protocols"] and p.get("icmp_type")==8: icmp[p["src"]].add(p["dst"])
        if "ARP" in p["protocols"]: arp[p.get("arp_ip")].add(p.get("arp_mac"))
        q=p.get("dns_name","")
        if q and len(q)>50: dns.append((p["number"],q))
        payload=p.get("payload",b"")
        if payload:
            rawtext=payload.decode("latin-1",errors="ignore"); low=rawtext.lower()
            if "pass " in low or "password=" in low or "passwd=" in low:
                clear.append((p["number"],p.get("src"),p.get("dst"),rawtext.strip()[:80]))
    print("\n=== MALICIOUS TRAFFIC ANALYSIS REPORT ===\nPackets analysed:",len(packets))
    print("\n[1] PORT SCAN INDICATORS")
    found=False
    for src,ports in synports.items():
        ports.discard(None)
        if len(ports)>=15: print(f"ALERT: {src} sent SYN packets to {len(ports)} distinct ports."); found=True
    if not found: print("No threshold exceeded.")
    print("\n[2] SYN FLOOD INDICATORS"); found=False
    for dst,n in syncount.items():
        if n>=100: print(f"ALERT: {dst} received {n} SYN packets."); found=True
    if not found: print("No threshold exceeded.")
    print("\n[3] ICMP SWEEP INDICATORS"); found=False
    for src,hosts in icmp.items():
        if len(hosts)>=10: print(f"ALERT: {src} sent echo requests to {len(hosts)} destinations."); found=True
    if not found: print("No threshold exceeded.")
    print("\n[4] ARP SPOOFING INDICATORS"); found=False
    for ip,macs in arp.items():
        if ip and len(macs)>1: print(f"ALERT: {ip} claimed by multiple MACs: {', '.join(sorted(macs))}"); found=True
    if not found: print("No duplicate IP-to-MAC claims found.")
    print("\n[5] LONG DNS NAMES")
    for no,q in dns[:10]: print(f"Packet {no}: {q[:80]} (length {len(q)})")
    if not dns: print("No DNS name exceeded 50 characters.")
    print("\n[6] CLEAR-TEXT CREDENTIAL KEYWORDS")
    for no,s,d,t in clear[:10]: print(f"Packet {no}: {s} -> {d}: {t}")
    if not clear: print("No matching clear-text keyword found.")
    print("\nTLS encrypted payloads cannot be inspected as plaintext by this script.")
if __name__=="__main__": main()
