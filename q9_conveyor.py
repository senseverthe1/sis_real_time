from common_rt import rta_fixed_priority, simulate_fixed_priority, plot_gantt, lcm_list

tab6=[("T1",3,10,10),("T2",3,10,10),("T3",3,10,10),("T4",2,100,100)]
def rm_order(tasks): return sorted(tasks, key=lambda x: (x[2], x[0]))

def main():
    print("Q9: Sistema de esteiras (Tabela 6) — Gantt com RM e RTA.")
    ts = rm_order(tab6)
    rta = rta_fixed_priority(ts)
    ok = all(ok for (_,_,ok) in rta)
    print("RTA:", rta, "| Escalonável?", ok)
    H = lcm_list([T for (_,_,T,_) in ts])
    segs = simulate_fixed_priority(ts, horizon=H)
    out = plot_gantt(segs, "Q9 - RM Gantt (Tabela 6)", "q9_tab6_rm.png")
    print("Gantt salvo em:", out)

if __name__ == "__main__":
    main()
