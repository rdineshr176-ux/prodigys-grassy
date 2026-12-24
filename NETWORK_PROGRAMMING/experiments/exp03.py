import socket, threading, sys
HOST="127.0.0.1"; ECHO_PORT=5000; CHAT_PORT=6000
def echo_server(ready):
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind((HOST,ECHO_PORT)); srv.listen(1); ready.set()
        conn,addr=srv.accept()
        with conn:
            print("[SERVER] Connected:",addr)
            while True:
                data=conn.recv(1024)
                if not data: break
                print("[SERVER] Received:",data.decode(errors="replace")); conn.sendall(data)
def echo_demo():
    ready=threading.Event(); t=threading.Thread(target=echo_server,args=(ready,),daemon=True); t.start()
    if not ready.wait(3): print("Server startup failed."); return
    with socket.create_connection((HOST,ECHO_PORT),timeout=3) as c:
        for msg in ["Hello","Network Programming","bye"]:
            c.sendall(msg.encode()); print("[CLIENT] Echo:",c.recv(1024).decode())
    t.join(timeout=2)
def chat_server():
    print(f"[CHAT SERVER] Listening on {HOST}:{CHAT_PORT}. Type bye to stop.")
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind((HOST,CHAT_PORT)); srv.listen(1)
        c,addr=srv.accept()
        with c:
            print("[CHAT SERVER] Client:",addr)
            while True:
                data=c.recv(1024)
                if not data: break
                msg=data.decode(errors="replace"); print("Client:",msg)
                if msg.lower()=="bye": break
                reply=input("Server: "); c.sendall(reply.encode())
                if reply.lower()=="bye": break
def chat_client():
    with socket.create_connection((HOST,CHAT_PORT),timeout=10) as c:
        print("[CHAT CLIENT] Connected. Type bye to exit.")
        while True:
            msg=input("Client: "); c.sendall(msg.encode())
            if msg.lower()=="bye": break
            reply=c.recv(1024).decode(errors="replace"); print("Server:",reply)
            if reply.lower()=="bye": break
def main():
    while True:
        print("\nEXPERIMENT 03 | TCP SOCKETS\n[1] Automated echo demo\n[2] Start chat server\n[0] Back")
        choice=input("Choose: ").strip()
        if choice=="1": echo_demo()
        elif choice=="2": chat_server()
        elif choice=="0": return
        else: print("Invalid choice. The socket is listening, not your excuses.")
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="--chat-client": chat_client()
    else: main()
