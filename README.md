# CashFlowAI: 95% AI-Automated 21-Day Monetization System

CashFlowAI is an end-to-end multi-agent monetization platform designed to launch digital products, SaaS concepts, and marketing campaigns with 95% of the work handled autonomously by AI. The human user acts as a high-level executive (the remaining 5% of manual work) who approves generated products, designs, and copy before pushing them live, and triggers payouts to their bank account.

---

## 🚀 The 21-Day Blueprint Timeline

Our automated blueprint takes you from raw niche discovery to real bank payouts in exactly 3 weeks:

- **Days 1–5: Niche & Product Generation**
  - AI Niche Discovery crawls trends and uncovers highly profitable micro-niches.
  - Generates complete value-added playbooks, guides, or micro-SaaS blueprints.
  - Human review: Approve and finalize the monetization theme.

- **Days 6–10: Funnel & Visual Design**
  - Creative Agent crafts highly persuasive sales page HTML templates.
  - Generates beautiful promo image prompts and visual graphics mockups.
  - Integrates secure checkout redirection hooks.

- **Days 11–15: Marketing outreach & Launch Campaign**
  - Marketing Agent writes complete marketing campaigns for Twitter/X, Reddit, LinkedIn, and Email.
  - Real SMTP automated dispatcher schedules the promotional posts and email dispatches.
  - Leads start arriving; conversions and stripe charges begin.

- **Days 16–21: Scaling & Automated Payouts**
  - Systems gather metrics and scale high-performing campaigns.
  - Real payments process securely via Stripe.
  - Daily automatic payouts are swept straight from Stripe into your checking bank account.

---

## 🤖 Multi-Agent Architecture

The CashFlowAI framework relies on four specialized core agents working in sequence:

1. **Product Agent (`src/agents/product_agent.py`)**
   - Finds hot micro-niches and autogenerates complete educational guides, digital playbooks, or SaaS specs in markdown format.

2. **Creative Agent (`src/agents/creative_agent.py`)**
   - Generates fully populated, high-converting product landing page HTML loaded with premium sales copy and structured FAQs.

3. **Marketing Agent (`src/agents/marketing_agent.py`)**
   - Generates multi-platform promotional copy and coordinates actual email delivery with a custom live SMTP email dispatch tool.

4. **Operations Agent (`src/agents/operations_agent.py`)**
   - Connects live Stripe API accounts, retrieves available and pending balances, lists payout ledgers, and registers products/pricing.

---

## 🛠 Setup & Launch Instructions

To install dependencies and boot your local platform:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the executive platform dashboard
python src/main.py
```

Access the UI locally in your browser at `http://localhost:8000` to oversee, trigger, and approve your cashflow automation!
