rng = np.random.default_rng(SEED)
n_sets, n_tosses = 100_000, 5
X = (rng.random((n_sets, n_tosses)) < 0.5).sum(axis=1)    # heads in each set of tosses

x = np.arange(0, n_tosses + 1)
pmf = np.array([comb(n_tosses, v) / 2**n_tosses for v in x])   # counting sequences: C(n, x) / 2^n
table = pd.DataFrame({"x": x,
                      "relative frequency": [np.mean(X == v) for v in x],
                      "PMF  P(X = x)": pmf,
                      "CDF  P(X <= x)": np.cumsum(pmf)})
print(table.round(4).to_string(index=False))

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
axes[0].bar(x, table["relative frequency"], color=PALE, edgecolor=NAVY, label="relative frequency")
axes[0].scatter(x, pmf, color=RED, zorder=3, label="PMF")
axes[0].set_title("PMF: probability sits on separate values")
axes[0].legend()
axes[1].step(np.r_[-1, x, n_tosses + 1], np.r_[0, np.cumsum(pmf), 1], where="post", color=NAVY, lw=2)
axes[1].set_title("CDF: running total of the PMF, from 0 up to 1")
for ax in axes:
    ax.set_xlabel(f"x = number of heads in {n_tosses} tosses")
plt.tight_layout()
plt.show()
