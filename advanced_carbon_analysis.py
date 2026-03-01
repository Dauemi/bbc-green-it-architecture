"""
Advanced Carbon Impact Analysis
Heavyweight BBC-style SPA vs Lightweight SSR

Includes:
- Monte Carlo simulation
- Box plot
- Violin plot
- 95% confidence intervals
- Peak traffic stress scenario
- Statistical significance testing
- High-resolution and vector exports
"""

import json
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# ============================================================
# 1. Load Dataset
# ============================================================

with open("dataset.json") as f:
    data = json.load(f)

cpu_spa = data["legacySPA"]["cpuMs"]
cpu_ssr = data["lightweightSSR"]["cpuMs"]

bundle_spa = data["legacySPA"]["bundleKb"]
bundle_ssr = data["lightweightSSR"]["bundleKb"]

cpu_energy_coeff = data["energyModel"]["cpuEnergyPerMs"]
network_energy_coeff = data["energyModel"]["networkEnergyPerKb"]

monthly_requests = data["trafficProfile"]["monthlyRequests"]
peak_multiplier = data["trafficProfile"]["peakMultiplier"]

annual_requests = monthly_requests * 12
peak_annual_requests = annual_requests * peak_multiplier

CARBON_FACTOR = 0.18  # kg CO2 per kWh
SIMULATIONS = 5000
UNCERTAINTY = 0.15

# ============================================================
# 2. Monte Carlo Simulation
# ============================================================

spa_results = []
ssr_results = []
spa_peak_results = []
ssr_peak_results = []

for _ in range(SIMULATIONS):

    cpu_coeff_var = cpu_energy_coeff * np.random.uniform(1 - UNCERTAINTY, 1 + UNCERTAINTY)
    net_coeff_var = network_energy_coeff * np.random.uniform(1 - UNCERTAINTY, 1 + UNCERTAINTY)

    spa_energy = (cpu_spa * cpu_coeff_var) + (bundle_spa * net_coeff_var)
    ssr_energy = (cpu_ssr * cpu_coeff_var) + (bundle_ssr * net_coeff_var)

    # Normal annual
    spa_kwh = (spa_energy * annual_requests) / 1000
    ssr_kwh = (ssr_energy * annual_requests) / 1000

    spa_co2 = spa_kwh * CARBON_FACTOR
    ssr_co2 = ssr_kwh * CARBON_FACTOR

    # Peak annual
    spa_peak_kwh = (spa_energy * peak_annual_requests) / 1000
    ssr_peak_kwh = (ssr_energy * peak_annual_requests) / 1000

    spa_peak_co2 = spa_peak_kwh * CARBON_FACTOR
    ssr_peak_co2 = ssr_peak_kwh * CARBON_FACTOR

    spa_results.append(spa_co2)
    ssr_results.append(ssr_co2)
    spa_peak_results.append(spa_peak_co2)
    ssr_peak_results.append(ssr_peak_co2)

spa_results = np.array(spa_results)
ssr_results = np.array(ssr_results)

# ============================================================
# 3. Statistical Testing
# ============================================================

t_stat, p_value = stats.ttest_ind(spa_results, ssr_results)

print("\nT-test Results")
print("T-statistic:", t_stat)
print("P-value:", p_value)

# ============================================================
# 4. Box Plot
# ============================================================

plt.figure(figsize=(8,6))
plt.boxplot([spa_results, ssr_results],
            labels=["Heavyweight SPA", "Lightweight SSR"],
            showfliers=False)

plt.ylabel("Annual CO2 Emissions (kg)")
plt.title("Carbon Emissions Distribution (Monte Carlo)")
plt.ticklabel_format(style='plain', axis='y')
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("boxplot_carbon.png", dpi=600)
plt.savefig("boxplot_carbon.pdf")
plt.show()

# ============================================================
# 5. Violin Plot
# ============================================================

plt.figure(figsize=(8,6))
plt.violinplot([spa_results, ssr_results], showmeans=True)

plt.xticks([1, 2], ["Heavyweight SPA", "Lightweight SSR"])
plt.ylabel("Annual CO2 Emissions (kg)")
plt.title("Carbon Emissions Density Distribution")
plt.ticklabel_format(style='plain', axis='y')
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("violin_carbon.png", dpi=600)
plt.savefig("violin_carbon.pdf")
plt.show()

# ============================================================
# 6. Bar Chart with 95% Confidence Intervals
# ============================================================

spa_mean = np.mean(spa_results)
ssr_mean = np.mean(ssr_results)

spa_ci = stats.sem(spa_results) * 1.96
ssr_ci = stats.sem(ssr_results) * 1.96

plt.figure(figsize=(8,6))
plt.bar(["Heavyweight SPA", "Lightweight SSR"],
        [spa_mean, ssr_mean],
        yerr=[spa_ci, ssr_ci],
        capsize=8)

plt.ylabel("Annual CO2 Emissions (kg)")
plt.title("Mean Annual CO2 with 95% Confidence Intervals")
plt.ticklabel_format(style='plain', axis='y')
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("bar_ci_carbon.png", dpi=600)
plt.savefig("bar_ci_carbon.pdf")
plt.show()

# ============================================================
# 7. Peak Traffic Stress Test
# ============================================================

plt.figure(figsize=(8,6))
plt.boxplot([spa_peak_results, ssr_peak_results],
            labels=["Heavyweight SPA (Peak)", "Lightweight SSR (Peak)"],
            showfliers=False)

plt.ylabel("Annual CO2 Emissions (kg)")
plt.title("Peak Traffic Carbon Impact (2.5× Load)")
plt.ticklabel_format(style='plain', axis='y')
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("peak_traffic_carbon.png", dpi=600)
plt.savefig("peak_traffic_carbon.pdf")
plt.show()

# ============================================================
# 8. Summary Output
# ============================================================

print("\nMean Annual CO2 (kg)")
print("Heavyweight SPA:", spa_mean)
print("Lightweight SSR:", ssr_mean)
print("Difference (kg):", spa_mean - ssr_mean)