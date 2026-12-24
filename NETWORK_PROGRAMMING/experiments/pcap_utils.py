"""Minimal standard-library classic-PCAP reader for Ethernet and IPv4."""
import socket,struct
MAGIC={b"\xd4\xc3\xb2\xa1":"<",b"\xa1\xb2\xc3\xd4":">",b"\x4d\x3c\xb2\xa1":"<",b"\xa1\xb2\x3c\x4d":">"}
def mac(b): return ":".join(f"{x:02x}" for x in b)
def parse_frame(frame,no,ts):
    p={"number":no,"timestamp":ts,"src":"","dst":"","protocols":[],"raw":frame}
    if len(frame)<14: return p
    p["dst_mac"]=mac(frame[:6]); p["src_mac"]=mac(frame[6:12]); et=struct.unpack("!H",frame[12:14])[0]; off=14
    if et in (0x8100,0x88a8) and len(frame)>=18: et=struct.unpack("!H",frame[16:18])[0]; off=18
    p["protocols"].append("ETH")
    if et==0x0806 and len(frame)>=off+28:
        p["protocols"].append("ARP"); op=struct.unpack("!H",frame[off+6:off+8])[0]
        p.update(arp_op=op,arp_ip=socket.inet_ntoa(frame[off+14:off+18]),arp_mac=mac(frame[off+8:off+14]))
        p["src"]=p["arp_ip"]; return p
    if et!=0x0800 or len(frame)<off+20: return p
    p["protocols"].append("IP"); vihl=frame[off]; ihl=(vihl&15)*4
    if vihl>>4!=4 or ihl<20 or len(frame)<off+ihl: return p
    proto=frame[off+9]; src=socket.inet_ntoa(frame[off+12:off+16]); dst=socket.inet_ntoa(frame[off+16:off+20]); pos=off+ihl
    p.update(src=src,dst=dst,ip_proto=proto,ip_ttl=frame[off+8],ip_header_len=ihl)
    if proto==6 and len(frame)>=pos+20:
        p["protocols"].append("TCP"); sport,dport=struct.unpack("!HH",frame[pos:pos+4]); flags=frame[pos+13]; doff=(frame[pos+12]>>4)*4
        p.update(sport=sport,dport=dport,tcp_flags=flags,payload=frame[pos+max(doff,20):])
    elif proto==17 and len(frame)>=pos+8:
        p["protocols"].append("UDP"); sport,dport,length=struct.unpack("!HHH",frame[pos:pos+6]); payload=frame[pos+8:pos+max(length,8)]
        p.update(sport=sport,dport=dport,udp_length=length,payload=payload)
        if sport==53 or dport==53:
            p["protocols"].append("DNS"); q=[]
            try:
                cur=12
                while cur<len(payload) and payload[cur]!=0:
                    size=payload[cur]; cur+=1
                    q.append(payload[cur:cur+size].decode("ascii",errors="replace")); cur+=size
                p["dns_name"]=".".join(q)
            except Exception: p["dns_name"]=""
    elif proto==1 and len(frame)>=pos+4:
        p["protocols"].append("ICMP"); p.update(icmp_type=frame[pos],icmp_code=frame[pos+1])
    return p
def read_pcap(path):
    with open(path,"rb") as f:
        h=f.read(24)
        if len(h)!=24 or h[:4] not in MAGIC: raise ValueError("Expected classic PCAP; PCAPNG is not supported by this simple reader.")
        endian=MAGIC[h[:4]]; _,_,_,_,snap,link=struct.unpack(endian+"HHIIII",h[4:24])
        if link!=1: raise ValueError("Only Ethernet-linktype PCAP is supported.")
        packets=[]; no=0
        while True:
            rec=f.read(16)
            if not rec: break
            if len(rec)!=16: raise ValueError("Truncated PCAP record header.")
            sec,frac,size,orig=struct.unpack(endian+"IIII",rec)
            if size>max(snap,1000000): raise ValueError("Unreasonable captured packet size.")
            frame=f.read(size)
            if len(frame)!=size: raise ValueError("Truncated PCAP frame.")
            no+=1; packets.append(parse_frame(frame,no,sec+frac/1000000))
        return packets
