# Certified Early Exit for Efficient Gradient-Boosted Clinical Models With Missed-Case Guarantees

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24922396.svg)](https://doi.org/10.5281/zenodo.24922396)

Replication package for the paper of the same title. It holds the two Colab notebooks that produced every result, the frozen pre-registration, the dataset snapshots used by every seed, all per-run results, the summary tables and the scripts that draw the paper's figures.

The study asks whether a gradient-boosted model can stop scoring a patient before the last tree while keeping a stated limit on how often the early decision differs from the full model's. An exact rule based on worst-case leaf bounds is compared with a certified rule whose stopping bands are learned from unlabeled records and certified by fixed-sequence Learn-then-Test (missed positives at most 0.1%, false alarms at most 1%, 90% confidence). It covers nine public health datasets, LightGBM, XGBoost and CatBoost, and ten seeds (270 runs).

## Layout

```
notebooks/
  certified_early_exit.ipynb   pre-registered protocol: data, training, exact and certified exit, latency, summary
  secondary_analyses.ipynb     analyses specified after the pre-registered run (Sections 2.9 and 3.8)
results/
  preregistration.json         frozen hypotheses and settings, with the configuration hash
  data/                        frozen dataset snapshots (parquet), one per dataset; outcome column "__y__"
  runs/                        one CSV per dataset, seed and library (main protocol)
  analysis/                    all_runs.csv, summary tables and hypothesis verdicts from the main notebook
  latency/                     per-patient latency (LightGBM, compiled scorer, single thread)
  latency_assets/              LightGBM models and certified band tables used for timing (seed 0)
  secondary/                   runs, timing assets and summary tables of the secondary analyses
figures/                       scripts and data for Figures 1 to 5, plus the PNGs used in the paper
requirements.txt
CITATION.cff, .zenodo.json, LICENSE
```

## What a run file contains

Each file in `results/runs/` is one dataset, seed and library (for example `cdc_diabetes__s3__lgb.csv`). It has one row per exit method and setting: the exact rule, the fixed uncertified band levels used for the trade-off curve, and the certified rule for every risk budget, calibration fraction and operating point. The main columns are:

| Column | Meaning |
|---|---|
| `method` | `exact`, `fixed` (uncertified band level) or `certified` |
| `op` | operating point: `sens90` (primary) or `youden` |
| `budget`, `alpha_fn`, `alpha_fp` | risk budget and its missed-positive and false-alarm limits |
| `cal_frac`, `n_cal`, `n_cal_pos_full` | share of the risk-calibration part used, its size, and full-model positives in it |
| `a_pos`, `a_neg` | band level chosen on the positive and negative side |
| `trees_saved`, `nodes_saved` | share of trees and of split comparisons skipped per test patient |
| `fn_flip_rate`, `fp_flip_rate` | missed-positive and false-alarm flips relative to the full model |
| `sens_full`, `sens_exit`, `spec_full`, `spec_exit` | sensitivity and specificity against the true outcome, before and after exit |
| `certified_beyond_exact` | whether certification chose a setting looser than the exact rule |

`results/analysis/all_runs.csv` stacks every run file into one table.

## Reproducing the tables without retraining

No GPU is needed. Install the requirements, set `EE_OUT` to the `results` folder and run the notebooks. Cell 2 checks the settings against `results/preregistration.json`, Cell 3 reads the snapshots in `results/data/`, and Cell 6 skips every run whose file already exists, so Cell 8 rebuilds the summary tables and hypothesis verdicts from the stored runs. Cell 7 times latency again on your own machine and overwrites `results/latency/latency.csv`, so keep a copy of that file if you want the stored timings. The secondary notebook works the same way and skips every finished run in `results/secondary/runs/`.

```bash
pip install -r requirements.txt
export EE_OUT=$(pwd)/results
jupyter nbconvert --to notebook --execute notebooks/certified_early_exit.ipynb --output executed_main.ipynb
jupyter nbconvert --to notebook --execute notebooks/secondary_analyses.ipynb --output executed_secondary.ipynb
```

## Rerunning the experiments

Open `notebooks/certified_early_exit.ipynb` in Google Colab and choose `Runtime > Run all` on the standard CPU runtime. Results go to `MyDrive/certified_early_exit/` and the run resumes after a disconnect. The full run took about 1 to 1.5 hours. Then run `notebooks/secondary_analyses.ipynb` the same way (about 30 to 45 minutes). The pre-registration is frozen on the first run with a hash of the settings, and the notebook stops if any setting changes afterwards.

Latency depends on the machine. The reported timings come from a Google Colab Intel Xeon CPU at 2.20 GHz, single thread, best of seven passes.

## Figures

Run the scripts in `figures/` from inside that folder. `traj_data.py` builds `traj.npz` from the CDC Diabetes snapshot in `results/data/` for Figure 2. Figures 3 and 4 read `figures/data/`, which was extracted from the run files, and Figure 5 uses the values in Tables 7 and 8 of the paper. The scripts use the Inter font when it is installed.

## Datasets

All datasets are public and need no registration: CDC Diabetes Health Indicators, Sepsis Survival Minimal Clinical Records (primary Norwegian cohort), SUPPORT2 and Heart Failure Clinical Records from the UCI Machine Learning Repository; Diabetes 130-US Hospitals from a public mirror of the UCI release; NHANES I from the SHAP project repository; Pima Indians Diabetes from a public mirror; and Breast Cancer Wisconsin (Diagnostic) from scikit-learn. The snapshots in `results/data/` are included so that every rerun sees identical data. Each dataset remains under the terms of its original source.

## Sepsis Survival cohort

The UCI download of Sepsis Survival Minimal Clinical Records bundles the 110,204 admissions of the primary Norwegian cohort with a 137-patient Korean validation cohort. The paper uses the primary cohort only. Those runs are named `sepsis_nor` and come from Part A of `secondary_analyses.ipynb`, which applies the main protocol unchanged. The main notebook's `sepsis` entry loads the combined download, and its files (`results/runs/sepsis__*`, `results/data/sepsis.parquet`, `results/latency_assets/sepsis.*` and the `sepsis` rows of `results/analysis/`) are kept for completeness but are not reported in the paper. The headline numbers with `sepsis_nor` in the large-dataset group are printed by Part D of the secondary notebook.

## Citation

If you use this package, please cite it together with the paper.

Innab, N.; Zia, M.A.; Ikram, A.; Mir, S.R.; Elzaghmouri, B.; Hasrat, I.R.; Naeem, M.; Ghazal, T.M. Replication Package for Certified Early Exit for Efficient Gradient-Boosted Clinical Models With Missed-Case Guarantees, Version 1.0.0; Zenodo, 2026. https://doi.org/10.5281/zenodo.24922396

Citation metadata is also in `CITATION.cff`.

## License

Code is released under the MIT License. Results files are released under CC BY 4.0. Dataset snapshots remain under the terms of their original sources.

## Maintainer

Muhammad Ahmad Zia, Department of Computer Science & IT, The University of Lahore, Pakistan · [ahmadzia.com](https://ahmadzia.com) · ORCID [0000-0002-3208-6246](https://orcid.org/0000-0002-3208-6246) · muhammad.zia@cs.uol.edu.pk
