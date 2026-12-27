# Gesture Controlled Order Entry Visualiser

A real-time order entry system controlled by hand gestures, built with Python, OpenCV and MediaPipe.

## What it does
- Uses your webcam to detect hand gestures in real time
- Pinch → go Long | Spread → go Short
- Tracks position state, entry price, unrealised P&L and realised P&L
- Pulls live Bitcoin (BTC-USD) prices from Yahoo Finance, refreshed in the background every 5 seconds
- Measures how long each frame takes to go from image to signal, and prints the average, p50, p95 and p99 when you quit

## Architecture
- `gesture.py` — MediaPipe hand tracking and gesture detection
- `orders.py` — position state machine, trade logging, live price feed
- `display.py` — P&L calculation and OpenCV overlay rendering
- `main.py` — entry point, wires all components together

## Tech Stack
Python, OpenCV, MediaPipe, yfinance

## How to run
Needs a webcam and Python 3.9 to 3.12 (the pinned MediaPipe version has no build for 3.13).

```bash
pip install -r requirements.txt
python src/main.py
```

Hold a gesture for about 15 frames to trade. Pinch opens a long or closes a short; spread opens a short or closes a long. Press `q` to quit. All trades are simulated.

## Quant relevance
The architecture mirrors a production execution system signal detection, state management, execution logging, and real-time P&L tracking are the four core components of any trading system.

## Why I built it
Wanted to connect computer vision to quant finance, the architecture underneath is basically the same as any execution system, signal comes in, state machine decides what to do, trade gets logged, pnl gets tracked. The gesture is the fun part, the system design is the actual point.
