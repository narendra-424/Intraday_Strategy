
import schedule
import time
from strategy.strategy_runner import check_open_low, check_volume_breakout

def run_strategy():
    ol_stocks = check_open_low()
    schedule.every().day.at("09:25").do(lambda: check_volume_breakout(ol_stocks))

schedule.every().day.at("09:15").do(run_strategy)

while True:
    schedule.run_pending()
    time.sleep(1)
