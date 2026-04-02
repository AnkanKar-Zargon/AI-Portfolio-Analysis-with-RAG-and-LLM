import numpy as np

def evaluate_output(text, stock_df):
    text = text.lower()

    # prediction
    if "buy" in text or "bullish" in text:
        pred = 1
    elif "sell" in text or "bearish" in text:
        pred = -1
    else:
        pred = 0

    returns = stock_df['Close'].pct_change().dropna()

    future_return = float(returns.tail(5).mean())

    if future_return > 0.002:
        actual = 1
    elif future_return < -0.002:
        actual = -1
    else:
        actual = 0

    direction_error = abs(pred - actual)

    # baseline
    past_return = float(returns.head(5).mean())
    baseline = 1 if past_return > 0 else -1
    baseline_error = abs(baseline - actual)

    return {
        "pred": pred,
        "actual": actual,
        "future_return": future_return,
        "direction_error": direction_error,
        "baseline_error": baseline_error,
        "rag_improvement": baseline_error - direction_error,
        "volatility": float(returns.std())
    }