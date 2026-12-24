import socket,threading,time
HOST="127.0.0.1"; TP=8101; UP=8102; COUNT=1200; PAYLOAD=b"G"*1024
def tcp_rx(ready,total):
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); s.bind((HOST,TP)); s.listen(1); ready.set()
        c,_=s.accept()
        with c:
            while True:
                d=c.recv(65536)
                if not d: break
                total[0]+=len(d)
def udp_rx(ready,count):
    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:
        s.bind((HOST,UP)); s.settimeout(3); ready.set()
        while count[0]<COUNT:
            try:
                d,_=s.recvfrom(2048)
                if d==b"STOP": break
                count[0]+=1
            except socket.timeout: break
def main():
    print("EXPERIMENT 07 | TCP / UDP LOOPBACK PERFORMANCE")
    print("Controlled localhost benchmark, not an Internet speed test.")
    ready,total=threading.Event(),[0]; t=threading.Thread(target=tcp_rx,args=(ready,total),daemon=True); t.start(); ready.wait(2)
    start=time.perf_counter()
    with socket.create_connection((HOST,TP),timeout=5) as c:
        for _ in range(COUNT): c.sendall(PAYLOAD)
    t.join(5); elapsed=max(time.perf_counter()-start,1e-9)
    ur,uc=threading.Event(),[0]; u=threading.Thread(target=udp_rx,args=(ur,uc),daemon=True); u.start(); ur.wait(2)
    start=time.perf_counter()
    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as c:
        for _ in range(COUNT): c.sendto(PAYLOAD,(HOST,UP))
        c.sendto(b"STOP",(HOST,UP))
    u.join(5); ue=max(time.perf_counter()-start,1e-9)
    print(f"TCP received bytes : {total[0]}")
    print(f"TCP throughput     : {total[0]*8/elapsed/1000:.1f} kbps")
    print(f"UDP packets sent   : {COUNT}")
    print(f"UDP packets received: {uc[0]}")
    print(f"UDP packet loss    : {COUNT-uc[0]}")
    print(f"UDP throughput     : {uc[0]*len(PAYLOAD)*8/ue/1000:.1f} kbps")
    print("Values depend on host OS/scheduling; do not copy these as fixed manual output.")
if __name__=="__main__": main()
