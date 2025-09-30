from common_rt import plot_gantt
import math
# Dados fixos da questão
# A: T=25,C=10 | B: T=25,C=8 | C: T=50,C=5 | D: T=50,C=4 | E: T=100,C=2
# H=100, frame f=10 (menor frame que satisfaz as condições)

periods = [25,50,100]
Cmax = 10
H = math.lcm(*periods)

def frame_ok(f):
    cond1 = (H % f == 0)
    cond2 = (f >= Cmax)
    cond3 = all(2*f - math.gcd(f,T) <= T for T in periods)  # D=T
    return cond1 and cond2 and cond3

f=10
assert frame_ok(f), "Frame de 10 não atende as condições (esperado atender)"

frames = {
    0: [("A",10)],
    1: [("B",8),("E",2)],
    2: [("C",5),("D",4)],
    3: [("A",10)],
    4: [("B",8)],
    5: [("A",10)],
    6: [("B",8)],
    7: [("C",5),("D",4)],
    8: [("A",10)],
    9: [("B",8)],
}

def frames_to_segments(frames, frame_len):
    segs=[]
    for k in range(H//frame_len):
        t0 = k*frame_len
        used=0
        for (n,c) in frames[k]:
            segs.append((n, t0+used, t0+used+c))
            used+=c
        if used<frame_len:
            segs.append(("IDLE", t0+used, t0+frame_len))
    return segs

def main():
    print("Q3: Hiperperíodo H=", H, " | f escolhido:", f)
    print("Condições de f: divide H, f>=Cmax, e 2f-gcd(f,T)<=T para todos T")
    segs = frames_to_segments(frames, f)
    out = plot_gantt(segs, "Q3 - Executivo Cíclico (H=100, f=10)", "q3_gantt.png")
    print("Gantt salvo em:", out)

if __name__ == "__main__":
    main()
