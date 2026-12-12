import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Load data and keep houses that have size, age and price
data = pd.read_csv("housing_market_chapter2.csv")
d = data[["surface_sqm", "property_age_years", "price_usd"]].dropna()
S = d["surface_sqm"].values          # size (m^2)
A = d["property_age_years"].values   # age (years)
y = d["price_usd"].values            # actual price ($)
one = np.ones(len(y))


def report(name, P):
    rss = np.sum((y - P)**2)
    r2 = 1 - rss / np.sum((y - y.mean())**2)
    rmse = np.sqrt(rss / len(y))
    print(f"{name:24} R^2 = {r2:.5f}   RSS = {rss:.4e}   RMSE = {rmse:,.2f}")


def dollars(ax):
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: f"${v:,.0f}"))


def expo1(x, b0, b1):
    return b0 * np.exp(b1 * x)


def expo2(X, b0, b1, b2):
    return b0 * np.exp(b1 * X[0] + b2 * X[1])


# ---------- Part 1: separate models (one predictor each) ----------
for x, name, label in [(S, "Size", "Property size (m^2)"), (A, "Age", "Property age (years)")]:
    lin = np.polyfit(x, y, 1)
    quad = np.polyfit(x, y, 2)
    exp_b = curve_fit(expo1, x, y, p0=[100000, 0.001])[0]

    print(f"\n{name} only")
    print("  Linear:      b1, b0 =", lin.round(4))
    print("  Quadratic:   b2, b1, b0 =", quad.round(4))
    print("  Exponential: b0, b1 =", exp_b.round(6))
    report("  Linear", np.polyval(lin, x))
    report("  Quadratic", np.polyval(quad, x))
    report("  Exponential", expo1(x, *exp_b))

    t = np.linspace(x.min(), x.max(), 200)
    plt.figure(figsize=(8, 5))
    plt.scatter(x, y, s=8, color="gray", label="Data")
    plt.plot(t, np.polyval(lin, t), label="Linear", color="orange")
    plt.plot(t, np.polyval(quad, t), label="Quadratic", color="blue")
    plt.plot(t, expo1(t, *exp_b), label="Exponential", color="green")
    plt.xlabel(label)
    plt.ylabel("House price")
    dollars(plt.gca())
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"graph_{name.lower()}_only.png", dpi=150)


# ---------- Part 2: combined models (size and age together) ----------
b_lin = np.linalg.lstsq(np.column_stack([one, S, A]), y, rcond=None)[0]
b_quad = np.linalg.lstsq(np.column_stack([one, S, A, S**2, A**2, S*A]), y, rcond=None)[0]
b_exp = curve_fit(expo2, (S, A), y, p0=[100000, 0.01, -0.01])[0]


def linear(s, a):
    return b_lin[0] + b_lin[1]*s + b_lin[2]*a


def quad(s, a):
    return b_quad[0] + b_quad[1]*s + b_quad[2]*a + b_quad[3]*s**2 + b_quad[4]*a**2 + b_quad[5]*s*a


def expo(s, a):
    return expo2((s, a), *b_exp)


print("\nSize and age together")
print("  Linear:      b0..b2 =", b_lin.round(4))
print("  Quadratic:   b0..b5 =", b_quad.round(4))
print("  Exponential: b0..b2 =", b_exp.round(7))
report("  Linear", linear(S, A))
report("  Quadratic", quad(S, A))
report("  Exponential", expo(S, A))

# Predictions
print("\nPredictions:")
for s, a in [(60, 5), (100, 20), (150, 40)]:
    print(f"  {s} m^2, {a} years:  linear {linear(s, a):,.2f}   "
          f"quadratic {quad(s, a):,.2f}   exponential {expo(s, a):,.2f}")

# Graph: price vs size (age fixed at 20 years)
t = np.linspace(S.min(), S.max(), 200)
plt.figure(figsize=(8, 5))
plt.scatter(S, y, s=8, color="gray", label="Data (all ages)")
plt.plot(t, linear(t, 20), label="Linear", color="orange")
plt.plot(t, quad(t, 20), label="Quadratic", color="blue")
plt.plot(t, expo(t, 20), label="Exponential", color="green")
plt.xlabel("Property size (m^2), age fixed at 20 years")
plt.ylabel("House price")
dollars(plt.gca())
plt.legend()
plt.tight_layout()
plt.savefig("graph_combined_size.png", dpi=150)

# Graph: price vs age (size fixed at 100 m^2)
t = np.linspace(A.min(), A.max(), 200)
plt.figure(figsize=(8, 5))
plt.scatter(A, y, s=8, color="gray", label="Data (all sizes)")
plt.plot(t, linear(100, t), label="Linear", color="orange")
plt.plot(t, quad(100, t), label="Quadratic", color="blue")
plt.plot(t, expo(100, t), label="Exponential", color="green")
plt.xlabel("Property age (years), size fixed at 100 m^2")
plt.ylabel("House price")
dollars(plt.gca())
plt.legend()
plt.tight_layout()
plt.savefig("graph_combined_age.png", dpi=150)

plt.show()
