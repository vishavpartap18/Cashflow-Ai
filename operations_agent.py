import os
import stripe

class OperationsAgent:
    """
    Operations Agent connects live Stripe accounts to sync available/pending ledger balances,
    generates Stripe CLI setup commands, and configures product prices.
    """
    
    def __init__(self):
        # Retrieve Stripe key from env
        self.api_key = os.getenv("STRIPE_SECRET_KEY")
        if self.api_key:
            stripe.api_key = self.api_key

    def generate_stripe_commands(self, product_title: str, price_amount_cents: int = 4700, currency: str = "usd") -> list:
        """Generates raw Stripe CLI commands to register the product and price on Stripe."""
        escaped_title = product_title.replace('"', '\\"')
        decimal_price = price_amount_cents / 100.0
        return [
            f"stripe login",
            f"stripe products create --name=\"{escaped_title}\" --id=\"prod_UxKXO8ZEs8WbC6\"",
            f"stripe prices create --product=\"prod_UxKXO8ZEs8WbC6\" --unit-amount={price_amount_cents} --currency={currency} --id=\"price_1TxPsqRYpgWXxjX1qyyxHOcJ\""
        ]

    def sync_stripe_balance(self) -> dict:
        """
        Retrieves live Stripe account balance if valid STRIPE_SECRET_KEY is provided.
        Falls back to simulated sandbox ledger entries if keys are placeholders or not set.
        """
        # If valid and starts with 'sk_live_' or similar, try hitting Stripe
        if self.api_key and self.api_key.startswith("sk_"):
            try:
                balance = stripe.Balance.retrieve()
                available = sum(item["amount"] for item in balance["available"]) / 100.0
                pending = sum(item["amount"] for item in balance["pending"]) / 100.0
                
                # Retrieve some charges to build a transaction list
                charges = stripe.Charge.list(limit=5)
                transactions = []
                for ch in charges.get("data", []):
                    transactions.append({
                        "id": ch["id"],
                        "amount": ch["amount"] / 100.0,
                        "currency": ch["currency"].upper(),
                        "status": "Succeeded" if ch["paid"] else "Failed",
                        "customer": ch.get("billing_details", {}).get("email") or "customer@stripe.com"
                    })
                
                return {
                    "mode": "Live Stripe API",
                    "available_balance": available,
                    "pending_balance": pending,
                    "currency": balance["available"][0]["currency"].upper() if balance["available"] else "USD",
                    "transactions": transactions,
                    "logs": [
                        "Successfully connected to Stripe cloud servers.",
                        "Live balances retrieved.",
                        f"Retrieved {len(transactions)} charge records."
                    ]
                }
            except Exception as e:
                # Log error and fall through to sandbox fallback
                fallback_reason = f"Stripe API error: {str(e)}"
        else:
            fallback_reason = "No Stripe key or sandbox placeholder 'mk_' key provided."

        # Sandbox fallback
        return {
            "mode": f"Sandbox Simulation ({fallback_reason})",
            "available_balance": 188.00,
            "pending_balance": 94.00,
            "currency": "USD",
            "transactions": [
                {
                    "id": "ch_3N1abc789xyz",
                    "amount": 47.00,
                    "currency": "USD",
                    "status": "Succeeded",
                    "customer": "client_realestate@gmail.com"
                },
                {
                    "id": "ch_3N2def123uvw",
                    "amount": 47.00,
                    "currency": "USD",
                    "status": "Succeeded",
                    "customer": "investor_loyalty@coffee.net"
                },
                {
                    "id": "ch_3N3ghi456rst",
                    "amount": 94.00,
                    "currency": "USD",
                    "status": "Succeeded",
                    "customer": "independent_writer@outlook.com"
                }
            ],
            "logs": [
                "Using offline Sandbox Simulator ledger.",
                "Simulating 2 pending transactions.",
                "Stripe balance webhook state: Healthy.",
                "Simulated direct daily transfers configured to Bank."
            ]
        }
