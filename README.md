# 📊 TradeLogic

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

**Learn. Simulate. Invest Smartly.**

> 🌐 **Live Demo:** [Deploy to Streamlit Cloud](https://share.streamlit.io) | See [DEPLOYMENT.md](DEPLOYMENT.md) for deployment instructions

TradeLogic is an interactive financial learning platform that allows beginner investors to learn, simulate, and analyze trading strategies safely — before risking real money.

## 🌟 Project Overview

When I wanted to learn investing, there was no safe and interactive tool that combined learning with real data testing. That's why I created **TradeLogic**.

The app's mission is to increase youth financial literacy and reduce financial losses from emotional investing by merging theory, data, and AI-driven insights.

## ✨ Features

### 📊 Backtest
- Test trading strategies with real market data
- Multiple strategy types:
  - Moving Average Crossover
  - Momentum Strategy
  - RSI Indicator
- Interactive performance metrics:
  - Total Return
  - Sharpe Ratio
  - Maximum Drawdown
  - Number of Trades
- Visual charts with buy/sell signals
- Comparison with buy-and-hold strategy
- AI-powered parameter optimization
- Export results as CSV

### 🎓 Learn & Quiz
- Educational content on stocks and trading strategies
- Interactive quiz system with scoring
- Visual learning aids
- Progress tracking

### 🤖 AI Insights
- Personalized strategy recommendations
- Performance analysis
- Risk assessment
- Actionable trading tips

### 💬 About
- Mission and vision
- Author information
- Impact and scalability information

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone or download this repository
2. Navigate to the TradeLogic directory:
   ```bash
   cd TradeLogic
   ```

3. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit app:
   ```bash
   streamlit run tradelogic_app.py
   ```

5. The app will open in your default web browser at `http://localhost:8501`

## 📁 Project Structure

```
TradeLogic/
 ├── .github/               # GitHub templates and workflows
 │   ├── ISSUE_TEMPLATE/   # Issue templates
 │   └── pull_request_template.md
 ├── assets/                # Static assets (images, etc.)
 │   └── README.md
 ├── .gitignore            # Git ignore rules
 ├── CHANGELOG.md          # Version history
 ├── CONTRIBUTING.md       # Contribution guidelines
 ├── GITHUB_CHECKLIST.md   # GitHub upload checklist
 ├── GITHUB_SETUP.md       # GitHub setup guide
 ├── LICENSE               # MIT License
 ├── QUICKSTART.md         # Quick start guide
 ├── README.md             # Project documentation
 ├── REFERENCES.md         # Academic and industry references
 ├── requirements.txt      # Python dependencies
 └── tradelogic_app.py     # Main Streamlit application
```

## 🎯 Usage

1. **Backtest Tab**: 
   - Enter a stock ticker (e.g., AAPL, MSFT, GOOGL)
   - Select a date range
   - Choose a strategy type
   - Adjust parameters
   - Click "Run Backtest" to see results
   - Use "AI Optimize" to find optimal parameters

2. **Learn & Quiz Tab**:
   - Read educational content about stocks and strategies
   - Take the interactive quiz to test your knowledge
   - Track your progress

3. **AI Insights Tab**:
   - Get personalized recommendations after running a backtest
   - View performance analysis
   - Receive actionable trading tips

4. **About Tab**:
   - Learn about the project's mission and vision
   - Read about the author and impact

## 🛠️ Technologies Used

- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **yfinance**: Stock market data
- **Plotly**: Interactive charts and visualizations

## 📝 Notes

- This is an educational tool for learning purposes only
- Past performance does not guarantee future results
- Always do your own research before making investment decisions
- The app uses real market data but does not execute real trades

## 👤 Author

**Fatima Ergasheva**
- Education Advocate for Youth Financial Literacy
- Creator of TradeLogic

## 🌍 Vision

TradeLogic aims to empower the next generation of investors through gamified learning and real data experimentation. We envision a world where financial literacy is not a privilege but a fundamental right.

## 📚 References

For academic sources, research papers, and citations supporting the concepts and methodologies used in TradeLogic, see [REFERENCES.md](REFERENCES.md).

The references document includes:
- Academic papers on trading strategies (Moving Average, Momentum, RSI)
- Financial literacy and education research
- Backtesting methodology and performance metrics
- Technical implementation sources
- Educational resources and best practices

## 📄 License

This project is created for educational purposes.

## 🤝 Contributing

This is a prototype project. For feedback or suggestions, please reach out through the platform.

---

**Built with ❤️ for the next generation of investors**
