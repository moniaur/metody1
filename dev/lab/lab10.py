import numpy as np
import scipy as sp

dict={}
def dipole_rho(N: int, sigma: float, amp: float = 1.0):
    yy, xx = np.mgrid[0:N, 0:N]

    x_plus, y_plus = 0.35 * (N - 1), 0.50 * (N - 1)
    x_minus, y_minus = 0.65 * (N - 1), 0.50 * (N - 1)

    rho = amp * np.exp(-((xx - x_plus) ** 2 + (yy - y_plus) ** 2) / (2 * sigma**2))
    rho -= amp * np.exp(-((xx - x_minus) ** 2 + (yy - y_minus) ** 2) / (2 * sigma**2))
    return rho

N=20
L=1.0
h=L / (N+1)
sigma=2.0
rho=dipole_rho(N, sigma)
n=N*N
A=np.zeros((n,n))
b=h**2*rho.reshape(n)
for j in range(N):
    for i in range(N):
        k = j*N + i
        A[k,k] = 4
        if i-1 >= 0:
            A[k,k-1] = -1
        if i+1 < N:
            A[k,k+1] = -1
        if j-1 >= 0:
            A[k, k-N] = -1
        if j+1 < N:
            A[k,k+N] = -1
pivot = 0
for k in range(n):
    pivot = k
    for i in range(k+1, n):
        if abs(A[i,k]) > abs(A[pivot,k]):
            pivot = i
        A[k], A[pivot] = A[pivot], A[k]
        b[k], b[pivot] = b[pivot], b[k]
        for i in range(k+1, n):
            m = A[i,k] / A[k,k]
            for j in range(k, n):
                A[i,j] = A[i,j] - m * A[k,j]
                b[i] = b[i] - m * b[k]