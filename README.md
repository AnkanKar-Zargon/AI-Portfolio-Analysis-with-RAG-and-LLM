# AI Portfolio Analyst (LLM + RAG + Quant Evaluation)

## Overview

This is an end-to-end system that combines **financial data, real-time news, Retrieval-Augmented Generation (RAG), and Large Language Models (LLMs)** to generate actionable investment insights.

Unlike typical LLM projects, this system includes a **quantitative evaluation layer**, benchmarking AI-driven signals against real market data.

---

## Features

### Data Ingestion

Stock price data (via `yfinance`)
Real-time financial news (via NewsAPI)

### RAG Pipeline

Combines:

  Statistical summaries of stock data
  Recent price movements
  Latest news
Feeds enriched context into LLM

### LLM Reasoning (Groq)

Generates:

  Investment Insights
  Risk Summary
  Trade Suggestions
Supports **streaming output**

### Quant Evaluation Engine

Converts LLM output → trading signals
Compares predictions with **actual market movement**
Computes:

  Direction accuracy
  Direction error
  Magnitude error

### Baseline Comparison (No RAG)

Benchmarks against naive **momentum strategy**
Measures:

   Baseline error
   RAG improvement

---

## System Architecture

```
Market Data + News
        ↓
   Context Builder (RAG)
        ↓
     LLM (Groq)
        ↓
  Investment Analysis
        ↓
 Quant Evaluation Layer
        ↓
Benchmark vs Baseline
```

---

## Evaluation Metrics

| Metric             | Description                                       |
| ------------------ | ------------------------------------------------- |
| Direction Accuracy | Whether prediction matches market movement        |
| Direction Error    | Difference between predicted and actual direction |
| Magnitude Error    | Difference in expected vs actual return           |
| Baseline Error     | Error from momentum-only model                    |
| RAG Improvement    | Performance gain from RAG + LLM                   |
| Volatility         | Risk estimate from price data                     |
| Confidence         | Signal reliability score                          |

---

## Tech Stack

***Python**
**Groq API (LLM)**
**NewsAPI**
**yfinance**
**Pandas / NumPy**

---

## Setup

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd ai-portfolio-analyst
```

### 2. Install dependencies

```bash
pip install pandas numpy requests yfinance groq
```

### 3. Add API Keys

Update in script:

```python
NEWS_API_KEY = "your_newsapi_key"
GROQ_API_KEY = "your_groq_key"
```

---

## Run

```bash
export PYTHONPATH=src
 python src/main.py
```

---

## Example Output

### LLM Analysis

Investment insights
Risk factors
Suggested trades

### Evaluation

```
Predicted Direction: 1
Actual Direction: -1
Direction Error: 2
Baseline Error (No RAG): 1
RAG Improvement: -1
Volatility: 0.0213
Confidence: Medium
```

---

## Limitations

Uses short-term proxy for future returns (not full backtest)
LLM output parsing is heuristic-based
News sentiment not deeply structured

---

## Future Improvements

Full **backtesting engine (rolling window)**
Multi-stock portfolio optimization
Factor signals (RSI, momentum, volatility)
Vector database (FAISS/Chroma) for true RAG
LLM self-evaluation / ensemble models
Dashboard 

---

## Why This Project Matters

This project goes beyond typical LLM demos by:

Integrating **AI + Quant Finance**
Performing **objective evaluation against real data**
Benchmarking against **baseline strategies**

This aligns closely with **asset management AI, quant research, and financial ML roles**.

---

## Author

Motivation: Built for AI + Quant portfolio analysis. This is just an initial base setup.
