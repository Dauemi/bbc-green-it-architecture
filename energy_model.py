"""
Energy and Carbon Impact Model
SPA vs Lightweight SSR Architecture

Reproducible computational model
Units:
- CPU time: milliseconds
- Bundle size: kilobytes
- Energy: watt-hours (Wh)
- Carbon: kilograms CO2
"""

import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ============================================================
# 1. Load Dataset
# ============================================================

with open("dataset.json") as f:
    data = json.load(f)

# ============================================================
# 2. Extract Parameters
# ============================================================

cpu_ms = {
    "SPA": data["legacySPA"]["cpuMs"],
    "SSR": data["lightweightSSR"]["cpuMs"]
}

bundle_kb = {
    "SPA": data["legacySPA"]["bundleKb"],
    "SSR": data["lightweightSSR"]["bundleKb"]
}

energy_coeff = {
    "cpu_per_ms": data["energyModel"]["cpuEnergyPerMs"],     # Wh per ms
    "network_per_kb": data["energyModel"]["networkEnergyPerKb"]  # Wh per KB
}

monthly_requests = data["trafficProfile"]["monthlyRequests"]

# UK grid average carbon intensity (kg CO2 per kWh)
CARBON_FACTOR = 0.18

# ============================================================
# 3. Energy Model
# ============================================================

def compute_energy_per_request(cpu, bundle):
    """
    Energy model per request:

    E_total = (CPU_ms × E_cpu_coeff) +
              (Bundle_kb × E_network_coeff)

    Returns: energy in Wh
    """
    return (
        cpu * energy_coeff["cpu_per_ms"] +
        bundle * energy_coeff["network_per_kb"]
    )

energy_per_request = {
    arch: compute_energy_per_request(cpu_ms[arch], bundle_kb[arch])
    for arch in cpu_ms
}

# ============================================================
# 4. Annual Scaling
# ============================================================

annual_requests = monthly_requests * 12

annual_energy_wh = {
    arch: energy_per_request[arch] * annual_requests
    for arch in energy_per_request
}

annual_energy_kwh = {
    arch: annual_energy_wh[arch] / 1000
    for arch in annual_energy_wh
}

# ============================================================
# 5. Carbon Conversion
# ============================================================

annual_co2_kg = {
    arch: annual_energy_kwh[arch] * CARBON_FACTOR
    for arch in annual_energy_kwh
}

co2_savings = annual_co2_kg["SPA"] - annual_co2_kg["SSR"]

# ============================================================
# 6. Structured Results Table
# ============================================================

results = pd.DataFrame({
    "Energy per Request (Wh)": energy_per_request,
    "Annual Energy (kWh)": annual_energy_kwh,
    "Annual CO2 (kg)": annual_co2_kg
})

print("\n==============================")
print("ANNUAL ARCHITECTURE IMPACT")
print("==============================\n")
print(results)
print("\nAnnual CO2 Savings (kg): {:,.0f}".format(co2_savings))

# ============================================================
# 7. Publication-Quality Plot
# ============================================================

plt.figure(figsize=(8, 6))

bars = plt.bar(
    annual_co2_kg.keys(),
    annual_co2_kg.values()
)

plt.ylabel("Annual CO2 Emissions (kg)")
plt.title("Annual Carbon Impact of Rendering Architecture")

plt.ticklabel_format(style='plain', axis='y')
plt.grid(axis='y', linestyle='--', alpha=0.6)

# Annotate bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:,.0f}",
        ha='center',
        va='bottom'
    )

plt.tight_layout()

# Save in publication formats
plt.savefig("annual_carbon_impact.pdf")
plt.savefig("annual_carbon_impact.svg")
plt.savefig("annual_carbon_impact.png", dpi=600)

plt.show()