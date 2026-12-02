import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from io import BytesIO
import base64

def holdings_summary(transactions):
    rows = list(transactions.values("symbol", "side", "quantity", "price"))
    if not rows:
        return [], 0.0
    df = pd.DataFrame(rows)
    df["quantity"] = pd.to_numeric(df["quantity"])
    df["price"] = pd.to_numeric(df["price"])
    df["signed_qty"] = np.where(df["side"] == "BUY", df["quantity"], -df["quantity"])
    result = []
    for symbol, group in df.groupby("symbol"):
        net_qty = float(group["signed_qty"].sum())
        buy_qty = float(group.loc[group.side == "BUY", "quantity"].sum())
        buy_value = float((group.loc[group.side == "BUY", "quantity"] * group.loc[group.side == "BUY", "price"]).sum())
        avg_cost = buy_value / buy_qty if buy_qty else 0
        result.append({"symbol": symbol, "quantity": round(net_qty, 4), "average_buy_price": round(avg_cost, 2)})
    return result, float(df.assign(value=df.quantity * df.price).query("side == 'BUY'")["value"].sum())

def allocation_chart(holdings):
    labels = [h["symbol"] for h in holdings if h["quantity"] > 0]
    values = [h["quantity"] * h["average_buy_price"] for h in holdings if h["quantity"] > 0]
    if not labels:
        return ""
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
    ax.set_title("Cost-basis allocation")
    buf = BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight")
    plt.close(fig)
    return base64.b64encode(buf.getvalue()).decode("ascii")
