from pathlib import Path
from pcap_utils import read_pcap
ROOT=Path(__file__).resolve().parents[2]
def main():
    print("EXPERIMENT 09 | WIRESHARK PROTOCOL HEADERS")
    print("Offline PCAP reader. Nothing is captured automatically.")
    default=ROOT/"inputs"/"capture.pcap"; raw=input(f"PCAP path [{default}]: ").strip()
    path=Path(raw).expanduser() if raw else default
    if not path.is_absolute(): path=(Path.cwd()/path).resolve()
    if not path.exists():
        print("Not found:",path); print("Save an authorized classic Ethernet capture to inputs/capture.pcap."); return
    try: packets=read_pcap(path)
    except Exception as e:
        print("PCAP error:",e); print("PCAPNG files can be converted to classic PCAP in Wireshark."); return
    print("Packets:",len(packets)); seen=set()
    for p in packets:
        for proto in p["protocols"]:
            if proto in seen: continue
            seen.add(proto); print(f"\n[Packet {p['number']}] {proto} HEADER")
            if proto=="ETH": print("Source MAC:",p.get("src_mac"),"Destination MAC:",p.get("dst_mac"))
            elif proto=="ARP": print("Operation:",p.get("arp_op"),"Sender IP:",p.get("arp_ip"),"Sender MAC:",p.get("arp_mac"))
            elif proto=="IP": print("Source:",p.get("src"),"Destination:",p.get("dst"),"TTL:",p.get("ip_ttl"),"Header length:",p.get("ip_header_len"))
            elif proto in ("TCP","UDP"):
                print("Source port:",p.get("sport"),"Destination port:",p.get("dport"))
                if proto=="TCP": print("Flags byte:",p.get("tcp_flags"))
                else: print("UDP length:",p.get("udp_length"))
            elif proto=="ICMP": print("Type:",p.get("icmp_type"),"Code:",p.get("icmp_code"))
            elif proto=="DNS": print("Query name:",p.get("dns_name",""))
    print("\nProtocols found:",", ".join(sorted(seen)))
    print("For detailed GUI analysis, open this capture in Wireshark.")
if __name__=="__main__": main()
