from common_rt import plot_line

def simulate_capacity(Q=8,P=32,t0=0,C_aper=8,horizon=80):
    cap = Q
    xs=[]; ys=[]
    rem=C_aper
    for t in range(horizon):
        xs.append(t); ys.append(cap)
        if t==t0 and rem>0:
            use=min(cap,rem); cap-=use; rem-=use
        if t==t0+P: cap+=Q
    return xs, ys

def main():
    print("Q7: Diagrama da capacidade do Sporadic Server (Q=8,P=32).")
    xs,ys = simulate_capacity()
    out = plot_line(xs, ys, "Q7 - Capacidade do Sporadic Server", "tempo", "capacidade", "q7_capacity.png")
    print("Gráfico salvo em:", out)

if __name__ == "__main__":
    main()
