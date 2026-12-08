# SMART WEALTH MANAGEMENT: MASTER SYSTEM CREDENTIALS & RBAC ACCESS GUIDE
**Institutional Multi-Client AI Wealth Advisory Platform • Capstone Project 2 (CP2)**

---

### Candidate & Academic Details
- **Candidate Name:** Mr. Shubham Dinkar Patil
- **Program:** Post Graduate Program in Data Science & Artificial Intelligence (PGA 45 WD)
- **Institution:** Imarticus Learning | **Guide:** Ms. Jagruti Pawshe
- **Project Title:** Smart Wealth Management — Multi-Client Asset & Wealth Intelligence Platform
- **System Version:** Enterprise v2.4 (Dual-Perspective RBAC Architecture)
- **Application URL:** [http://localhost:8501](http://localhost:8501)

---

## 1. Master System Credentials Quick Reference

| # | Persona & Name | Username | Password | Access Role | Supervised AUM / Financial Focus |
| :-: | :--- | :---: | :---: | :---: | :--- |
| **1** | **👑 Senior Wealth Advisor (CIO Desk)** | `admin` *(or `advisor`)* | `password123` *(or `admin`)* | **`ADMIN`** | **₹4.38 Crore Consolidated Firm AUM**<br>• Access to **Firm AUM Desk**<br>• Live User Activity & Surveillance Audit Log<br>• Cross-Client Capital Allocation Diagnostics<br>• Dispatch Fiduciary Directives to any client |
| **2** | **👤 Rahul Sharma (Private Wealth Client)** | `rahul` | `password123` | **`CLIENT`** | **Liquid-Heavy Conservative Wealth**<br>• Net Worth: **₹1.26 Crore**<br>• Liquid Cash: **₹32.10 Lakhs** (13.7 mos runway)<br>• Career Savings Rate: **37.41%**<br>• Equities: 10-holding diversified basket (+41.3%)<br>• Liabilities: ₹0 debt (Renting in Pune) |
| **3** | **👨‍👩‍👧 Amit Kulkarni (Private Wealth Client)** | `amit` | `password123` | **`CLIENT`** | **Levered Real Asset & High-Alpha Wealth**<br>• Net Worth: **₹1.23 Crore**<br>• Real Estate: **₹1.64 Cr Wakad 2BHK** (₹79.62L Equity)<br>• Debt Book: **₹84.46L Outstanding SBI Loan**<br>• Career Savings Rate: **50.84%**<br>• Equities: 6 Multibaggers (+194.25% gain) |
| **4** | **🌱 Self-Service Registered Client** | *Dynamic* *(e.g. `priya`)* | *User chosen* *(e.g. `priya123`)* | **`CLIENT`** | **Custom Onboarded User Profile**<br>• Created via `📝 Register New Client Profile` tab<br>• Isolated ledger and statement upload channel<br>• Monitored live by Admin in Surveillance Log |

> ⚡ **Viva & Presentation Shortcut:** The login screen provides **1-Click Instant Demo Profile Buttons** at the very top (`👑 Senior Advisor`, `👤 Rahul Sharma`, `👨‍👩‍👧 Amit Kulkarni`). You can click any button to authenticate immediately without manual typing!

---

## 2. In-Depth Persona Profiles & Access Permissions

### 2.1 👑 Senior Wealth Advisor / Institutional CIO Desk (`ADMIN`)
- **Primary Function:** Comprehensive supervisory surveillance across all client portfolios under advisory.
- **Dedicated Landing Page:** **🏛️ Institutional Wealth Supervisory Command Desk (Firm AUM Desk)**.
- **Key Capabilities & Sections:**
  1. **Consolidated Firm KPI Banner:** Tracks ₹4.38 Cr in aggregate AUM, ₹3.98 Cr client net worth, and ₹1.88 Cr monitored debt books across 234 months of longitudinal financial history.
  2. **👥 Managed Client Roster:** Executive comparison cards for Rahul Sharma and Amit Kulkarni. Allows clicking **"🔍 Impersonate & Audit"** to enter any client's cockpit with supervisory controls active.
  3. **📊 Cross-Client Capital Allocation Chart:** Grouped bar chart comparing liquid cash buffers, direct equities, mutual funds, retirement EPF/PPF, real estate equity, and debt across clients.
  4. **✍️ Fiduciary Directives Dispatcher:** Operational command center to issue binding allocation recommendations (e.g. *"Trim ₹15L from Persistent Systems to prepay home loan principal"*) with immediate amber-alert propagation into the client's overview dashboard.
  5. **🕵️ Live User Activity & Ingestion Surveillance Audit Log:**
     - **Registered Accounts Directory:** Real-time directory of all registered accounts (User ID, Name, City, Profession, Monthly Inflow, Risk Profile).
     - **Live Activity Audit Stream:** Chronological event stream tracking logins, bank statement CSV uploads (filename and row count), manual ledger additions, and copilot interactions.

---

### 2.2 👤 Rahul Sharma — Liquid Conservative Wealth Client (`CLIENT`)
- **Profile:** 34 yrs, Senior IT Professional, Single / Independent, Pune, Maharashtra.
- **Financial Architecture:**
  - **Gross Lifetime Inflow:** ₹1.46 Crore across 117 months (starting at ₹72,301/mo, growing to ₹1,65,193/mo).
  - **Net Accumulated Savings:** ₹54.55 Lakhs (**37.41% career savings rate**).
  - **Liquid Bank Reserves:** **₹32,10,533** across HDFC and SBI (providing **13.7 months** of living runway).
  - **10-Holding Multi-Cap Portfolio:** Invested ₹29.96L ➔ Current Value ₹57.95L (+41.3% return) in Reliance, TCS, HDFC Bank, Infosys, and Index Funds.
  - **Real Estate & Debt:** ₹0 debt (Renting in Pune at ₹24,000/mo).
- **Core Diagnostic Flag:** 🟡 **Idle Cash Drag** — Hoarding ₹32.10L in savings accounts earning ~3.5% vs. inflation, creating ~₹2.54L/yr in lost compounding.
- **Copilot Grounding:** When logged in as Rahul, the Copilot references his ₹32.10L liquid cushion, 13.7-month runway, and 10-stock portfolio.

---

### 2.3 👨‍👩‍👧 Amit Kulkarni — Real Asset & Multibagger Alpha Client (`CLIENT`)
- **Profile:** 35 yrs, Lead Software Architect, Married (1 child born 2021), Wakad, Pune, Maharashtra.
- **Financial Architecture:**
  - **Gross Lifetime Inflow:** ₹1.74 Crore across 117 months (starting at ₹61,067/mo, growing to ₹1,93,079/mo).
  - **Net Accumulated Savings:** ₹88.33 Lakhs (**50.84% career savings rate**).
  - **Liquid Bank Reserves:** **₹10,49,507** (providing **5.2 months** of emergency runway).
  - **Real Estate Asset:** 2BHK flat in Wakad, Pune (Purchased Jan 2024 for ₹1.00 Cr; current valuation: **₹1.64 Crore**).
  - **Mortgage Debt:** ₹95.0L original loan; current outstanding principal: **₹84,46,001** (8.5% SBI Home Loan, ₹84,000/mo EMI).
  - **Net Home Equity Created:** **₹79,61,528** (Forced wealth accumulation via principal amortization and property appreciation).
  - **6-Holding Concentrated Alpha Stock Portfolio:** Invested ₹5.74L ➔ Current Value ₹16.88L (**+194.25% Gain**):
    * **Persistent Systems (`PERSISTENT.NS`):** Invested ₹92.8K ➔ ₹6.76L (**+628.1% Multibagger**, 40.0% of stock book).
    * **Deepak Nitrite (`DEEPAKNTR.NS`):** Invested ₹63.1K ➔ ₹1.73L (+173.9% Gain).
    * **Balrampur Chini (`BALRAMCHIN.NS`):** Invested ₹58.1K ➔ ₹1.47L (+153.0% Gain).
    * **Reliance Industries (`RELIANCE.NS`):** Invested ₹1.37L ➔ ₹2.78L (+103.3% Gain).
    * **Voltas Ltd (`VOLTAS.NS`):** Invested ₹69.6K ➔ ₹1.38L (+98.6% Gain).
    * **HDFC Bank (`HDFCBANK.NS`):** Invested ₹1.53L ➔ ₹2.76L (+80.1% Gain).
  - **Retirement Assets:** ₹15.35 Lakhs in EPF / PPF.
- **Core Diagnostic Flag:** 🔴 **Single-Stock Tech Concentration** (Persistent Systems represents 40.0% of equity) & **High DTI** (35.0% on ₹84,000/mo EMI).
- **Copilot Grounding:** When logged in as Amit, the Copilot analyzes home loan prepayment vs. SIP compounding, Persistent Systems risk, and Wakad property equity.

---

## 3. New User Self-Service Registration Workflow

Any examiner or external evaluator can test onboarding a brand-new user without touching code:

1. Open **[http://localhost:8501](http://localhost:8501)**.
2. If already logged in, click **"🚪 Sign Out / Switch Account"** in the sidebar.
3. On the login screen, select **"📝 Register New Client Profile"**.
4. Fill in the onboarding form:
   - **Full Name:** e.g., `Priya Desai`
   - **Username:** e.g., `priya`
   - **Password:** e.g., `priya123`
   - **Email:** e.g., `priya.desai@enterprisetech.com`
   - **City & State:** `Pune, Maharashtra`
   - **Profession:** `VP of Product Engineering`
   - **Est. Monthly Inflow:** `₹2,50,000`
   - **Risk Tolerance:** `Moderate Growth`
5. Click **"🚀 Create Account & Launch Wealth Portal"**.
6. **Result:**
   - Account is persisted in `data/users.json`.
   - The user session initializes with an isolated client context.
   - An audit event is logged in `data/user_activity_log.json`.
   - Logging in as `admin` will immediately show the new user in the **Registered Accounts Directory**!

---

## 4. Statement CSV Upload & Cross-Page Analytics Pipeline

Once a client logs in (existing or new), they can upload their real-world financial records:

### 4.1 Where to Upload:
- Navigate to **Page 2: Personal Expenses & Budget** in the sidebar.
- Expand the section: `📥 Data Entry: Upload Bank / UPI Statement CSV or Add Manual Transaction`.

### 4.2 Supported File Formats:
- Standard Bank & UPI statement exports (`.csv`) from **HDFC Bank, SBI, ICICI Bank, Axis Bank, Google Pay, PhonePe, and Paytm**.

### 4.3 Automated Processing Pipeline:
1. **Header Auto-Detection:** Automatically maps columns (`Date`, `Description`/`Narration`, `Debit`, `Credit`, `Balance`).
2. **ML Classification (`predict_transaction_category`):** Uses a trained **TF-IDF + Logistic Regression** model to classify each transaction:
   - *"SWIGGY BANGALORE"* ➔ `Food & Dining` (94% confidence)
   - *"HDFC HOME LOAN EMI"* ➔ `Debt Service / EMI` (99% confidence)
   - *"ZERODHA BROKING SIP"* ➔ `Investment / SIP` (98% confidence)
   - *"SALARY CREDIT"* ➔ `Income / Salary Inflow` (100% confidence)
3. **Dynamic Metric Aggregation:** Computes gross monthly inflows, fixed needs, discretionary wants, savings rate, and emergency runway.
4. **Activity Surveillance Logging:** The upload event (e.g. `Uploaded HDFC_Sep2026.csv (142 transactions)`) is logged in the Admin surveillance stream.

### 4.4 How Uploaded Data Directly Drives All 5 Core Pages:
- **Page 1 (Overview Dashboard):** Updates Net Worth tile, 3-Second Traffic Lights (Runway, Savings Rate, DTI), and cash waterfall.
- **Page 2 (Personal Expenses):** Renders the Cash Flow Waterfall, 50/30/20 budget compliance progress gauges, and lifestyle leakage radar.
- **Page 3 (AI Financial Sentiment):** Evaluates whether current market sentiment (FinBERT score +0.68) justifies deploying monthly cash surplus into equities.
- **Page 4 (Portfolio Optimization):** Takes the user's investable surplus, computes the Markowitz Efficient Frontier via SLSQP, and runs historical crash simulations (2008 GFC, 2020 Covid, 2022 Tech selloff).
- **Page 5 (AI Wealth Advisor Copilot):** Dynamic prompt injection feeds the newly processed net worth, debt, and cash numbers into Copilot context.

---

## 5. How Copilot Grounds Advice Strictly in the Active User's File

The AI Wealth Advisor Copilot is strictly **fiduciary-grounded** and avoids generic advice:

```
[ Active Client Data / Uploaded File ]
                 │
                 ▼
[ llm_client.build_fiduciary_system_prompt() ]
                 │
                 ▼
"VERIFIED CLIENT FINANCIAL FACTS (Never contradict these numbers):
 - Net Worth: ₹1.26 Crore
 - Monthly Inflow: ₹1,65,193 / mo
 - Monthly Living OpEx: ₹70,736 / mo
 - Liquid Cash: ₹32,10,533 (13.7 months runway)
 - Debt / EMI: ₹0 / mo"
                 │
                 ▼
[ User Prompt: "Can I afford to buy an ₹18 Lakh electric car?" ]
                 │
                 ▼
[ Copilot Fiduciary Response (Mathematically Exact) ]
"You have ₹32.10L in liquid cash and monthly living costs of ₹70.7K.
 If you pay ₹18L in cash, your remaining buffer is ₹14.10L (19.9 months of runway,
 well above the 6-month safety threshold). However, taking an ₹14L loan adds
 ~₹29,000/mo EMI, consuming 17.5% of your income. You CAN afford it, but we
 recommend a ₹6L down payment to keep your EMI under ₹20,000/month."
```

### Strict Domain Guardrails (Out-of-Scope Protection):
If a user asks non-wealth questions (e.g., cooking recipes, coding scripts, movie reviews, medical symptoms, or Wi-Fi hacking), the Copilot intercepts the query in **< 1.1 milliseconds** and returns a clean fiduciary refusal:
> *"⚠️ I am your dedicated AI Wealth Management & Financial Advisory Copilot. I cannot assist with recipes, coding scripts, or medical advice. Please ask me questions regarding your uploaded budget, savings rate, portfolio rebalancing, or loan prepayment."*

---

## 6. Verification Checklist for Evaluator / Viva Presentation

| Step | Action | Expected Verification Result |
| :-: | :--- | :--- |
| **1** | Log in with `admin` / `password123` | Lands on **Firm AUM Desk** (₹4.38 Cr AUM). Renders client roster cards, comparative bar chart, directives dispatcher, and live user activity audit stream. |
| **2** | Switch to `rahul` / `password123` | Renders Rahul's dashboard. Shows ₹1.26 Cr Net Worth, 13.7 months runway, and 50/30/20 budget compliance. |
| **3** | Switch to `amit` / `password123` | Renders Amit's dashboard. Shows ₹1.23 Cr Net Worth, ₹79.62L Wakad home equity, and 6 multibaggers (+194% profit). |
| **4** | Test `📝 Register New Client Profile` | Register user `priya` / `priya123`. Verify account creates successfully and appears immediately in the Admin Surveillance Directory. |
| **5** | Test Copilot Grounding | In Copilot, ask *"What is my emergency runway?"* — verify it answers with the active user's exact numbers (13.7 mos for Rahul, 5.2 mos for Amit). |
| **6** | Test Guardrail Interception | In Copilot, ask *"Give me a butter chicken recipe"* — verify it returns an immediate fiduciary refusal and wealth guidance directive. |
