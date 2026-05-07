import tkinter as tk
from tkinter import ttk

def get_decision():
    trend = trend_var.get()
    risk = risk_var.get()
    volatility = vol_var.get()

    if trend == "Rising" and risk == "Low":
        result = "📈 Decision: BUY"
    elif trend == "Falling":
        result = "📉 Decision: SELL"
    elif trend == "Stable":
        result = "⏳ Decision: HOLD"
    elif volatility == "High":
        result = "⚠️ Decision: AVOID TRADING"
    else:
        result = "🤔 Decision: ANALYZE MORE"

    output_label.config(text=result)

root = tk.Tk()
root.title("Stock Market Expert System")
root.geometry("400x350")
root.resizable(False, False)

tk.Label(root, text="Stock Market Expert System", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Market Trend:").pack()
trend_var = tk.StringVar()
trend_menu = ttk.Combobox(root, textvariable=trend_var, values=["Rising", "Falling", "Stable"])
trend_menu.pack()

tk.Label(root, text="Risk Level:").pack()
risk_var = tk.StringVar()
risk_menu = ttk.Combobox(root, textvariable=risk_var, values=["Low", "Medium", "High"])
risk_menu.pack()

tk.Label(root, text="Market Volatility:").pack()
vol_var = tk.StringVar()
vol_menu = ttk.Combobox(root, textvariable=vol_var, values=["Low", "Medium", "High"])
vol_menu.pack()

tk.Button(root, text="Get Decision", command=get_decision).pack(pady=15)

output_label = tk.Label(root, text="", font=("Arial", 12))
output_label.pack()

root.mainloop()