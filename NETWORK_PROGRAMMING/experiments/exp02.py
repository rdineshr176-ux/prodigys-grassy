import socket
from pathlib import Path
HOST,PORT="example.com",80
OUT=Path(__file__).resolve().parents[2]/"outputs"/"downloaded_page.html"
def main():
    print("EXPERIMENT 02 | HTTP CLIENT OVER TCP")
    request=f"GET / HTTP/1.1\r\nHost: {HOST}\r\nUser-Agent: Prodigys-Grassy-Lab/1.0\r\nConnection: close\r\n\r\n"
    response=bytearray()
    try:
        with socket.create_connection((HOST,PORT),timeout=12) as s:
            s.sendall(request.encode("ascii"))
            while True:
                chunk=s.recv(4096)
                if not chunk: break
                response.extend(chunk)
    except OSError as exc:
        print("[NETWORK ERROR]",exc)
        print("Check internet access or a network policy blocking TCP/80."); return
    head,sep,body=bytes(response).partition(b"\r\n\r\n")
    print(head.decode("iso-8859-1",errors="replace"))
    OUT.parent.mkdir(parents=True,exist_ok=True); OUT.write_bytes(body if sep else response)
    print("\nSaved:",OUT,"| body bytes:",len(body if sep else response))
if __name__=="__main__": main()
