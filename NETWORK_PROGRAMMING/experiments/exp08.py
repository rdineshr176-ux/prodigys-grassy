import heapq
G={"A":{"B":2,"C":5},"B":{"A":2,"C":1,"D":4},"C":{"A":5,"B":1,"D":2},"D":{"B":4,"C":2}}
def distance_vector():
    nodes=list(G); inf=10**9
    d={u:{v:(0 if u==v else inf) for v in nodes} for u in nodes}
    nxt={u:{v:"-" for v in nodes} for u in nodes}
    for u in nodes:
        for v,w in G[u].items(): d[u][v]=w; nxt[u][v]=v
    changed=True
    while changed:
        changed=False
        for u in nodes:
            for nb,w in G[u].items():
                for dest in nodes:
                    if w+d[nb][dest]<d[u][dest]:
                        d[u][dest]=w+d[nb][dest]; nxt[u][dest]=nb; changed=True
    print("\nDISTANCE VECTOR (BELLMAN-FORD)")
    for u in nodes:
        print(f"\nRouter {u}\nDestination Cost NextHop")
        for v in nodes:
            if u!=v: print(f"{v:<11} {d[u][v]:<4} {nxt[u][v]}")
def dijkstra(src):
    dist={n:float("inf") for n in G}; prev={}; dist[src]=0; q=[(0,src)]
    while q:
        d,u=heapq.heappop(q)
        if d!=dist[u]: continue
        for v,w in G[u].items():
            if d+w<dist[v]: dist[v]=d+w; prev[v]=u; heapq.heappush(q,(dist[v],v))
    return dist,prev
def main():
    print("EXPERIMENT 08 | ROUTING ALGORITHMS")
    distance_vector()
    print("\nLINK STATE (DIJKSTRA) FROM A")
    dist,prev=dijkstra("A")
    for dst in G:
        if dst=="A": continue
        path=[dst]
        while path[-1]!="A": path.append(prev[path[-1]])
        print(f"A -> {dst}: cost {dist[dst]}, path {'-'.join(reversed(path))}")
if __name__=="__main__": main()
