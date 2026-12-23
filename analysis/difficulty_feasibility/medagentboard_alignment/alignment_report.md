# MedQA Difficulty Alignment Audit Report

Generated: 2026-12-19T12:22:17.904754

## Data Sources

1. **ASTRAL IRT Scores**: medqa_external_irt_scores.csv (1273 items)
2. **MedAgentBoard Results**: Zenodo record 22299495
   - Title: MedAgentBoard's all logs and datasets and experimental results
   - Files available: True

## ID Mapping Coverage

- Matched IDs: 1273
- IRT-only IDs: 0
- Item-only IDs: 0
- Coverage: 100.0%

## Difficulty Distribution (ASTRAL IRT)

| Statistic | Value |
|-----------|-------|
| Min b_mean | -2.4026 |
| Max b_mean | 3.6686 |
| Median b_mean | -0.1990 |
| Mean b_mean | -0.0079 |

### Tercile Boundaries

- T1 (easy/medium): -0.5325
- T2 (medium/hard): 0.2110

### Difficulty Tiers

| Tier | Count | Percentage |
|------|-------|------------|
| Easy | 425 | 33.4% |
| Medium | 424 | 33.3% |
| Hard | 424 | 33.3% |

## Next Steps

1. Download MedAgentBoard per-item results from Zenodo (if available)
2. Map MedAgentBoard qids to ASTRAL item_ids
3. Join difficulty scores with per-item accuracy data
4. Calculate stratified accuracy by difficulty tier
5. Test for difficulty-moderated MAS gains (RQ3)
