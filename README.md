# PauseBuy

**Who it is for:** young earners who buy on impulse.

**Why:** a price feels abstract. "18 days of saving" is easier to weigh.

## What it does
1. You enter a price and your monthly savings.
2. It shows the purchase in days of saving.
3. You choose: skip, wait 48 hours, or buy.

## Product tracking
- Funnel: visit, checked, decision (see `/api/funnel`)
- A/B test on the button text: "Calculate" vs "Is it worth it?"
- No names or amounts are stored, only a random ID and the step reached.

## Stack
Python, Flask, SQLite, HTML, JavaScript

## Run it
    pip install -r requirements.txt
    python app.py

Open http://127.0.0.1:5000

## Limits and next steps
- SQLite data is lost when a free host restarts. Next: PostgreSQL.
- "Wait 48 hours" does not send a reminder yet.
- Too few visitors so far to draw conclusions from the A/B test.

Built with help from an AI assistant (Claude).
