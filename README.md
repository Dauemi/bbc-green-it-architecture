# BBC Green IT Architecture Case Study
![Academic Project](https://img.shields.io/badge/Type-Academic%20Research-blue)
![Green IT](https://img.shields.io/badge/Domain-Green%20IT-brightgreen)
![Carbon Reduction](https://img.shields.io/badge/Focus-Carbon%20Reduction-success)
![Monte Carlo Simulation](https://img.shields.io/badge/Analysis-Monte%20Carlo-blueviolet)
![License MIT](https://img.shields.io/badge/License-MIT-yellow)

## Overview

This project evaluates the carbon footprint impact of frontend web architecture decisions.

The study compares:

- A heavyweight Single Page Application (SPA)
- A lightweight Server-Side Rendering (SSR) architecture

Using a modeled traffic profile of 5.5 billion monthly requests, the analysis estimates annual carbon emissions under both normal and peak traffic conditions.

This project was developed as part of a Green IT coursework module focused on sustainable computing and digital carbon reduction.

---

## Research Objective

To quantify how frontend architectural choices influence:

- CPU energy consumption
- Network transfer energy
- Infrastructure scaling
- Annual CO₂ emissions

The goal is to demonstrate that sustainable software design can significantly reduce digital service carbon intensity.

---

## Architecture Comparison

### Heavyweight SPA
- Client-side rendering (hydration-heavy)
- Large JavaScript bundle
- Higher browser CPU usage
- More API calls
- Increased infrastructure demand

### Lightweight SSR
- Server-side rendering
- Smaller bundle size
- Reduced client-side computation
- Fewer API calls
- Lower scaling requirements

---

## Dataset Parameters

The dataset includes:

- CPU execution time (ms)
- JavaScript bundle size (KB)
- API call count
- Average active server instances
- Energy coefficients
- Monthly traffic volume
- Peak traffic multiplier

All values are modeled approximations for academic demonstration purposes.

---

## Methodology

The analysis applies:

- Energy-per-request modeling
- Annualized traffic scaling
- Monte Carlo simulation (±15% uncertainty)
- Peak traffic stress testing (2.5× load)
- 95% confidence interval estimation

Outputs include:

- Annual CO₂ comparison
- Distribution box plots
- Density simulations
- Confidence interval visualization

---

## Key Findings

Under identical traffic assumptions:

Heavyweight SPA:
~8.1 million kg CO₂ annually

Lightweight SSR:
~1.87 million kg CO₂ annually

Estimated reduction:
~6.2 million kg CO₂ per year (~76% reduction)

Peak traffic analysis confirms the difference is structural rather than statistical noise.

---

## Project Structure
bbc-green-it-architecture/
│
├── dataset.json
├── server.js
├── spa-example.js
├── ssr-example.js
├── README.md


Optional additions (if included):

├── analysis/
├── figures/
├── carbon_model.py


---

## Important Note

This project is a conceptual and academic demonstration.

It does not represent official BBC systems or internal data.

All values are modeled for educational analysis within a Green IT framework.

---

## Green IT Relevance

This study highlights that:

Sustainability in digital systems begins at the architectural level.

Frontend design decisions directly affect:

- Energy consumption
- Infrastructure load
- Carbon emissions at scale

Green IT must incorporate carbon-aware software engineering practices.

---

## Author

Developed as part of a Green IT academic case study on sustainable web architecture.