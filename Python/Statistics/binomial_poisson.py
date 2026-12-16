rng = np.random.default_rng(SEED)
reps = 1_000_000                                   # each example is repeated a million times

tosses = rng.binomial(100, 0.5, size=reps)         # heads in 100 tosses, a million times
defects = rng.binomial(25, 0.04, size=reps)        # defectives in a sample of 25
calls = rng.poisson(15, size=reps)                 # calls on a day, a million days

print(f"P(X = 70),  Binomial(100, 0.5): formula {stats.binom.pmf(70, 100, 0.5):.2e}, frequency {np.mean(tosses == 70):.2e}")
print(f"P(X <= 1),  Binomial(25, 0.04): formula {stats.binom.cdf(1, 25, 0.04):.4f},   frequency {np.mean(defects <= 1):.4f}")
print(f"P(X = 20),  Poisson(15):        formula {stats.poisson.pmf(20, 15):.4f},   frequency {np.mean(calls == 20):.4f}")

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
k = np.arange(30, 71)
axes[0].bar(k, [np.mean(tosses == v) for v in k], color=PALE, edgecolor=NAVY, label="relative frequency")
axes[0].plot(k, stats.binom.pmf(k, 100, 0.5), "o", color=RED, ms=4, label="Binomial PMF")
axes[0].set_title("Heads in 100 tosses")
k = np.arange(0, 36)
axes[1].bar(k, [np.mean(calls == v) for v in k], color=PALE, edgecolor=PURPLE, label="relative frequency")
axes[1].plot(k, stats.poisson.pmf(k, 15), "o", color=RED, ms=4, label="Poisson PMF")
axes[1].set_title("Calls per day, average 15")
for ax in axes:
    ax.set_xlabel("k")
    ax.legend()
axes[0].set_ylabel("P(X = k)")
plt.tight_layout()
plt.show()
