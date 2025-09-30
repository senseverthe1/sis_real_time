from common_rt import rta_fixed_priority, simulate_fixed_priority, plot_gantt, lcm_list

# Tabela 1 e 2
tab1=[("A",3,7,7),("B",2,12,12),("C",2,20,20)]
tab2=[("T1",1,4,4),("T2",2,6,6),("T3",3,10,7)]

def rm_order(tasks): return sorted(tasks, key=lambda x: (x[2], x[0]))

def run_set(tasks, label):
    ts = rm_order(tasks)
    rta = rta_fixed_priority(ts)
    ok = all(ok for (_,_,ok) in rta)
    H = lcm_list([T for (_,_,T,_) in ts])
    segs = simulate_fixed_priority(ts, horizon=H)
    out = plot_gantt(segs, f"Q4 - RM Gantt ({label})", f"q4_{label}_rm.png")
    print(f"[{label}] RTA:", rta, "| Escalonável?", ok, "| Gantt:", out)

def main():
    print("Q4: aplicando RM e gerando Gantt para Tabela 1 e 2")
    run_set(tab1, "tab1")
    run_set(tab2, "tab2")

if __name__ == "__main__":
    main()
