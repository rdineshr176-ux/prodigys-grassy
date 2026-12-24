from pathlib import Path
import csv
def main():
    print("EXPERIMENT 06 | TCP RENO CONGESTION WINDOW")
    print("Built-in educational simulation. NS-2 sample is in optional_ns2/.")
    cwnd=1.0; threshold=16.0; rows=[]
    for rtt in range(1,31):
        phase="slow start" if cwnd<threshold else "congestion avoidance"
        cwnd=cwnd*2 if cwnd<threshold else cwnd+1
        lost=rtt in (8,18,25)
        if lost: threshold=max(cwnd/2,2); cwnd=threshold
        rows.append((rtt,round(cwnd,2),round(threshold,2),phase,lost))
        print(f"RTT {rtt:02} | cwnd {cwnd:6.2f} | ssthresh {threshold:6.2f} | {phase:22} {'#'*min(50,int(cwnd))}"+(" [LOSS]" if lost else ""))
    out=Path(__file__).resolve().parents[2]/"outputs"/"reno_cwnd.csv"; out.parent.mkdir(parents=True,exist_ok=True)
    with out.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["RTT","cwnd","ssthresh","phase","packet_loss"]); w.writerows(rows)
    print("\nCSV saved:",out)
if __name__=="__main__": main()
