import socket, threading
from datetime import datetime
HOST,PORT="127.0.0.1",7000
def server(ready):
    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:
        s.bind((HOST,PORT)); ready.set()
        data,addr=s.recvfrom(1024); print("[SERVER] Request:",data.decode(errors="replace"),"from",addr)
        s.sendto(datetime.now().strftime("%d-%m-%Y %H:%M:%S").encode(),addr)
def main():
    print("EXPERIMENT 04 | UDP DATE-TIME")
    ready=threading.Event(); t=threading.Thread(target=server,args=(ready,),daemon=True); t.start()
    if not ready.wait(3): print("Server startup failed."); return
    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as c:
        c.settimeout(5); c.sendto(b"TIME",(HOST,PORT))
        try: data,_=c.recvfrom(1024); print("[CLIENT] Server date/time:",data.decode())
        except socket.timeout: print("[CLIENT] Request timed out.")
    t.join(timeout=2)
if __name__=="__main__": main()
