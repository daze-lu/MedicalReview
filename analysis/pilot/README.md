# Pilot-era analysis — superseded, do not run on v1.6 data

`main_analysis_pilot.py` was written for the five-paper pilot. It is kept only as a record of what the
pilot computed. It must not be run on the v1.6 extraction, for two reasons:

1. It selects comparisons with `baseline_type == 'best-single-agent'`, i.e. it picks the baseline by
   accuracy. Plan §7.3 forbids exactly that for the primary estimate: selecting a comparator on the
   outcome changes the estimand and imports winner's curse. In v1.6 that rule survives only as
   sensitivity spec S6, whose purpose is to measure how much it would have mattered.
2. It clusters on `arxiv_id`. The clustering unit is the STUDY, which is resolved through
   `screening/S3/study_groups.csv`; one study can have several reports with different ids.

The current engine is `analysis/main_analysis.py` with `analysis/lib/`.
