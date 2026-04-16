# Trading Bot - Binance Futures Testnet

## Overview

This project is a CLI-based trading bot built in Python that allows users to place MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

The application is designed with a modular structure, proper input validation, logging, and error handling to simulate a real-world trading system.

---

## Features

* Supports BUY and SELL orders
* Supports MARKET and LIMIT order types
* Command Line Interface (CLI) for user interaction
* Enhanced CLI experience with prompts and validation
* Input validation and error handling
* Logging of order requests, responses, and errors

---

## Project Structure

trading_bot/
bot/
client.py
orders.py
validators.py
logging_config.py
cli.py
requirements.txt
README.md

---

## Setup Instructions

1. Clone or download the project

2. Install dependencies:
   pip install -r requirements.txt

---

## How to Run

Run the application using:

python cli.py

---

## Example Usage

### Market Order

* Symbol: BTCUSDT
* Side: BUY
* Type: MARKET
* Quantity: 0.001

### Limit Order

* Symbol: BTCUSDT
* Side: SELL
* Type: LIMIT
* Quantity: 0.001
* Price: 60000

---

## Sample Output

* Order ID
* Status
* Executed Quantity

---

## Logging

* Logs are stored in the file: bot.log
* Includes:

  * Order requests
  * Order responses
  * Error messages

---

## Assumptions

* The user provides valid trading symbols (e.g., BTCUSDT)
* Quantity and price values are positive numbers

---

## Note

Due to Binance Futures Testnet access limitations, order execution is simulated.

The project is designed with a modular architecture, and real API integration can be enabled by updating the client layer in `client.py`.

---

## Future Improvements

* Integration with live Binance Futures Testnet API
* Additional order types (Stop-Limit, OCO)
* Web-based UI for better usability

---
