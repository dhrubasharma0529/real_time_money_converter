# 💱 Real-time Currency Exchange Assistant

This is a **Streamlit-based** currency exchange assistant that provides **live currency conversion rates** and currency details.  
It integrates with the **Groq LLaMA-3.3-70B model** to parse user queries and automatically call a currency exchange API tool for accurate, real-time data.

---

## 🚀 Features

- 🔄 Real-time currency conversion using [ExchangeRate.host API](https://exchangerate.host/)
- 🌍 Details of currencies supported worldwide
- 🤖 AI-powered natural language interface powered by Groq LLaMA
- 🛠 Tool calling: the assistant dynamically calls the exchange function to fetch live data
- 💻 Interactive UI built with Streamlit for easy user input and display

---

## 📂 Project Structure

```plaintext
.
├── exchange_money.py   # Main Streamlit app and LLM integration code
├── requirements.txt    # Python dependencies
├── .env                # Environment variables (API keys)
├── README.md           # Project documentation