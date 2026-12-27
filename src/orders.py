import yfinance as yf
from datetime import datetime
import threading
import time

gesture_counter = 0
last_gesture = 'none'
DEBOUNCE_FRAMES = 15
realised_pnl=0

position = 'flat'
trade_log = []
PRICE_REFRESH_SECONDS = 5
_cached_price = 0
_feed_started = False

def _price_feed():
    # runs in the background so a slow download never freezes the video
    global _cached_price
    while True:
        try:
            data = yf.Ticker("BTC-USD").history(period="1d", interval="1m")
            _cached_price = round(float(data['Close'].iloc[-1]), 2)
        except Exception:
            pass  # keep the last good price and try again
        time.sleep(PRICE_REFRESH_SECONDS)

def start_price_feed():
    global _feed_started
    if not _feed_started:
        _feed_started = True
        threading.Thread(target=_price_feed, daemon=True).start()

def get_price():
    return _cached_price

def update_position(gesture):
    global position, gesture_counter, last_gesture

    if gesture == last_gesture:
        gesture_counter += 1
    else:
        gesture_counter = 0
        last_gesture = gesture

    if gesture_counter != DEBOUNCE_FRAMES:
        return
    gesture_counter = 0

    price = get_price()
    if price == 0:
        return  # no price yet, so don't trade

    prev_position = position

    if gesture == "pinch" and position == "flat":
        position = 'long'
    if gesture == "spread" and position == "flat":
        position = 'short'
    if gesture == "spread" and position == "long":
        position = 'flat'
    if gesture == "pinch" and position == "short":
        position = 'flat'

    if position != prev_position:
        global realised_pnl
        if prev_position == 'long':
            realised_pnl += price - trade_log[-1]['price'] if trade_log else 0
        elif prev_position == 'short':
            realised_pnl += trade_log[-1]['price'] - price if trade_log else 0

        trade_log.append({
            'time': datetime.now().strftime("%H:%M:%S"),
            'action': f"{prev_position} to {position}",
            'price': price
        })
        print(f"TRADE: {prev_position} to {position} at ${price}")

def get_position():
    return position

def get_trade_log():
    return trade_log

def get_realised_pnl():
    return round(realised_pnl, 2)

def get_entry_price():
    if trade_log:
        return trade_log[-1]['price']
    return 0
