from flask import Flask, render_template    
import pandas as pd
import yfinance as yf

def get_stock_data(ticker):
    price_list=[]
    stock_info={}
    for tick in ticker:
        print(tick)
        stock = yf.Ticker(tick)
        
        data = stock.history(period="1d")
        info = stock.info

        stock_info[tick]=info.get("currentPrice")
        
        # detail_df.add(info)
       
        price_list.append(info.get("currentPrice"))
        detail_df=pd.DataFrame({'ticker':tick,'price':price_list})
       
    
    print(detail_df)

    return stock_info
    
    # return {
    #     "price": info.get("currentPrice"),
    #     "volume": info.get("volume"),
    #     "high": data["High"].iloc[-1],
    #     "low": data["Low"].iloc[-1],
    #     "price_list":price_list[0]
    # }

# print(get_stock_data(['AAPL','APLD']))

app=Flask(__name__)

@app.route("/")
def home():
    data=get_stock_data(['AAPL','APLD'])
    return render_template("index.html",data=data)

if __name__ == "__main__":
    app.run(debug=True)
