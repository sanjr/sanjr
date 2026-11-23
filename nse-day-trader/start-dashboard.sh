#!/bin/sh
# Starts the NSE Day Trader dashboard and opens it in your browser.
# Your files (config, paper trades) go in a "trader" folder next to this file.
cd "$(dirname "$0")" && exec python3 web/app.py --open --trader-dir "$(pwd)/trader"
