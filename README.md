# Apriori Association Rule Learning

This project implements Association Rule Learning using the Apriori algorithm to find relationships between items in transaction datasets (Market Basket Analysis).

## Installation

We recommend using **[uv](https://github.com/astral-sh/uv)** for faster and more reliable dependency management.

### Option 1: Using uv (Recommended)

`uv` is an extremely fast Python package installer and resolver, written in Rust.

```bash
# Install dependencies
uv pip install -r requirements.txt
```

### Option 2: Using pip (Standard)

If you prefer the standard pip installer:

```bash
# Install dependencies
pip install -r requirements.txt
```

## Usage

Run the analysis scripts to generate association rules:

```bash
# Analyze Bread Basket dataset
python model_bread_basket.py

# Analyze Market Basket Optimization dataset
python model_market_basket.py
```

The results will be saved in the `results/` directory as text files.
