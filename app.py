import streamlit as st
import sqlite3
import yfinance as yf

# -----------------------------
# PAGE TITLE
# -----------------------------
st.title("📈 Stock Portfolio Management System")

# -----------------------------
# INPUTS
# -----------------------------
symbol = st.text_input(
    "Enter Stock Symbol",
    "TSLA"
)

qty = st.number_input(
    "Quantity",
    min_value=1,
    value=1
)

trade_type = st.selectbox(
    "Transaction Type",
    ["BUY","SELL"]
)

# -----------------------------
# DATABASE CONNECTION
# -----------------------------
conn = sqlite3.connect("stock.db")
cur = conn.cursor()

# -----------------------------
# PREDICT STOCK
# -----------------------------
if st.button("Predict Stock"):

    data = yf.download(
        symbol,
        period="1y"
    )

    price = float(
        data["Close"].values.flatten()[-1]
    )

    predicted = price * 1.02

    st.subheader("Prediction Result")
    st.write("Current Price:", price)
    st.write("Predicted Price:", predicted)

    cur.execute(
        """
        INSERT INTO Predictions
        (symbol,predicted_price)
        VALUES (?,?)
        """,
        (symbol,predicted)
    )

    conn.commit()


# -----------------------------
# ADD TO PORTFOLIO
# -----------------------------
if st.button("Add To Portfolio"):

    cur.execute(
        """
        INSERT INTO Portfolio
        (symbol,quantity)
        VALUES (?,?)
        """,
        (symbol,qty)
    )

    conn.commit()

    st.success(
        "Stock Added To Portfolio"
    )


# -----------------------------
# SAVE BUY/SELL TRANSACTION
# -----------------------------
if st.button("Save Transaction"):

    data = yf.download(
        symbol,
        period="1d"
    )

    price=float(
        data["Close"].values.flatten()[-1]
    )

    cur.execute(
        """
        INSERT INTO Transactions
        (symbol,type,quantity,price)
        VALUES (?,?,?,?)
        """,
        (
            symbol,
            trade_type,
            qty,
            price
        )
    )

    conn.commit()

    st.success(
        "Transaction Saved"
    )


# -----------------------------
# SHOW PORTFOLIO
# -----------------------------
st.subheader(
    "📂 Portfolio Records"
)

records = cur.execute(
    "SELECT * FROM Portfolio"
).fetchall()

st.table(records)


# -----------------------------
# SHOW PREDICTIONS
# -----------------------------
st.subheader(
    "🔮 Prediction History"
)

pred = cur.execute(
    "SELECT * FROM Predictions"
).fetchall()

st.table(pred)


# -----------------------------
# SHOW TRANSACTIONS
# -----------------------------
st.subheader(
    "💰 Transactions"
)

transactions = cur.execute(
    "SELECT * FROM Transactions"
).fetchall()

st.table(transactions)


conn.close()