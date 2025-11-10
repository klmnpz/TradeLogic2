import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import io

# Page configuration
st.set_page_config(
    page_title="TradeLogic",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 1rem 2rem;
        font-size: 1.1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'quiz_score' not in st.session_state:
    st.session_state.quiz_score = 0
if 'quiz_answers' not in st.session_state:
    st.session_state.quiz_answers = {}
if 'backtest_results' not in st.session_state:
    st.session_state.backtest_results = None

# Header
st.markdown('<h1 class="main-header">📊 TradeLogic</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Learn. Simulate. Invest Smartly. Your gateway to financial literacy.</p>', unsafe_allow_html=True)

# Main tabs
tab1, tab2, tab3, tab4 = st.tabs(["📊 Backtest", "🎓 Learn & Quiz", "🤖 AI Insights", "💬 About"])

# ==================== BACKTEST TAB ====================
with tab1:
    st.header("Strategy Backtesting")
    st.markdown("Test your trading strategies with real market data. No real money at risk!")
    
    col1, col2, col3 = st.columns([2, 2, 2])
    
    with col1:
        ticker = st.text_input("Stock Ticker", value="AAPL", help="Enter a stock symbol (e.g., AAPL, MSFT, GOOGL)")
    
    with col2:
        start_date = st.date_input("Start Date", value=datetime.now() - timedelta(days=365))
    
    with col3:
        end_date = st.date_input("End Date", value=datetime.now())
    
    strategy_type = st.selectbox(
        "Strategy Type",
        ["Moving Average Crossover", "Momentum", "RSI Indicator"],
        help="Choose a trading strategy to backtest"
    )
    
    # Strategy-specific parameters
    if strategy_type == "Moving Average Crossover":
        col1, col2 = st.columns(2)
        with col1:
            short_window = st.slider("Short MA Period", 5, 50, 20)
        with col2:
            long_window = st.slider("Long MA Period", 20, 200, 50)
    
    elif strategy_type == "Momentum":
        momentum_period = st.slider("Momentum Period (days)", 5, 60, 14)
        threshold = st.slider("Momentum Threshold (%)", 1, 20, 5)
    
    elif strategy_type == "RSI Indicator":
        col1, col2 = st.columns(2)
        with col1:
            rsi_period = st.slider("RSI Period", 5, 30, 14)
        with col2:
            rsi_oversold = st.slider("Oversold Level", 10, 40, 30)
            rsi_overbought = st.slider("Overbought Level", 60, 90, 70)
    
    col1, col2 = st.columns([1, 4])
    with col1:
        run_backtest = st.button("🚀 Run Backtest", type="primary", use_container_width=True)
    with col2:
        ai_optimize = st.button("🤖 AI Optimize Parameters", use_container_width=True)
    
    if run_backtest or ai_optimize:
        try:
            with st.spinner("Fetching market data and running backtest..."):
                # Fetch data
                stock = yf.Ticker(ticker)
                df = stock.history(start=start_date, end=end_date)
                
                if df.empty:
                    st.error("No data found for this ticker. Please check the symbol and date range.")
                else:
                    # Run strategy
                    if strategy_type == "Moving Average Crossover":
                        if ai_optimize:
                            # AI optimization: test multiple combinations
                            best_return = -np.inf
                            best_params = (20, 50)
                            test_combinations = [(10, 30), (15, 40), (20, 50), (25, 60), (30, 70)]
                            
                            for short, long in test_combinations:
                                signals = calculate_ma_crossover(df, short, long)
                                results = backtest_strategy(df, signals)
                                if results['total_return'] > best_return:
                                    best_return = results['total_return']
                                    best_params = (short, long)
                            
                            short_window, long_window = best_params
                            st.success(f"🤖 AI Optimized: Short MA={short_window}, Long MA={long_window}")
                        
                        signals = calculate_ma_crossover(df, short_window, long_window)
                    
                    elif strategy_type == "Momentum":
                        signals = calculate_momentum(df, momentum_period, threshold)
                    
                    elif strategy_type == "RSI Indicator":
                        signals = calculate_rsi_strategy(df, rsi_period, rsi_oversold, rsi_overbought)
                    
                    # Backtest
                    results = backtest_strategy(df, signals)
                    st.session_state.backtest_results = results
                    
                    # Display results
                    display_backtest_results(df, signals, results, ticker, strategy_type)
                    
        except Exception as e:
            st.error(f"Error: {str(e)}. Please check your inputs and try again.")

# ==================== LEARN & QUIZ TAB ====================
with tab2:
    st.header("Financial Education Hub")
    
    learn_tab, quiz_tab = st.tabs(["📚 Learn", "✅ Quiz"])
    
    with learn_tab:
        st.subheader("What is a Stock?")
        st.markdown("""
        A **stock** represents ownership in a company. When you buy a stock, you become a shareholder, 
        which means you own a small piece of that company.
        
        ### Key Concepts:
        - **Share Price**: The current market price of one share
        - **Market Capitalization**: Total value of all shares (Price × Number of Shares)
        - **Dividends**: Periodic payments some companies make to shareholders
        - **Volatility**: How much the stock price fluctuates over time
        
        ### Why Invest in Stocks?
        - **Growth Potential**: Stocks historically outperform savings accounts over long periods
        - **Ownership**: You own part of the company and benefit from its success
        - **Diversification**: Spread risk across different companies and sectors
        """)
        
        st.markdown("---")
        
        st.subheader("How Moving Average Strategy Works")
        st.markdown("""
        The **Moving Average Crossover** strategy is one of the most popular technical analysis methods.
        
        ### How It Works:
        1. **Short-term Moving Average (SMA)**: Average price over a short period (e.g., 20 days)
        2. **Long-term Moving Average (SMA)**: Average price over a longer period (e.g., 50 days)
        3. **Buy Signal**: When short MA crosses above long MA (golden cross)
        4. **Sell Signal**: When short MA crosses below long MA (death cross)
        
        ### Why It Works:
        - Moving averages smooth out price fluctuations
        - Crossovers indicate trend changes
        - Helps avoid emotional trading decisions
        
        ### Example:
        - If 20-day average > 50-day average → **Uptrend** → Consider buying
        - If 20-day average < 50-day average → **Downtrend** → Consider selling
        """)
        
        # Placeholder for video
        st.markdown("### 📹 Educational Video")
        st.info("📺 Video placeholder: [Introduction to Stock Trading](https://www.youtube.com/watch?v=dQw4w9WgXcQ)")
    
    with quiz_tab:
        st.subheader("Test Your Knowledge")
        st.markdown("Answer these questions to test your understanding!")
        
        questions = {
            "q1": {
                "question": "What does buying a stock mean?",
                "options": ["You're lending money to the company", "You own a small piece of the company", "You're buying a product from the company", "You're investing in bonds"],
                "correct": 1
            },
            "q2": {
                "question": "In a Moving Average Crossover strategy, when do you get a BUY signal?",
                "options": ["When short MA crosses below long MA", "When short MA crosses above long MA", "When both MAs are equal", "When the stock price is at its lowest"],
                "correct": 1
            },
            "q3": {
                "question": "What is market capitalization?",
                "options": ["The number of shares available", "Total value of all company shares", "The current stock price", "The company's annual revenue"],
                "correct": 1
            },
            "q4": {
                "question": "What does RSI (Relative Strength Index) measure?",
                "options": ["Stock price trends", "Momentum and overbought/oversold conditions", "Company earnings", "Market volume"],
                "correct": 1
            },
            "q5": {
                "question": "Why is backtesting important?",
                "options": ["It guarantees future profits", "It tests strategies with historical data before risking real money", "It's required by law", "It only works for professional traders"],
                "correct": 1
            }
        }
        
        # Display questions
        user_answers = {}
        for q_id, q_data in questions.items():
            st.markdown(f"**{q_data['question']}**")
            answer = st.radio(
                "",
                q_data['options'],
                key=q_id,
                index=st.session_state.quiz_answers.get(q_id, None)
            )
            user_answers[q_id] = q_data['options'].index(answer)
            st.session_state.quiz_answers[q_id] = q_data['options'].index(answer)
            st.markdown("---")
        
        if st.button("📊 Submit Quiz", type="primary"):
            score = 0
            total = len(questions)
            
            for q_id, q_data in questions.items():
                if user_answers[q_id] == q_data['correct']:
                    score += 1
            
            st.session_state.quiz_score = score
            
            # Display results
            percentage = (score / total) * 100
            st.success(f"🎉 Quiz Complete! You scored {score}/{total} ({percentage:.0f}%)")
            
            if percentage == 100:
                st.balloons()
                st.success("🌟 Perfect score! You're a financial literacy champion!")
            elif percentage >= 80:
                st.success("👍 Great job! You have a solid understanding!")
            elif percentage >= 60:
                st.info("📚 Good effort! Review the material and try again.")
            else:
                st.warning("💪 Keep learning! Review the educational content and retake the quiz.")
        
        # Display current score if available
        if st.session_state.quiz_score > 0:
            st.metric("Your Best Score", f"{st.session_state.quiz_score}/{len(questions)}")

# ==================== AI INSIGHTS TAB ====================
with tab3:
    st.header("AI-Powered Trading Insights")
    st.markdown("Get intelligent recommendations based on your backtest results and market analysis.")
    
    if st.session_state.backtest_results is None:
        st.info("💡 Run a backtest first to get personalized AI insights!")
        
        # General tips
        st.subheader("💡 General Trading Tips")
        tips = [
            "Remember: consistent learning beats quick profits.",
            "Diversification reduces risk - don't put all eggs in one basket.",
            "Emotional investing leads to losses - stick to your strategy.",
            "Past performance doesn't guarantee future results - always do your research.",
            "Start with paper trading before investing real money.",
            "Understand the company fundamentals, not just technical indicators.",
            "Set stop-loss orders to limit potential losses.",
            "Invest for the long term - time in the market beats timing the market."
        ]
        
        for tip in tips:
            st.markdown(f"• {tip}")
    else:
        results = st.session_state.backtest_results
        
        # Analyze results and provide insights
        st.subheader("📊 Analysis of Your Last Backtest")
        
        # Strategy recommendation
        if results['total_return'] > 0.1:
            st.success("✅ Your strategy showed positive returns! Consider this approach for similar market conditions.")
        elif results['total_return'] > 0:
            st.info("⚠️ Your strategy had modest returns. Consider optimizing parameters or trying a different strategy.")
        else:
            st.warning("🔴 Your strategy showed negative returns. Review your approach and consider alternative strategies.")
        
        # Specific recommendations
        st.subheader("🤖 AI Recommendations")
        
        if results['sharpe_ratio'] < 0.5:
            st.markdown("**Risk-Adjusted Performance**: Your Sharpe ratio is low. Consider strategies with better risk-adjusted returns.")
        
        if results['max_drawdown'] > 0.3:
            st.markdown("**Drawdown Alert**: High maximum drawdown detected. Consider adding stop-loss mechanisms.")
        
        if results['num_trades'] < 5:
            st.markdown("**Trading Frequency**: Low number of trades. Your strategy might be too conservative. Consider adjusting parameters.")
        elif results['num_trades'] > 50:
            st.markdown("**Trading Frequency**: High number of trades detected. Consider transaction costs - they can eat into profits.")
        
        # Strategy suggestions
        st.subheader("💡 Suggested Next Steps")
        suggestions = [
            "Try different date ranges to test strategy robustness across market cycles",
            "Compare multiple strategies side-by-side to find the best fit",
            "Consider combining multiple indicators for stronger signals",
            "Backtest on different stocks to ensure strategy works across sectors",
            "Review your risk tolerance and adjust position sizing accordingly"
        ]
        
        for suggestion in suggestions:
            st.markdown(f"• {suggestion}")
        
        # Motivational message
        st.markdown("---")
        st.info("💪 **Remember**: Every professional investor started as a beginner. Keep learning, keep testing, and stay disciplined!")

# ==================== ABOUT TAB ====================
with tab4:
    st.header("About TradeLogic")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.image("https://via.placeholder.com/300x300/1f77b4/ffffff?text=FE", width=200)
        st.markdown("### Fatima Ergasheva")
        st.markdown("*Education Advocate for Youth Financial Literacy*")
    
    with col2:
        st.markdown("""
        ### Our Story
        
        When I wanted to learn investing, there was no safe and interactive tool that combined 
        learning with real data testing. That's why I created **TradeLogic**.
        
        ### Our Mission
        
        TradeLogic aims to empower the next generation of investors through gamified learning 
        and real data experimentation. We believe that financial literacy is a fundamental skill 
        that should be accessible to everyone, regardless of their background or experience level.
        
        ### Our Impact
        
        - **Education First**: We combine theory with hands-on practice
        - **Risk-Free Learning**: Test strategies without risking real money
        - **AI-Powered Insights**: Get intelligent recommendations to improve your strategies
        - **Global Accessibility**: Available to learners worldwide, 24/7
        
        ### Vision
        
        To become the leading platform for financial education, helping millions of young people 
        worldwide develop the skills and confidence to make informed investment decisions. We envision 
        a world where financial literacy is not a privilege but a fundamental right.
        
        ### Global Scalability
        
        TradeLogic is designed to scale globally:
        - Multi-language support (coming soon)
        - Support for international markets and currencies
        - Mobile-responsive design for accessibility
        - Community features for peer learning
        
        ### Contact & Support
        
        For questions, feedback, or partnership inquiries, please reach out through our platform.
        
        ---
        
        **Built with ❤️ for the next generation of investors**
        """)

# ==================== HELPER FUNCTIONS ====================

def calculate_ma_crossover(df, short_window, long_window):
    """Calculate moving average crossover signals"""
    df = df.copy()
    df['Short_MA'] = df['Close'].rolling(window=short_window).mean()
    df['Long_MA'] = df['Close'].rolling(window=long_window).mean()
    
    df['Signal'] = 0
    df['Signal'][short_window:] = np.where(
        df['Short_MA'][short_window:] > df['Long_MA'][short_window:], 1, 0
    )
    df['Position'] = df['Signal'].diff()
    
    return df

def calculate_momentum(df, period, threshold):
    """Calculate momentum strategy signals"""
    df = df.copy()
    df['Momentum'] = df['Close'].pct_change(period) * 100
    
    df['Signal'] = 0
    df['Signal'] = np.where(df['Momentum'] > threshold, 1, 0)
    df['Position'] = df['Signal'].diff()
    
    return df

def calculate_rsi_strategy(df, period, oversold, overbought):
    """Calculate RSI strategy signals (long-only)"""
    df = df.copy()
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    
    # Avoid division by zero
    rs = gain / loss.replace(0, np.nan)
    df['RSI'] = 100 - (100 / (1 + rs))
    df['RSI'] = df['RSI'].fillna(50)  # Neutral RSI when no price movement
    
    # Long-only strategy: buy when oversold, sell when overbought
    df['Signal'] = 0
    df.loc[df['RSI'] < oversold, 'Signal'] = 1  # Buy when oversold
    df.loc[df['RSI'] > overbought, 'Signal'] = 0  # Sell when overbought
    df['Position'] = df['Signal'].diff()
    
    return df

def backtest_strategy(df, signals):
    """Backtest a trading strategy"""
    df = df.copy()
    df['Returns'] = df['Close'].pct_change()
    df['Strategy_Returns'] = df['Signal'].shift(1) * df['Returns']
    df['Cumulative_Returns'] = (1 + df['Strategy_Returns']).cumprod()
    df['Cumulative_BuyHold'] = (1 + df['Returns']).cumprod()
    
    # Calculate metrics
    total_return = df['Cumulative_Returns'].iloc[-1] - 1
    buy_hold_return = df['Cumulative_BuyHold'].iloc[-1] - 1
    
    # Sharpe ratio (annualized)
    if df['Strategy_Returns'].std() != 0:
        sharpe_ratio = (df['Strategy_Returns'].mean() / df['Strategy_Returns'].std()) * np.sqrt(252)
    else:
        sharpe_ratio = 0
    
    # Max drawdown
    cumulative = df['Cumulative_Returns']
    running_max = cumulative.expanding().max()
    drawdown = (cumulative - running_max) / running_max
    max_drawdown = drawdown.min()
    
    # Number of trades
    num_trades = abs(df['Position']).sum() / 2
    
    return {
        'total_return': total_return,
        'buy_hold_return': buy_hold_return,
        'sharpe_ratio': sharpe_ratio,
        'max_drawdown': max_drawdown,
        'num_trades': num_trades,
        'df': df
    }

def display_backtest_results(df, signals, results, ticker, strategy_type="Moving Average Crossover"):
    """Display backtest results with charts and metrics"""
    st.markdown("---")
    st.subheader("📊 Backtest Results")
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Return", f"{results['total_return']*100:.2f}%")
    
    with col2:
        st.metric("Buy & Hold Return", f"{results['buy_hold_return']*100:.2f}%")
    
    with col3:
        st.metric("Sharpe Ratio", f"{results['sharpe_ratio']:.2f}")
    
    with col4:
        st.metric("Max Drawdown", f"{results['max_drawdown']*100:.2f}%")
    
    st.metric("Number of Trades", f"{results['num_trades']:.0f}")
    
    # Determine number of rows based on strategy
    has_rsi = 'RSI' in signals.columns
    num_rows = 3 if has_rsi else 2
    
    # Charts
    if has_rsi:
        fig = make_subplots(
            rows=3, cols=1,
            shared_xaxes=True,
            vertical_spacing=0.08,
            subplot_titles=('Price with Buy/Sell Signals', 'RSI Indicator', 'Cumulative Returns Comparison'),
            row_heights=[0.4, 0.3, 0.3]
        )
    else:
        fig = make_subplots(
            rows=2, cols=1,
            shared_xaxes=True,
            vertical_spacing=0.1,
            subplot_titles=('Price with Buy/Sell Signals', 'Cumulative Returns Comparison'),
            row_heights=[0.6, 0.4]
        )
    
    # Price chart with signals
    fig.add_trace(
        go.Scatter(x=df.index, y=df['Close'], name='Price', line=dict(color='blue')),
        row=1, col=1
    )
    
    if 'Short_MA' in signals.columns:
        fig.add_trace(
            go.Scatter(x=signals.index, y=signals['Short_MA'], name='Short MA', line=dict(color='orange')),
            row=1, col=1
        )
        fig.add_trace(
            go.Scatter(x=signals.index, y=signals['Long_MA'], name='Long MA', line=dict(color='red')),
            row=1, col=1
        )
    
    if has_rsi:
        # RSI chart
        fig.add_trace(
            go.Scatter(x=signals.index, y=signals['RSI'], name='RSI', line=dict(color='purple')),
            row=2, col=1
        )
        fig.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="Overbought (70)", row=2, col=1)
        fig.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="Oversold (30)", row=2, col=1)
        fig.update_yaxes(title_text="RSI", range=[0, 100], row=2, col=1)
    
    # Buy signals
    buy_signals = df[df['Position'] == 1]
    if not buy_signals.empty:
        fig.add_trace(
            go.Scatter(x=buy_signals.index, y=buy_signals['Close'], 
                      mode='markers', name='Buy', marker=dict(symbol='triangle-up', size=10, color='green')),
            row=1, col=1
        )
    
    # Sell signals
    sell_signals = df[df['Position'] == -1]
    if not sell_signals.empty:
        fig.add_trace(
            go.Scatter(x=sell_signals.index, y=sell_signals['Close'],
                      mode='markers', name='Sell', marker=dict(symbol='triangle-down', size=10, color='red')),
            row=1, col=1
        )
    
    # Cumulative returns
    returns_row = 3 if has_rsi else 2
    fig.add_trace(
        go.Scatter(x=df.index, y=df['Cumulative_Returns'], name='Strategy', line=dict(color='green')),
        row=returns_row, col=1
    )
    fig.add_trace(
        go.Scatter(x=df.index, y=df['Cumulative_BuyHold'], name='Buy & Hold', line=dict(color='gray', dash='dash')),
        row=returns_row, col=1
    )
    
    chart_height = 900 if has_rsi else 700
    fig.update_layout(height=chart_height, showlegend=True, title_text=f"{ticker} Backtest Analysis - {strategy_type}")
    fig.update_xaxes(title_text="Date", row=returns_row, col=1)
    fig.update_yaxes(title_text="Price ($)", row=1, col=1)
    fig.update_yaxes(title_text="Cumulative Returns", row=returns_row, col=1)
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Download button
    results_df = pd.DataFrame({
        'Date': df.index,
        'Price': df['Close'],
        'Strategy_Returns': df['Strategy_Returns'],
        'Cumulative_Returns': df['Cumulative_Returns'],
        'Buy_Hold_Returns': df['Cumulative_BuyHold']
    })
    
    csv = results_df.to_csv(index=False)
    st.download_button(
        label="📥 Download Results as CSV",
        data=csv,
        file_name=f"{ticker}_backtest_results.csv",
        mime="text/csv"
    )