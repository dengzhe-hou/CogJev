# Tooling changelog

## 2026-12-07

The package and command follow the benchmark's rename to CogJev on 2026-11-30. The command is now `python -m cogjev`, and the package directory is `cogjev/`. `python -m s1cogbench`, `import s1cogbench` and `from s1cogbench.<module> import ...` still work through a small forwarding package, which gives the same cogjev module objects rather than copies. The old command prints one notice on stderr, and its standard output and exit codes are unchanged. Running a submodule as a script under the old name, such as `python -m s1cogbench.worker`, is not supported.

New runs record the tooling version as `cogjev_version` in `run_config.json`. `package` still reads runs that recorded `s1cogbench_version` and keeps that field as it was, and `check-submissions` accepts both.

Environment variables that started with `S1COGBENCH_` now start with `COGJEV_`. They are `COGJEV_EXTRA_PATH`, `COGJEV_EXTENSIONS`, `COGJEV_MINITAUR_MODEL_DIR`, `COGJEV_NOX_MODEL_DIR`, `COGJEV_CLM_HEAD`, `COGJEV_QWEN8B_DIR`, `COGJEV_CLM_EMB_URL`, `COGJEV_CLM_TRUNCATION_SIDE` and `COGJEV_CLM_TRUNCATION_LOG`. The former name is read when the new one is not set, and the new name wins when both are set. The short `S1_*` variables of the adapter templates keep their names.

Files downloaded from the project page start with `cogjev-`. The BibTeX key in `llms.txt` is `hou2026cogjev`, as in the README. Figure 1 on the README and the project page is exported again from the paper's current figure, so it shows the CogJev heading and the current model cards. The plan schema of the P2 decision controls is now `cogjev-p2-original-participant-partition-v1`, and no code reads it.

The name also changed in text fields of the published aggregate files. These are `source_library` in `results/aggregate/tasks.json` and `task_catalog.json`, the title and one description in `results/aggregate/result_schema.json`, and the license note in `results/aggregate/data_manifest.json`. It changed as well in the copyright line of `LICENSE`, in the reproduction notes, and in the Intern adapter's internal module name and calibration note. No result value, result row or submission changed.

`scripts/build_latest_results.py` now marks API-model cells in gray when they are not better than Uniform, as Table 3 of the paper does, and keeps bold and underlining for the open models. An API point can carry a note mark, which the leaderboard prints as a superscript after the value, and an infinite API value is stored with the status `defined_positive_infinity`. The results that use this are release `seven-model-20261207` in [LATEST_RESULTS.md](LATEST_RESULTS.md).

## 2026-11-20

`--adapter hf:<model>[@<revision>]` runs a Hugging Face causal language model through `examples/templates/hf_causal_lm_choice.py` without an adapter file, in `plan`, `doctor` and `eval`. It sets `S1_HF_MODEL` and `S1_HF_REVISION` for the workers, records the spec as `adapter_spec` in `run_config.json`, and labels the results with the model name unless `--model-label` is given. Adapter files work as before and keep the default label `user_model`. `examples/colab_lite.ipynb` uses it to run the lite targets in Colab.

`doctor` and `eval` load the config of an `hf:` model once before any worker starts. A wrong id, a gated repository without access, an offline machine or an architecture that the installed Transformers lacks now stops the run with one message, instead of failing in every worker.

The Hugging Face template's base-model path now ends the prompt with `Answer:` and puts one space before each label. Before, the trailing space of `Answer: ` merged with the label's token in byte-level BPE tokenizers such as SmolLM2's, and choice modes stopped with "A legal label changes the tokenization of the prompt". Chat models take the chat-template path, which is unchanged, and no accepted result used the base-model path. A Restless bandit confidence reply that is not a number from 0 to 1 now raises an error that shows the reply, instead of a TypeError inside the runner, which has no rule for invalid reports.

## Candidate tooling changes for 2026-11-08

This source update uses package version `0.2.0rc1`. It does not create a separate release tag.

The new `plan` command lists the original 27 modes, required adapter methods, full scored units, input paths and comparison contexts. Optional adapter inspection checks syntax and the factory signature without importing the file or loading a model. It does not validate inference outputs.

WCST autonomous sampling now executes the submitted categorical probabilities and supplies that action to the following feedback history. Previously this CLI path always executed the native choice even when sampling was requested. The existing native and human-history paths retain their choices. Sampling keeps the original participant ID and documented NumPy seed convention, with no probability floor. This fix does not rewrite archived results or repeat model inference.

Text-only adapters declaring no probability readout cannot sample their parser placeholders. This is rejected before agent creation.

Restless bandit sampling is explicitly unsupported by its retained runner and now fails before adapter import. New sampled rows use separate protocol keys where a fixed key previously did not record the rule. Plans show effective action rules, and result metadata retain both the requested and effective rule.

The documentation gives one model-integration workflow and separates the historical public aggregate from later manuscript evidence. Existing published aggregate files remain unchanged.
