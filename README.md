# HLTH-20033: Lean 4 Mathematical Model Formalization for HLTH-20033: Grand Challenges in Chronic Non-Communicable Diseases

[![Verify Lean 4](https://github.com/sntntHb/hlth-20033-chronic-ncd-grand-challenges-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20033-chronic-ncd-grand-challenges-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25475924.svg)](https://doi.org/10.5281/zenodo.25475924)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20033** (Abdallah S. Daar, Peter A. Singer, Deepa Leah Persad, et al., *"Grand challenges in chronic non-communicable diseases"*, *Nature*, Vol. 450, pp. 494–496, 2007, `doi:10.1038/450494a`).

## Main Formalized Theorems (`ChronicNCDGrandChallengesResolution.lean`)
1. `paf_exposure_reduction_theorem`: Exact Population Attributable Fraction (PAF) reduction identity and strict monotonicity under modifiable risk-factor prevalence decline.
2. `rose_population_vs_high_risk_paradox`: Exact Geoffrey Rose prevention-paradox threshold $N_H \delta_H < (N_H + N_M)\delta_P \iff N_H(\delta_H - \delta_P) < N_M \delta_P$ characterizing when population-wide upstream policies strictly outperform high-risk clinical targeting alone.
3. `joint_ncd_risk_superadditivity`: Exact multiplicative risk-factor synergy $(1+e_1)(1+e_2) - 1 - (e_1 + e_2) = e_1 e_2 > 0$, proving integrated multi-risk prevention strictly dominates siloed single-disease programs.
4. `fiscal_tax_and_oop_protection` & `global_ncd_burden_reduction`: Pigouvian consumption reduction, catastrophic out-of-pocket expenditure share reduction, and `finSum` global premature-mortality burden reduction.
5. `ncd_rose_paradox_and_synergy_witness`: Concrete verified `RatQ` witness.

## Verification
```bash
lean -o ChronicNCDGrandChallengesResolution.olean ChronicNCDGrandChallengesResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25475924`](https://doi.org/10.5281/zenodo.25475924)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25475923`](https://doi.org/10.5281/zenodo.25475923)

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
