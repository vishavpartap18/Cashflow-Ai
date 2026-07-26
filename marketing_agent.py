import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class MarketingAgent:
    """
    Marketing Agent writes promotional text for major channels (Twitter/X, Reddit, LinkedIn, Email)
    and implements SMTP-based email dispatch with a robust fallback trace mechanism.
    """
    
    def generate_campaign(self, product_title: str, niche: str) -> dict:
        """Generates multichannel marketing content for the campaign."""
        return {
            "twitter": f"🚀 Launching the '{product_title}' today! Stop wasting hours struggling with outreach in {niche}. Let AI do 95% of the heavy lifting. Get instant access here! 👇 #AI #Monetization",
            "reddit": f"Title: How I automated client generation for {niche} using lightweight AI workflows\n\nHey everyone, I wanted to share a guide on how we automated client outreach. No expensive platforms, just clean, robust scripts. Check out the '{product_title}' to copy the complete setup.",
            "linkedin": f"💼 Attention {niche}! Are you still struggling to find qualified leads consistently?\n\nToday, we're launching '{product_title}', a complete 21-day automated pipeline built to handle copy, design, and outbound promotions on autopilot. Read more below.",
            "email_subject": f"The Ultimate AI Blueprint for {niche} is Live!",
            "email_body": f"""Hello,

We are excited to share '{product_title}', a premium step-by-step blueprint designed to automate customer acquisition for {niche}.

With CashFlowAI, 95% of the work is handled by specialized AI agents:
- Sourcing high-value target accounts
- Generating hyper-personalized outreach
- Direct Stripe payment links for frictionless checkouts

Unlock full access now: https://buy.stripe.com/3cIfZj42d5WcfEx5Kv8so01

To your success,
The CashFlowAI Team"""
        }

    def send_marketing_email(self, recipient: str, subject: str, body: str) -> dict:
        """
        Attempts to send a live email via SMTP if settings are provided.
        Otherwise, falls back to generating a gorgeous simulated email dispatch trace.
        """
        host = os.getenv("SMTP_HOST")
        port = os.getenv("SMTP_PORT")
        user = os.getenv("SMTP_USER")
        password = os.getenv("SMTP_PASSWORD")
        sender = os.getenv("SMTP_SENDER", "noreply@cashflowai.local")

        # Fallback tracking info
        trace = {
            "recipient": recipient,
            "subject": subject,
            "sender": sender,
            "live_sent": False,
            "logs": []
        }

        if not all([host, port, user, password]):
            trace["logs"].append("SMTP credentials missing. Initiating sandbox simulation.")
            trace["logs"].append(f"Readying SMTP packet for {recipient}...")
            trace["logs"].append(f"Successfully simulated dispatch trace.")
            trace["logs"].append(f"Email subject: {subject}")
            trace["logs"].append(f"Body snippet: {body[:100]}...")
            return trace

        try:
            trace["logs"].append(f"Attempting SMTP connection to {host}:{port}...")
            msg = MIMEMultipart()
            msg['From'] = sender
            msg['To'] = recipient
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain'))

            server = smtplib.SMTP(host, int(port), timeout=10)
            server.starttls()
            server.login(user, password)
            server.sendmail(sender, recipient, msg.as_string())
            server.quit()

            trace["live_sent"] = True
            trace["logs"].append("SMTP handshakes success! Live email sent successfully.")
        except Exception as e:
            trace["logs"].append(f"SMTP error encountered: {str(e)}")
            trace["logs"].append("SMTP transaction failed. Falling back safely to sandbox simulation trace.")
            trace["logs"].append(f"Simulation active. Email routed to virtual mailbox: {recipient}")
        
        return trace
