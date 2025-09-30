from common_rt import (
    rta_fixed_priority, simulate_fixed_priority, simulate_edf, simulate_llf,
    plot_gantt, lcm_list
)

tab1=[("A",3,7,7),("B",2,12,12),("C",2,20,20)]
tab2=[("T1",1,4,4),("T2",2,6,6),("T3",3,10,7)]
tab6=[("T1",3,10,10),("T2",3,10,10),("T3",3,10,10),("T4",2,100,100)]

def dm_order(tasks): return sorted(tasks, key=lambda x: (x[3], x[2], x[0]))

def utilization(tasks): return sum(C/T for (_,C,T,_) in tasks)

def all_D_equals_T(tasks): return all(D==T for (_,_,T,D) in tasks)

def do_dm(tasks, label):
    ts = dm_order(tasks)
    rta = rta_fixed_priority(ts)
    ok = all(ok for (_,_,ok) in rta)
    print(f"[Q6/DM {label}] RTA:", rta, "| Escalonável?", ok)
    if ok:
        H = lcm_list([T for (_,_,T,_) in ts])
        segs = simulate_fixed_priority(ts, horizon=H)
        out = plot_gantt(segs, f"Q6 - DM ({label})", f"q6_dm_{label}.png")
        print(f"[Q6/DM {label}] Gantt salvo em:", out)
    else:
        print(f"[Q6/DM {label}] Gantt não foi gerado por reprovação na RTA.")

def do_edf(tasks, label):
    U = utilization(tasks)
    ok = all_D_equals_T(tasks) and U <= 1.0
    print(f"[Q6/EDF {label}] D==T? {all_D_equals_T(tasks)} | U={U:.4f} | Escalonável? {ok}")
    H = lcm_list([T for (_,_,T,_) in tasks])
    segs = simulate_edf(tasks, horizon=H)
    out = plot_gantt(segs, f"Q6 - EDF ({label})", f"q6_edf_{label}.png")
    print(f"[Q6/EDF {label}] Gantt salvo em:", out, "(gera sempre para visualização)")

def do_llf(tasks, label):
    H = lcm_list([T for (_,_,T,_) in tasks])
    segs = simulate_llf(tasks, horizon=H)
    out = plot_gantt(segs, f"Q6 - LLF ({label})", f"q6_llf_{label}.png")
    print(f"[Q6/LLF {label}] Gantt salvo em:", out)

def main():
    print("Q6: DM, LLF e EDF com os mesmos dados de Q5 (Tabelas 1, 2 e 6).")
    for tasks, lab in [(tab1,"tab1"),(tab2,"tab2"),(tab6,"tab6")]:
        do_dm(tasks, lab)
        do_llf(tasks, lab)
        do_edf(tasks, lab)

if __name__ == "__main__":
    main()
