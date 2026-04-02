def build_context(stock_df, news_text):
    summary = stock_df.describe().to_string()
    recent = stock_df.tail(5).to_string()

    return f"""
Stock Summary:
{summary}

Recent Prices:
{recent}

News:
{news_text}
"""