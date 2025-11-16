# Baseline model

The baseline model is the basis of our research.

## Setup

Download the dataset:

```bash
cd baseline-model
make download-movie-dataset
```

Set up your python venv (venv, conda, ...)

```bash
pip install langchain_ollama langchain_classic langchain_core numpy pandas
```

## Data prep

1. Join movies with users and their ratings
2. Filter by users with **more than 5 ratings** and only include **ratings > 3.0**
3. Select random user
   1. Get 6 latest ratings → **Latest = Target** and **Others = History**
   2. Get 19 negative samples (without history and target)
   3. Join target and negative samples to **candidate set**
4. Format history and candidate set

## LLM-Chain

1. Different model variants (qwen, deepseek, ...)
2. temperature = 0.6 and top_p = 0.9 (like in papers)
3. 3 examples provided as **few-shot-prompting**
4. sample user-inputs from data-prep
5. invoke chain and print response
