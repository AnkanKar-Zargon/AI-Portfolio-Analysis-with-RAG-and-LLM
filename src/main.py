import os
from dotenv import load_dotenv

from data import get_stock_data
from news import get_news
from rag import build_context
from llm import query_llm
from evaluation import evaluate_output

load_dotenv()

STOCK_SYMBOL = "AAPL"

def main():
    print("Fetching data...")
    stock_df = get_stock_data(STOCK_SYMBOL)

    print("Fetching news...")
    news = get_news(STOCK_SYMBOL)

    print("Building context...")
    context = build_context(stock_df, news)

    print("Running LLM...")
    analysis = query_llm(context)

    print("\n=== EVALUATION ===")
    result = evaluate_output(analysis, stock_df)

    for k, v in result.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()