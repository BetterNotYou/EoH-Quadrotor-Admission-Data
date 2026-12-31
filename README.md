# Evolving State-Dependent Weights for Successive Admissions to a Quadrotor Formation

This repository accompanies the *Automation* manuscript. It contains three weight functions selected by Evolution of Heuristics (EoH), the search outcomes, and the numerical results for the policy comparisons and ablations. The tables below link the recorded outcomes to the corresponding manuscript tables.

## Results by manuscript table

| Manuscript | File | Rows | What each row reports |
| --- | --- | ---: | --- |
| S4C, S4D | [Cross-search comparisons](results/cross_search.csv) | 48 | Changes in mean second-window disturbance Q₂ and mean peak displacement P for one EoH function, baseline and condition |
| 7B, S4B | [Paired results](results/paired_results.csv) | 16 | EoH 2024 versus one baseline under one condition, including changes in J, Q₁, Q₂ and Jᵤ, paired outcomes and the adjusted p-value for J |
| 10 | [Safety extrema](results/safety_extrema.csv) | 22 | Pass counts, minimum separation, maximum error bounds and applicable limits for one policy and condition |

**Reading the 48 comparisons.** Three EoH searches × eight baselines × two conditions yielded 48 comparisons of means. Mean Q₂ was lower for EoH in all 48, and mean P was lower in 46. Under parameter mismatch, EoH 2024 had a higher mean P than DE-Role (+3.49%) and RS-Role (+7.23%). These comparisons reuse scenarios and are descriptive.

**Paired comparisons.** In the first two files, `n_paired` counts scenarios that both policies passed within the same condition. Each `*_change_pct` value is 100 × (method mean − baseline mean) / baseline mean, computed from unrounded means and reported at manuscript precision. Negative values indicate lower means. The identifier `manual_dynamic_d` denotes Manual-Dynamic.

Wins, ties and losses refer to J from the perspective of EoH 2024. Absolute differences below 0.01 cm² count as ties. Otherwise, a lower J counts as a win. The column `J_p_holm8` reports the two-sided paired Wilcoxon signed-rank test for J with Holm adjustment across eight baselines within each condition.

**Safety extrema.** Each condition has 16 attempted scenarios per policy. The column `n_passed_both` counts geometries that the same policy passed under both conditions. The extrema cover those geometries in the branch with both admissions. Minimum separation is in metres. Upper bounds on tracking and post-deadline position errors are in cm, and the post-deadline velocity error bound is in cm/s.

## Selected functions and searches

The three independent searches used the same 16 training cases. Of the three winning functions, EoH 2024 had the median training score and was selected as the representative function.

| Search seed | Selected candidate | Training J (cm²) | Function |
| --- | ---: | ---: | --- |
| 2024 | 466 | 1.3406 | [Representative function](eoh/eoh_2024.py) |
| 2025 | 496 | 1.5526 | [Second search](eoh/eoh_2025.py) |
| 2026 | 438 | 1.3352 | [Third search](eoh/eoh_2026.py) |

Each NumPy function returns weights for position, reference acceleration and changes in reference acceleration. The [search summary](eoh/search_summary.csv) covers the three EoH searches and four fixed-weight searches (Figure 4b and Table S2A). For each search, `valid / attempted` gives the fraction of the 502 candidates that passed every training case.

## Scenario records

| File | Coverage | Passed | Unresolved plans | Execution violations |
| --- | --- | ---: | ---: | ---: |
| [Main comparison](results/comparison.csv) | 11 policies × 48 cases | 496 | 23 | 9 |
| [Component ablation](results/ablation.csv) | 5 policies × 48 cases | 224 | 16 | 0 |

Both files retain every attempted policy–case pair. They share cases and policies, so analyze them separately.

- **Splits.** `training` (TR) has 16 training cases. `geometry` (HO) has 16 nominal holdouts. `robustness` (RB) reuses the holdouts under parameter mismatch. HO and RB identifiers with the same suffix share a geometry and wind field.
- **Eligibility.** Count every outcome for pass rates. Use only `verified_valid` rows for performance means. Within a split, match the `scenario` identifiers passed by both policies for pairwise comparisons. Blank values are unavailable.
- **Metrics.** Q₁ and Q₂ measure mean-square displacement in the first and second admission windows. J is their arithmetic mean. The ablation field `Q6_cm2` measures the first entrant's second-window mean-square displacement. All four quantities use cm². P (`peak_cm`) is the larger of the two window peaks for each case. Jᵤ (`Ju_m2_s3`) is full-mission reference control effort in m²/s³.
- **Common cases.** For the ten quadratic-cost policies in Table 7A, average over the 14 nominal cases passed by all ten. Table 9 uses 15 nominal cases passed by all five ablation policies. Table S5D uses 14 geometries passed by all five under both conditions. For Table S5C, compare `eoh_position` with `eoh_2024` on the four R3 geometries in each condition.

The release supports inspection of the selected functions and analysis of recorded outcomes. The planner, simulation environment, training infrastructure and raw trajectories are outside its scope.
