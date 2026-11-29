import numpy as np
from scipy.integrate import solve_ivp

mu = 398600.4418  # km^3/s^2

def two_body(t, y):
    r = y[:3]
    return np.concatenate([y[3:], -mu * r / np.linalg.norm(r)**3])

y0 = [7000, 0, 0, 0, 7.546, 0]  # roughly a LEO orbit
sol = solve_ivp(two_body, [0, 5400], y0, rtol=1e-9, atol=1e-9)
print(sol.y[:3, -1])