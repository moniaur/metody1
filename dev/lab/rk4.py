import numpy as np
import matplotlib.pyplot as plt

def model(y, t, S):
    G, R = y
    
    kT=0.5 
    kG=0.2
    vB=0.1
    vmaxS=1.5
    KS=0.5
    vmaxG=2.0
    KG=0.8
    kR=0.3
    
    dGdt = kT * R - kG * G
    dRdt = vB + vmaxS * (S / (KS + S)) + vmaxG * (G / (KG + G))**2 - kR * R
    
    return np.array([dGdt, dRdt])

def rk4(f, y, t, h, S):
    k1 = f(y, t, S)
    k2 = f(y + h/2 * k1, t + h/2, S)
    k3 = f(y + h/2 * k2, t + h/2, S)
    k4 = f(y + h * k3, t + h, S)
    
    return y + (h/6) * (k1 + 2*k2 + 2*k3 + k4)

h = 0.1             
t_final = 100       
t_points = np.arange(0, t_final, h)
y0 = np.array([0.1, 0.1])  
S_val = 1.0         


results = np.zeros((len(t_points), 2))
results[0] = y0

for i in range(len(t_points) - 1):
    results[i+1] = rk4(model, results[i], t_points[i], h, S_val)

G_res = results[:, 0]
R_res = results[:, 1]
plt.plot(t_points, G_res, label='Dla mRNA(G) GATA 3', color='red', linewidth=2)
plt.plot(t_points, R_res, label='Dla białka(R) GATA 3', color='blue', linewidth=2)
plt.title("Model Matematyczny GATA 3 Metodą RK4")
plt.xlabel("Czas")
plt.ylabel("Stężenie")
plt.legend()
plt.show()