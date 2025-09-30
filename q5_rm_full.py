import time
from common_rt import rta_fixed_priority, simulate_fixed_priority, plot_gantt, lcm_list

tab1=[("A",3,7,7),("B",2,12,12),("C",2,20,20)]
tab2=[("T1",1,4,4),("T2",2,6,6),("T3",3,10,7)]
tab6=[("T1",3,10,10),("T2",3,10,10),("T3",3,10,10),("T4",2,100,100)]

def rm_order(tasks): return sorted(tasks, key=lambda x: (x[2], x[0]))

def run_rm(tasks, label):
    t0=time.perf_counter()
    ts = rm_order(tasks)
    rta = rta_fixed_priority(ts)
    ok = all(ok for (_,_,ok) in rta)
    print(f"[Q5/RM {label}] RTA:", rta, "| Escalonável?", ok)
    if not ok:
        print(f"[Q5/RM {label}] Gantt não foi gerado por ser falso.")
    else:
        H = lcm_list([T for (_,_,T,_) in ts])
        segs = simulate_fixed_priority(ts, horizon=H)
        out = plot_gantt(segs, f"Q5 - RM ({label})", f"q5_rm_{label}.png")
        print(f"[Q5/RM {label}] Gantt salvo em:", out)
    t1=time.perf_counter()
    print(f"[Q5/RM {label}] Tempo interno (perf_counter): {t1-t0:.6f} s")

def main():
    print("Q5: Implementação RM com checagem antes de escalonar e Gantt.")
    run_rm(tab1, "tab1")
    run_rm(tab2, "tab2")
    run_rm(tab6, "tab6")

if __name__ == "__main__":
    main()
