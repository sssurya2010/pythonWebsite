from flask import Flask, render_template    
import yfinance as yf

def get_stock_data(ticker):
    stock = yf.Ticker(ticker)
    
    data = stock.history(period="1d")
    info = stock.info
    
    return {
        "price": info.get("currentPrice"),
        "volume": info.get("volume"),
        "high": data["High"].iloc[-1],
        "low": data["Low"].iloc[-1]
    }

print(get_stock_data("AAPL"))

app=Flask(__name__)

@app.route("/")
def home():
    data=get_stock_data('AAPL')
    return render_template("index.html",data=data,ticker='AAPL')

if __name__ == "__main__":
    app.run(debug=True)
