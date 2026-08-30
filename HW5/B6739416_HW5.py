P_S = {True: 0.30, False: 0.70}

P_C_given_S = {
    True:  {True: 0.05, False: 0.95},   
    False: {True: 0.01, False: 0.99},   
}

P_T_given_C = {
    True:  {"บวก": 0.90, "ลบ": 0.10},  
    False: {"บวก": 0.20, "ลบ": 0.80},   
}

def P_S_C_T(s, c, t):
    return P_S[s] * P_C_given_S[s][c] * P_T_given_C[c][t]

print("ข้อ 1: P(S=true, C=true, T='บวก')")
p1 = P_S_C_T(True, True, "บวก")
print(f"P(S=T)*P(C=T|S=T)*P(T=บวก|C=T)")
print(f"= {P_S[True]} * {P_C_given_S[True][True]} * {P_T_given_C[True]['บวก']}")
print(f"= {p1:.4f}")
print(f"--> คำตอบ: b) 0.0135\n")

print("ข้อ 42: P(T='บวก')  (Marginalize S และ C)")

P_T_pos = 0
for s in [True, False]:
    for c in [True, False]:
        contrib = P_S_C_T(s, c, "บวก")
        P_T_pos += contrib
        print(f"  P(S={s}, C={c}, T=บวก) = {contrib:.4f}")
print(f"P(T='บวก') = ผลรวม = {P_T_pos:.4f}")
print(f"--> คำตอบ: b) 0.2154\n")

print("ข้อ 43: P(C=true | T='บวก')  ใช้ Bayes' Theorem")

P_C_true_T_pos = sum(P_S_C_T(s, True, "บวก") for s in [True, False])
print(f"P(C=true, T=บวก) = {P_C_true_T_pos:.4f}")
print(f"P(T=บวก) = {P_T_pos:.4f}")
posterior_C = P_C_true_T_pos / P_T_pos
print(f"P(C=true|T=บวก) = {P_C_true_T_pos:.4f} / {P_T_pos:.4f} = {posterior_C:.4f}")
print(f"--> คำตอบ: b) 0.092\n")

print("ข้อ 44: P(S=true | T='บวก')  ใช้ Bayes' Theorem")

P_S_true_T_pos = sum(P_S_C_T(True, c, "บวก") for c in [True, False])
print(f"P(S=true, T=บวก) = {P_S_true_T_pos:.4f}")
print(f"P(T=บวก) = {P_T_pos:.4f}")
posterior_S = P_S_true_T_pos / P_T_pos
print(f"P(S=true|T=บวก) = {P_S_true_T_pos:.4f} / {P_T_pos:.4f} = {posterior_S:.4f}")
print(f"--> คำตอบ: a) 0.327\n")

print("ข้อ 45: จาก 1000 คน คาดว่ามี C=true และ T='บวก' กี่ราย?")
n_total = 1000
n_expected = n_total * P_C_true_T_pos
print(f"P(C=true, T=บวก) = {P_C_true_T_pos:.4f}")
print(f"จำนวนคนที่คาดว่า = 1000 * {P_C_true_T_pos:.4f} = {n_expected:.2f}")
print(f"--> คำตอบ: b) ≈ 20\n")

print("สรุปคำตอบทั้งหมด")
print(f"ข้อ 1  : P(S=T,C=T,T=บวก)     = {p1:.4f}  --> b) 0.0135")
print(f"ข้อ 42 : P(T=บวก)              = {P_T_pos:.4f}  --> b) 0.2154")
print(f"ข้อ 43 : P(C=T|T=บวก)          = {posterior_C:.4f}  --> b) 0.092")
print(f"ข้อ 44 : P(S=T|T=บวก)          = {posterior_S:.4f}  --> a) 0.327")
print(f"ข้อ 45 : จำนวนคน (จาก 1000)    = {n_expected:.2f}    --> b) ≈ 20")