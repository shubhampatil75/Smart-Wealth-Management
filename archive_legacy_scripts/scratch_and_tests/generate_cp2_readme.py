"""
Write README.md and .gitignore to D:\Imarticus Learning- PGA 45\CP2 Project\cp2\
"""

readme_content = """# Smart Wealth Management (Beginner Edition)
### Post Graduate Program in Data Science & Analytics (Imarticus Learning - PGA 45 WD)
**Capstone Project 2 (CP2)**

- **Student Name**: Mr. Shubham Dinkar Patil
- **Location**: Jogeshwari, Maharashtra
- **Project Guide**: Ms. Jagruti Pawshe
- **Domain**: FinTech & Data Analytics
- **Code Level**: Beginner / Clean & Readable Python (Pandas, Matplotlib, Scikit-Learn, Streamlit)

---

## 📌 Project Overview

This project is a beginner-friendly, clean, and transparent Smart Wealth Management system.  
It demonstrates how standard data science and machine learning techniques can be applied to personal finance and wealth management without overly complex code.

### The 4 Core Modules:
1. **Personal Expense Tracker**:
   - Ingests empirical banking transaction records (`data/personal_transactions.csv`).
   - Uses Pandas `groupby()` to calculate total income, living expenses, net savings, and savings rate.
   - Plots a simple bar chart of top spending categories.
   - Evaluates adherence to the standard 50/30/20 budget rule (50% Needs, 30% Wants, 20% Savings).
2. **Financial News Sentiment Analysis**:
   - Uses the Financial PhraseBank dataset (`data/financial_phrasebank.csv`).
   - Converts news headlines into numerical features using `TfidfVectorizer()`.
   - Trains a standard `LogisticRegression()` classifier with an 80/20 train-test split.
   - Evaluates performance with accuracy score, classification report, and confusion matrix.
   - Predicts whether new custom headlines are Positive, Negative, or Neutral.
3. **Portfolio Risk & Return Analysis**:
   - Reads historical daily closing prices for Indian bluechips (Reliance, TCS, Infosys, HDFC Bank) and SPDR Gold.
   - Calculates daily percentage returns with `pct_change()`.
   - Computes Annual Return (`mean * 252`), Annual Volatility (`std * sqrt(252)`), and Sharpe Ratio (`(Return - 6.5%) / Volatility`).
   - Compares 3 simple investment strategies: Conservative (Low Risk), Balanced (Moderate), and Aggressive (High Growth).
4. **Simple AI Financial Advisor**:
   - Takes user inputs: Monthly Income, Monthly Expenses, Current Savings, and Age.
   - Calculates recommended Emergency Buffer (6 months of living expenses).
   - Recommends an age-based asset allocation rule (`Equity % = 100 - Age`).

---

## 📂 Project Structure

```
cp2/
├── app.py                             # Clean, beginner-friendly Streamlit web application (~230 lines)
├── cp2_smart_wealth_beginner.ipynb    # Step-by-step master Jupyter Notebook with pre-rendered plots
├── requirements.txt                   # Simple package dependencies list
├── README.md                          # Project documentation (this file)
└── data/                              # Data folder
    ├── personal_transactions.csv      # Banking ledger transactions
    ├── financial_phrasebank.csv       # News sentences for sentiment model
    └── market_prices/                 # Historical daily stock and gold prices
        ├── HDFCBANK_NS.csv
        ├── INFY_NS.csv
        ├── RELIANCE_NS.csv
        ├── TCS_NS.csv
        ├── GLD.csv
        └── NSEI.csv
```

---

## 🚀 How to Run the Project

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Interactive Streamlit Web App
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

### 3. Open the Jupyter Notebook
```bash
jupyter notebook cp2_smart_wealth_beginner.ipynb
```
You can view the pre-rendered outputs or click **Kernel -> Restart & Run All** to run all cells from scratch.

---

## 🎓 Viva Questions & Simple Answers

| Question by Examiner | Simple Answer to Give |
| :--- | :--- |
| **How did you calculate the savings rate?** | `"I filtered credit transactions for paycheck income and debit transactions for living expenses, subtracted expenses from income to find net savings, and divided by total income."` |
| **Why did you use Logistic Regression for sentiment?** | `"Logistic Regression is a proven, fast, and highly interpretable linear classifier for text classification after TF-IDF vectorization. It achieved good test accuracy without overfitting."` |
| **What is the Sharpe Ratio?** | `"It measures excess return per unit of total risk. We subtract the risk-free rate (6.5% Indian government bond yield) from annual return and divide by annual volatility."` |
| **What rule sizes the emergency fund?** | `"We recommend ring-fencing 6 months of living operational expenses in safe liquid savings before deploying surplus into market assets."` |
| **What is the 100 - Age rule?** | `"It's a standard financial planning heuristic: a 28-year-old allocates 100 - 28 = 72% to equities for long-term growth and 28% to defensive debt and gold."` |
"""

gitignore_content = """__pycache__/
*.py[cod]
*$py.class
.ipynb_checkpoints
.env
venv/
"""

out_readme = r"D:\Imarticus Learning- PGA 45\CP2 Project\cp2\README.md"
out_ignore = r"D:\Imarticus Learning- PGA 45\CP2 Project\cp2\.gitignore"

with open(out_readme, "w", encoding="utf-8") as f:
    f.write(readme_content)

with open(out_ignore, "w", encoding="utf-8") as f:
    f.write(gitignore_content)

print(f"Created README.md at: {out_readme}")
print(f"Created .gitignore at: {out_ignore}")
