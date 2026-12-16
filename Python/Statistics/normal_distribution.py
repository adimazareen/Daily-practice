rng = np.random.default_rng(SEED)
mu, sigma = 70, 10
scores = rng.normal(mu, sigma, size=100_000)

for k, rule in [(1, "68%"), (2, "95%"), (3, "99.7%")]:
    share = np.mean(np.abs(scores - mu) <= k * sigma)
    exact = stats.norm.cdf(k) - stats.norm.cdf(-k)
    print(f"Within {k} sd of the mean: simulated {share:.4f}, exact {exact:.4f}, rule of thumb {rule}")

z = (85 - mu) / sigma
print(f"\nA score of 85 has z = {z:.1f}.")
print(f"P(X > 85): simulated {np.mean(scores > 85):.4f}, exact 1 - F(z) = {1 - stats.norm.cdf(z):.4f}")

grid = np.linspace(mu - 4 * sigma, mu + 4 * sigma, 400)
fig, ax = plt.subplots()
ax.hist(scores, bins=80, density=True, color=PALE, edgecolor="white", label="simulated scores")
for k, alpha in [(3, 0.15), (2, 0.3), (1, 0.5)]:
    band = grid[np.abs(grid - mu) <= k * sigma]
    ax.fill_between(band, stats.norm.pdf(band, mu, sigma), color=NAVY, alpha=alpha)
ax.plot(grid, stats.norm.pdf(grid, mu, sigma), color=NAVY, lw=2, label="Normal PDF")
ax.axvline(85, color=RED, lw=2, ls="--", label="score 85")
ax.set_xlabel("exam score")
ax.set_ylabel("density")
ax.set_title("Bands at 1, 2 and 3 standard deviations")
ax.legend()
plt.show()
