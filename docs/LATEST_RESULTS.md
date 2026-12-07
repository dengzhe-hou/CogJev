# Seven-model results

The active website release is `seven-model-20261207`. It contains Laya, Intern-Decision-4B, Llama-3.1-8B-Instruct, Minitaur8B, Qwen3.5-4B, Decision-2.0-Nox-4B and CLM-v0.1-8B. All seven cover 24 tasks and 27 primary evaluation modes. These are retained, accepted results, not new inference for this release.

The [main score table](../results/latest/table2.csv) contains all 189 open-model primary scores and the current selected-task API and reference scores. Every open-model cell was checked at the manuscript's displayed precision against the current accepted table. The original five-model arXiv aggregate and table remain unchanged under [results/aggregate](../results/aggregate/). The current website uses [results/latest](../results/latest/). The arXiv paper and separately maintained dataset mirrors have their own release history.

## Rebuild the release

```bash
python scripts/build_latest_results.py
python scripts/build_homepage.py
```

The first command reads accepted aggregate inputs and writes current JSON and CSV files. It checks the 189 open-model and nine updated Haiku table cells against their manuscript values. It also exports the 70 existing Horizon and WCST legal-readout metrics. Neither command loads a model, obtains participant records or calls a provider. The homepage builder additionally requires the `markdown` package.

Each current row retains its original target, unit and aggregation. Accuracy is stored as a fraction even when a table prints a percentage. Positive infinite NLL remains `Infinity`. Temporal discounting remains a preference with no better direction. Bold and underlining in the main table mark the best and second-best open-model scores before rounding, including ties. They do not imply statistical significance. Gray marks scores not better than Uniform, in the open-model and API columns alike.

## December Haiku 5.5 scores

The accepted score inputs are in [primary_sources.json](../results/latest/primary_sources.json). The source fields record the original scorer and the manuscript commit. The table uses the manuscript's displayed precision. The suffix **s** marks NLL from stated JSON probabilities.

| Task mode | Score | Coverage |
| --- | ---: | --- |
| Horizon human prediction | NLL 0.390 | 6,720 choices from 6 participants |
| Horizon autonomous | 90.0% optimal choices and mean reward 56.59 | 34,720 decisions on 31 timelines |
| WCST human prediction | NLL 0.851 and 55.05% correct under human histories | 12,754 decisions from 75 participants |
| WCST autonomous | 60.3% accuracy, 1.63% perseveration error and 0.64% set-loss error | 12,754 decisions from 75 participants |
| Restless bandit | 91.2% correct choices | 730 of 800 actions across 10 runs |
| Instrumental learning | 95.1% correct choices | 913 of 960 actions across 10 runs |
| Probability coherence | MAE 18.62 percentage points | 2,460 reports |
| Multiple-cue judgment | NLL +∞ | 6,136 valid, 664 with zero observed-choice probability |
| Mouselab human prediction | NLL +∞ on valid replies | 20,356 valid out of 20,363, 4,414 with zero observed-choice probability |

Each of 145 invalid replies received one reissue. All six multiple-cue replies recovered. Mouselab has seven invalid replies after reissue. In both tasks some valid replies give zero probability to the observed human choice, so NLL without an epsilon is +∞, whatever score the seven invalid Mouselab replies receive. The main table prints both cells as +∞ with an asterisk, as Table 3 of the paper does. The [evaluation record](../results/latest/haiku_evaluation.json) retains the reissue and validity counts.

Haiku covers 23 targets and 183,750 decision slots. The 184,714 recorded requests include separate confidence reports and outcome-linked reissues. The median request takes 3.22 seconds (P95 12.37), and the usage-priced total is USD 106.21, or USD 0.578 per 1,000 decision slots.

The [95% intervals](../results/latest/haiku_uniform_intervals.json) and [Haiku figure data](../results/latest/haiku_profiles.json) are available with the release. [figure4_rlwm_curves.csv](../results/latest/figure4_rlwm_curves.csv) holds the RLWM learning curves plotted in Figure 4 of the paper, for human participants, the seven open models, Jev and Haiku.

Horizon NLL is response-weighted. Both WCST modes use participant means. WCST NLL uses the original 1e-12 epsilon. Haiku WCST reissued eleven initial truncations once at 8,192 tokens. Two remaining interruptions in autonomous runs used 16,384 tokens for the reissue, followed by 97 decisions at 8,192.

Restless keeps the original post-step score in Table 3. The reversal comparison uses the pre-step better arm and gives each offset equal weight. Haiku scores 84.0% at offsets 0 to 4, 100% at 5 to 14, and 91.7% at 15 to 19. Restless reissued one invalid confidence response, and instrumental learning reissued four invalid choices once each at the original 4,096-token cap. The first responses were retained for all reissues.

## Readout comparisons

Horizon and WCST include legal argmax and categorical sampling for all seven open models. Horizon retains 31 timelines and 34,720 free choices per model and readout. WCST retains 75 participants and 12,754 choices. WCST accuracy, perseveration error and set-loss error use participant means. Horizon reward and optimal-choice rate retain the original free-choice means. The original five-model controls and the accepted Nox/CLM additions together supply the 70 metric rows in [readout_sources.json](../results/latest/readout_sources.json).

Sampling uses each model's own executed actions and feedback in its subsequent history. Source seeds, scoring and legal probability extraction remain unchanged. Nox and CLM's legal-argmax columns reuse the archived native choices whose equality was checked in the retained records. Nox's main native/argmax run used an A100 MIG allocation and its added sampling run used a whole A100. These results compare task performance and are not matched-hardware latency measurements.

Nox uses Decision-2.0-Nox-4B revision `ae269ecf34a0b3a89026bc1afd9c995279212fad`, with its native legal probabilities and no probability floor. CLM uses CLM-v0.1-8B revision `e939398d4556fcd9400c76fa8c5a513202f42b0a`, the official pooling path and first 2,048 tokens of each text. Nox retains the full state up to its 16,384-token context. Multiple-cue judgment retains the actual full-prefix or compact history used by each model. Model-specific readouts and protocol differences remain attached to the comparisons.

The source inputs and participant-level outputs retain their original access terms and are not included here. The community leaderboard labels these as maintainer results. External contributions continue through [the submission process](SUBMIT_RESULTS.md), with review before merge. The suite protocol identifier remains `arxiv-2611.00911`, while result releases are dated separately.
