
import logging
from strategy.fetch_live_data import fetch_live_data
from strategy.twilio_alerts import send_whatsapp_alert

logging.basicConfig(filename='logs/intraday_strategy.log', level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

def check_open_low():
    data_915 = fetch_live_data()
    ol_stocks = {}
    for stock, values in data_915.items():
        if values['open'] == values['low']:
            ol_stocks[stock] = {'open': values['open'], 'volume_915': values['volume']}
            logging.info(f"Open == Low detected for {stock} at 9:15 AM")
    return ol_stocks

def check_volume_breakout(ol_stocks):
    data_925 = fetch_live_data()
    confirmed_signals = []
    for stock in ol_stocks:
        if stock in data_925:
            vol_925 = data_925[stock]['volume']
            vol_915 = ol_stocks[stock]['volume_915']
            if vol_925 >= 1.5 * vol_915:
                open_price = ol_stocks[stock]['open']
                close_price = data_925[stock]['close']
                profit = close_price - open_price
                confirmed_signals.append((stock, open_price, close_price, profit))
                logging.info(f"Volume breakout confirmed for {stock}: Profit = {profit}")
                send_whatsapp_alert(stock, open_price, close_price, profit)
            else:
                logging.info(f"No volume breakout for {stock}")
    return confirmed_signals

if __name__ == "__main__":
    ol_stocks = check_open_low()
    confirmed_trades = check_volume_breakout(ol_stocks)
    if confirmed_trades:
        print("Confirmed Trade Signals:")
        for signal in confirmed_trades:
            print(f"Stock: {signal[0]}, Buy: {signal[1]}, Close: {signal[2]}, Profit: {signal[3]}")
    else:
        print("No confirmed trade signals today.")
