# Lead Scoring Agent – 3D In-Vitro Models

This repository contains a **reproducible prototype** of a lead identification and scoring web agent
designed to help Business Development teams prioritize high-intent leads working on  
**3D in-vitro models for drug safety and therapy design**.

The focus of this demo is on **decision logic, explainability, and reproducibility**, rather than
full-scale scraping or production deployment.

---

## Overview

The agent follows a clear, explainable pipeline:

1. **Identification**  
   Accepts a structured dataset of professionals in toxicology, preclinical safety, and related domains.

2. **Enrichment**  
   Uses role seniority, scientific context, company readiness, and geographic signals.

3. **Propensity Scoring (0–100)**  
   Applies a weighted, explainable scoring model based on:
   - Role seniority (Director / Head / VP / PI)
   - Scientific intent (e.g., liver toxicity, DILI, 3D models)
   - Company readiness (biotech, funding or grant signals)
   - Location relevance (key life-science hubs)

4. **Ranking & Output**  
   Produces a ranked, filterable list of leads that can be exported for BD workflows.

---

## Features

- CSV upload  
- Explainable propensity-to-buy scoring (0–100)  
- Score breakdown for transparency  
- Minimum probability score filtering  
- Free-text search  
- Ranked lead dashboard  
- Exportable CSV output  
- Configurable weights and signals via `config.json`  

---

## Project Structure

```text
lead-scoring-agent/
├── app.py              # Streamlit application
├── config.json         # Configurable scoring weights & keywords
├── requirements.txt    # Python dependencies
└── README.md
