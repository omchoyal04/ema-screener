import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="EMA Dashboard", layout="wide")
st.title("NSE EMA Dashboard – Top 100 Liquid Stocks")

st.caption("Fresh baseline | No filters | EMA % + UP / FLAT / DOWN")

# -----------------------------
# BEST 100 LIQUID NSE STOCKS
# -----------------------------
stocks = [
# --- BANKS & FINANCE ---
"RELIANCE.NS","HDFCBANK.NS","ICICIBANK.NS","SBIN.NS","AXISBANK.NS",
"KOTAKBANK.NS","INDUSINDBK.NS","IDFCFIRSTB.NS","BANKBARODA.NS","PNB.NS",
"BAJFINANCE.NS","BAJAJFINSV.NS","HDFCLIFE.NS","SBILIFE.NS","ICICIPRULI.NS",

# --- IT ---
"TCS.NS","INFY.NS","HCLTECH.NS","WIPRO.NS","TECHM.NS","LTIM.NS","MPHASIS.NS",

# --- FMCG / CONSUMER ---
"ITC.NS","HINDUNILVR.NS","NESTLEIND.NS","BRITANNIA.NS","DABUR.NS",
"MARICO.NS","COLPAL.NS","GODREJCP.NS",

# --- AUTO ---
"TATAMOTORS.NS","MARUTI.NS","M&M.NS","EICHERMOT.NS","BAJAJ-AUTO.NS",
"TVSMOTOR.NS","ASHOKLEY.NS","HEROMOTOCO.NS",

# --- METALS ---
"TATASTEEL.NS","JSWSTEEL.NS","HINDALCO.NS","VEDL.NS","SAIL.NS","NMDC.NS",

# --- ENERGY / PSU ---
"ONGC.NS","NTPC.NS","POWERGRID.NS","COALINDIA.NS","BPCL.NS","IOC.NS",
"GAIL.NS","PETRONET.NS",

# --- PHARMA ---
"SUNPHARMA.NS","DRREDDY.NS","CIPLA.NS","DIVISLAB.NS","LUPIN.NS","ALKEM.NS",

# --- INFRA / OTHERS ---
"LT.NS","ULTRACEMCO.NS","GRASIM.NS","SHREECEM.NS","ADANIENT.NS",
"ADANIPORTS.NS","DLF.NS","IRCTC.NS","BHARTIARTL.NS","TITAN.NS",

# --- CHEMICALS / MISC ---
"UPL.NS","SRF.NS","PIDILITIND.NS","AARTIIND.NS","DEEPAKNTR.NS",
"POLYCAB.NS","SIEMENS.NS","ABB.NS","HAL.NS","BEL.NS"
]

# -----------------------------
# Trend helper
# -----------------------------
def trend_label(pct):
    if pct > 2:
        return "UP"
    elif pct < -2:
        return "DOWN"
    else:
        return "FLAT"

rows = []

# -----------------------------
# Main Loop
# -----------------------------
for stock in stocks:
    try:
        # -------- DAILY --------
        df_d = yf.download(stock, period="6mo", interval="1d", progress=False)
        if df_d.empty or len(df_d) < 60:
            continue

        df_d["EMA20"] = df_d["Close"].ewm(span=20).mean()
        df_d["EMA50"] = df_d["Close"].ewm(span=50).mean()

        close = float(df_d["Close"].iloc[-1])
        ema20_d = float(df_d["EMA20"].iloc[-1])
        ema50_d = float(df_d["EMA50"].iloc[-1])

        d20_pct = (close - ema20_d) / ema20_d * 100
        d50_pct = (close - ema50_d) / ema50_d * 100

        # -------- WEEKLY --------
        df_w = yf.download(stock, period="2y", interval="1wk", progress=False)
        if df_w.empty:
            continue
        df_w["EMA20"] = df_w["Close"].ewm(span=20).mean()
        w20_pct = (close - float(df_w["EMA20"].iloc[-1])) / float(df_w["EMA20"].iloc[-1]) * 100

        # -------- MONTHLY --------
        df_m = yf.download(stock, period="5y", interval="1mo", progress=False)
        if df_m.empty:
            continue
        df_m["EMA20"] = df_m["Close"].ewm(span=20).mean()
        m20_pct = (close - float(df_m["EMA20"].iloc[-1])) / float(df_m["EMA20"].iloc[-1]) * 100

        rows.append({
            "Stock": stock.replace(".NS",""),
            "Price": round(close,2),

            "Daily EMA20 %": round(d20_pct,2),
            "Daily Trend": trend_label(d20_pct),

            "Daily EMA50 %": round(d50_pct,2),

            "Weekly EMA20 %": round(w20_pct,2),
            "Weekly Trend": trend_label(w20_pct),

            "Monthly EMA20 %": round(m20_pct,2),
            "Monthly Trend": trend_label(m20_pct),

            "Chart": f"https://www.tradingview.com/chart/?symbol=NSE:{stock.replace('.NS','')}"
        })

    except Exception:
        continue

# -----------------------------
# Display
# -----------------------------
df_out = pd.DataFrame(rows)

if df_out.empty:
    st.warning("Data load hua, par table empty hai. Refresh karke dekho.")
else:
    st.dataframe(df_out, use_container_width=True)

st.info("Dashboard mode: % dekho → trend samjho → chart pe decision lo.")