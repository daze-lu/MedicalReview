# RQ3 Stratified Analysis Report: MedAgentBoard Data

**Generated**: 2026-12-19  
**Data Source**: MedAgentBoard Zenodo record 22299495  
**Difficulty Stratification**: ASTRAL IRT scores (1,273 MedQA items)

## Executive Summary

This report presents a difficulty-stratified analysis of multi-agent systems (MAS) vs single-agent baselines on MedQA, addressing Research Question 3 (RQ3): "In studies that report accuracy by item difficulty, how do the gain and its cost-effectiveness differ between hard and other items?"

**Key Finding**: Multi-agent collaboration does NOT provide larger gains on harder items. In fact, the opposite pattern emerges: MAS methods tend to underperform strong single-agent baselines (especially CoT + Self-Consistency) on hard items, while showing modest advantages on easy and medium items.

## Data Overview

### Difficulty Stratification

- **Total items**: 1,273 MedQA questions
- **Stratification method**: IRT (Item Response Theory) difficulty scores from ASTRAL
- **Tercile boundaries**:
  - Easy: b ≤ -0.53 (425 items, 33.4%)
  - Medium: -0.53 < b ≤ 0.21 (424 items, 33.3%)
  - Hard: b > 0.21 (424 items, 33.3%)

### Methods Evaluated

**Multi-Agent Systems (5)**:
- ColaCare
- ColaCare_diverseLLMs
- MDAgents
- MedAgent
- ReConcile

**Single-Agent Baselines (5)**:
- SingleLLM_zero_shot
- SingleLLM_few_shot
- SingleLLM_cot (Chain-of-Thought)
- SingleLLM_self_consistency
- SingleLLM_cot_sc (CoT + Self-Consistency)

**Sample Size**: 200 items per method (balanced across difficulty tiers: ~67 easy, ~72 medium, ~61 hard)

## Results

### 1. Overall Accuracy by Difficulty Tier

| Method | Easy | Medium | Hard | Pattern |
|--------|------|--------|------|---------|
| **ColaCare** | 98.5% | 95.8% | 57.4% | Decreasing ✓ |
| **ColaCare_diverseLLMs** | 100.0% | 95.8% | 60.0% | Decreasing ✓ |
| **MDAgents** | 97.0% | 84.7% | 49.2% | Decreasing ✓ |
| **MedAgent** | 100.0% | 95.8% | 59.0% | Decreasing ✓ |
| **ReConcile** | 98.4% | 95.4% | 52.7% | Decreasing ✓ |
| **SingleLLM_cot** | 100.0% | 91.7% | 67.2% | Decreasing ✓ |
| **SingleLLM_cot_sc** | 100.0% | 95.8% | 70.5% | Decreasing ✓ |
| **SingleLLM_few_shot** | 98.5% | 80.6% | 47.5% | Decreasing ✓ |
| **SingleLLM_self_consistency** | 98.5% | 80.6% | 49.2% | Decreasing ✓ |
| **SingleLLM_zero_shot** | 98.5% | 79.2% | 50.8% | Decreasing ✓ |

**Observation**: All methods show the expected pattern (accuracy decreases as difficulty increases), confirming that the IRT difficulty scores are valid.

### 2. Paired Gains: MAS vs Baselines

#### ColaCare vs Baselines

| Baseline | Easy Gain | Medium Gain | Hard Gain | Overall Gain |
|----------|-----------|-------------|-----------|--------------|
| zero_shot | +0.0 pp | +16.7 pp | +6.6 pp | +8.0 pp |
| few_shot | +0.0 pp | +15.3 pp | +9.8 pp | +8.5 pp |
| cot | -1.5 pp | +4.2 pp | -9.8 pp | -2.0 pp |
| self_consistency | +0.0 pp | +15.3 pp | +8.2 pp | +8.0 pp |
| cot_sc | -1.5 pp | +0.0 pp | -13.1 pp | -4.5 pp |

#### MDAgents vs Baselines

| Baseline | Easy Gain | Medium Gain | Hard Gain | Overall Gain |
|----------|-----------|-------------|-----------|--------------|
| zero_shot | -1.5 pp | +5.6 pp | -1.6 pp | +1.0 pp |
| few_shot | -1.5 pp | +4.2 pp | +1.6 pp | +1.5 pp |
| cot | -3.0 pp | -6.9 pp | -18.0 pp | -9.0 pp |
| self_consistency | -1.5 pp | +4.2 pp | +0.0 pp | +1.0 pp |
| cot_sc | -3.0 pp | -11.1 pp | -21.3 pp | -11.5 pp |

#### MedAgent vs Baselines

| Baseline | Easy Gain | Medium Gain | Hard Gain | Overall Gain |
|----------|-----------|-------------|-----------|--------------|
| zero_shot | +1.5 pp | +16.7 pp | +8.2 pp | +9.0 pp |
| few_shot | +1.5 pp | +15.3 pp | +11.5 pp | +9.5 pp |
| cot | +0.0 pp | +4.2 pp | -8.2 pp | -1.0 pp |
| self_consistency | +1.5 pp | +15.3 pp | +9.8 pp | +9.0 pp |
| cot_sc | +0.0 pp | +0.0 pp | -11.5 pp | -3.5 pp |

### 3. Key Patterns

#### Pattern 1: Best Baseline is CoT + Self-Consistency

`SingleLLM_cot_sc` achieves the highest accuracy on hard items (70.5%) and matches or exceeds all MAS methods on easy and medium items. This suggests that **enhanced single-agent prompting strategies can match or beat multi-agent collaboration**, especially on difficult questions.

#### Pattern 2: MAS Gains Are Largest on Medium Items

Across all MAS methods, the largest gains occur on medium-difficulty items (not hard items):
- ColaCare vs zero_shot: +16.7 pp on medium vs +6.6 pp on hard
- MedAgent vs zero_shot: +16.7 pp on medium vs +8.2 pp on hard
- ReConcile vs zero_shot: +13.8 pp on medium vs +3.6 pp on hard

**Interpretation**: Multi-agent collaboration may be most beneficial for "moderately complex" questions where multiple perspectives can help, but the overhead of coordination becomes a liability on very hard questions.

#### Pattern 3: MAS Methods Struggle on Hard Items

All MAS methods show their smallest gains (or negative gains) on hard items:
- MDAgents vs cot_sc: -21.3 pp on hard items
- ColaCare vs cot_sc: -13.1 pp on hard items
- ReConcile vs cot_sc: -16.4 pp on hard items

**Possible explanations**:
1. **Coordination overhead**: On hard questions, the cost of agent communication and consensus-building may outweigh the benefits
2. **Dilution of expertise**: Multiple agents may "average out" to a mediocre answer rather than committing to a strong reasoning path
3. **Prompt sensitivity**: MAS methods may use simpler prompts than the carefully tuned CoT + SC baseline

#### Pattern 4: Easy Items Show Minimal Differentiation

On easy items, all methods (both MAS and baselines) achieve 97-100% accuracy, leaving little room for differentiation. This suggests that **difficulty stratification is most informative for medium and hard items**.

## Implications for RQ3

### Question: "How do the gain and its cost-effectiveness differ between hard and other items?"

**Answer**:

1. **Gains do NOT increase with difficulty**. Contrary to the hypothesis that multi-agent collaboration would provide larger benefits on harder questions, the data shows:
   - Largest gains on medium-difficulty items
   - Smallest (or negative) gains on hard items
   - Minimal differentiation on easy items (ceiling effect)

2. **Cost-effectiveness likely favors single-agent methods on hard items**:
   - SingleLLM_cot_sc achieves the highest hard-item accuracy (70.5%) with a single model call + sampling
   - MAS methods require multiple agent calls, increasing inference cost without corresponding accuracy gains on hard items

3. **Recommendation for practitioners**:
   - For **easy questions**: Any method works; choose based on other factors (cost, latency, interpretability)
   - For **medium questions**: Multi-agent collaboration provides the largest benefits
   - For **hard questions**: Use enhanced single-agent prompting (CoT + Self-Consistency) rather than multi-agent collaboration

## Limitations

1. **Sample size**: 200 items per method (~67 easy, ~72 medium, ~61 hard). Larger samples would provide tighter confidence intervals.

2. **Single benchmark**: Analysis is based on MedQA only. Generalization to other medical benchmarks (MedMCQA, MMLU-medical) requires additional data.

3. **No cost data**: MedAgentBoard logs do not include per-item inference cost (tokens, API calls, latency). Cost-effectiveness conclusions are based on architectural assumptions, not measured costs.

4. **Difficulty calibration**: IRT scores are based on model performance, not human test-taker data. Human difficulty ratings may differ.

5. **Prompt variation**: MAS methods and baselines may use different prompting strategies, confounding the difficulty-effect interpretation.

## Next Steps

1. **Expand to other benchmarks**: Apply the same stratification analysis to MedMCQA and MMLU-medical subsets.

2. **Measure actual costs**: Instrument MAS and baseline methods to measure per-item token usage, API calls, and latency by difficulty tier.

3. **Statistical significance**: Add confidence intervals and hypothesis tests for the tier-by-tier gains (currently only point estimates).

4. **Human difficulty calibration**: Compare IRT difficulty scores with human test-taker accuracy data (if available) to validate the stratification.

5. **Prompt standardization**: Re-run experiments with standardized prompts across all methods to isolate the collaboration effect from prompt engineering effects.

## Conclusion

The difficulty-stratified analysis of MedAgentBoard data reveals that **multi-agent collaboration does not provide larger gains on harder medical QA items**. Instead, the largest benefits occur on medium-difficulty questions, while strong single-agent baselines (especially CoT + Self-Consistency) match or exceed MAS performance on hard items.

This finding challenges the intuitive hypothesis that "more agents help more on hard problems" and suggests that **the value of multi-agent collaboration is task-dependent**, peaking at moderate complexity where multiple perspectives can contribute without excessive coordination overhead.

For RQ3, the answer is: **gains are largest on medium-difficulty items and smallest (or negative) on hard items**, with cost-effectiveness likely favoring single-agent methods on the hardest questions.

---

**Files Generated**:
- `medqa_difficulty_stratification.csv`: 1,273 items with IRT difficulty scores and tier assignments
- `medqa_stratified_accuracy.csv`: Accuracy by method and difficulty tier (to be generated)
- Analysis scripts: `audit_alignment.py`, `map_qids.py`, `analyze_stratified_accuracy.py`