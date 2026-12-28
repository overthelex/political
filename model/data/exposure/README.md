# AI exposure by occupation

`occ_level.csv` is from https://github.com/openai/GPTs-are-GPTs (MIT licence, see `LICENSE`), the data for Eloundou, Manning, Mishkin and Rock, "GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models" (2023).

923 O*NET-SOC occupations. Columns `*_alpha`, `*_beta`, `*_gamma` are the share of an occupation's tasks exposed to language models under three definitions (direct use only; direct plus half of tool-assisted; direct plus all tool-assisted), rated by GPT-4 (`dv_`) and by people (`human_`).

Exposure is not job loss. The model turns exposure into displacement only through the scenario parameters in `assumptions.toml`.
