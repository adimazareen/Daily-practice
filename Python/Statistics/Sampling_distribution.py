rng = np.random.default_rng(SEED)
gpa = population["GPA"].to_numpy()
n = 100                                          # students in each sample
n_samples = 1_000                                # how many samples we draw

# One sample, as in real work.
one = gpa[rng.choice(N, n, replace=False)]
print(f"One sample of n = {n}:")
print(f"  x-bar = {one.mean():.4f}   (mu    = {mu:.4f})")
print(f"  s     = {one.std(ddof=1):.4f}   (sigma = {sigma:.4f})")
print(f"  p-hat = {np.mean(one >= 3.5):.4f}   (p     = {p:.4f})")

# Many samples: the same three statistics, recomputed on each one.
xbars, ss, phats = [], [], []
for _ in range(n_samples):
    smp = gpa[rng.choice(N, n, replace=False)]
    xbars.append(smp.mean())
    ss.append(smp.std(ddof=1))
    phats.append(np.mean(smp >= 3.5))
print(f"\nAcross {n_samples:,} samples, x-bar ranged from {min(xbars):.4f} to {max(xbars):.4f}.")

fig, axes = plt.subplots(1, 3, figsize=(14, 4))
for ax, values, truth, label in [(axes[0], xbars, mu, "x-bar"),
                                 (axes[1], ss, sigma, "s"),
                                 (axes[2], phats, p, "p-hat")]:
    ax.hist(values, bins=30, color=PALE, edgecolor=NAVY)
    ax.axvline(truth, color=ORANGE, lw=2.5, label="true parameter")
    ax.set_title(f"{label} over {n_samples:,} samples")
    ax.legend(fontsize=9)
plt.tight_layout()
plt.show()
