"""
Monte Carlo Carbon Impact Comparison
Heavyweight BBC-style SPA vs Lightweight SSR

Model Features:
- Annual scaling
- Carbon conversion
- ±15% coefficient uncertainty
- High-resolution export (600 DPI)
- Vector export (PDF)
"""

import json
import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# 1. Load Dataset
# ============================================================

with open("dataset.json") as f:
    data = json.load(f)

# ============================================================
# 2. Extract Base Parameters
# ============================================================

cpu_spa = data["legacySPA"]["cpuMs"]
cpu_ssr = data["lightweightSSR"]["cpuMs"]

bundle_spa = data["legacySPA"]["bundleKb"]
bundle_ssr = data["lightweightSSR"]["bundleKb"]

cpu_energy_coeff = data["energyModel"]["cpuEnergyPerMs"]
network_energy_coeff = data["energyModel"]["networkEnergyPerKb"]

monthly_requests = data["trafficProfile"]["monthlyRequests"]
annual_requests = monthly_requests * 12

# UK grid carbon intensity (kg CO2 per kWh)
CARBON_FACTOR = 0.18

# ============================================================
# 3. Monte Carlo Simulation
# ============================================================

SIMULATIONS = 5000
UNCERTAINTY = 0.15  # ±15%

spa_co2_results = []
ssr_co2_results = []

for _ in range(SIMULATIONS):

    # Apply uncertainty variation
    cpu_coeff_var = cpu_energy_coeff * np.random.uniform(1 - UNCERTAINTY, 1 + UNCERTAINTY)
    net_coeff_var = network_energy_coeff * np.random.uniform(1 - UNCERTAINTY, 1 + UNCERTAINTY)

    # Energy per request (Wh)
    spa_energy = (cpu_spa * cpu_coeff_var) + (bundle_spa * net_coeff_var)
    ssr_energy = (cpu_ssr * cpu_coeff_var) + (bundle_ssr * net_coeff_var)

    # Annual kWh
    spa_kwh = (spa_energy * annual_requests) / 1000
    ssr_kwh = (ssr_energy * annual_requests) / 1000

    # Annual CO2 (kg)
    spa_co2 = spa_kwh * CARBON_FACTOR
    ssr_co2 = ssr_kwh * CARBON_FACTOR

    spa_co2_results.append(spa_co2)
    ssr_co2_results.append(ssr_co2)

# ============================================================
# 4. Summary Statistics
# ============================================================

print("\n==============================")
print("MONTE CARLO RESULTS (Annual CO2 kg)")
print("==============================\n")

print("Heavyweight SPA:")
print("Mean:", np.mean(spa_co2_results))
print("Std Dev:", np.std(spa_co2_results))

print("\nLightweight SSR:")
print("Mean:", np.mean(ssr_co2_results))
print("Std Dev:", np.std(ssr_co2_results))

# ============================================================
# 5. Box Plot (Single Figure Only)
# ============================================================

plt.figure(figsize=(8, 6))

plt.boxplot(
    [spa_co2_results, ssr_co2_results],
    labels=["Heavyweight SPA", "Lightweight SSR"],
    showfliers=False
)

plt.ylabel("Annual CO2 Emissions (kg)")
plt.title("Annual Carbon Emissions Distribution\nMonte Carlo Simulation (±15% Uncertainty)")

plt.ticklabel_format(style='plain', axis='y')
plt.grid(axis='y', linestyle='--', alpha=0.6)

plt.tight_layout()

# Save high-quality outputs
plt.savefig("carbon_boxplot_comparison.png", dpi=600)
plt.savefig("carbon_boxplot_comparison.pdf")
plt.savefig("carbon_boxplot_comparison.svg")

plt.show()