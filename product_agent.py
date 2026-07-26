import random

class ProductAgent:
    """
    Product Agent discovers high-value micro-niches and autogenerates
    complete educational digital playbooks or Micro SaaS concepts in markdown format.
    """
    
    def __init__(self):
        self.niches = [
            {
                "niche": "Real Estate Agents",
                "problem": "Generating consistent, high-quality seller and buyer leads without spending thousands on Facebook ads.",
                "solution_title": "AI Lead-Generation Guide for Real Estate Agents",
                "category": "Micro SaaS & Playbook"
            },
            {
                "niche": "Local Coffee Shops",
                "problem": "Struggling to build digital customer loyalty and repeat visits using simple, automated text campaigns.",
                "solution_title": "Local Loyalty Automation Checklist & Playbook",
                "category": "SaaS Blueprint"
            },
            {
                "niche": "Independent Copywriters",
                "problem": "Finding client leads and drafting personalized cold pitches quickly and efficiently.",
                "solution_title": "Cold Pitch AI Copilot & Playbook",
                "category": "Micro SaaS Creator"
            }
        ]

    def discover_niche(self) -> dict:
        """Randomly chooses or discovers a high-potential micro-niche."""
        return random.choice(self.niches)

    def generate_playbook(self, niche_data: dict) -> dict:
        """Generates a complete value-packed digital playbook or product description in markdown."""
        niche = niche_data["niche"]
        problem = niche_data["problem"]
        title = niche_data["solution_title"]
        category = niche_data["category"]
        
        markdown_content = f"""# {title}
## Niche: {niche} | Category: {category}

### Executive Summary
This premium playbook is designed to solve the most critical bottleneck for **{niche}**: *{problem}*. By utilizing highly targeted, lightweight AI workflows, you can automate 95% of your customer acquisition with virtually zero budget.

---

### Module 1: The Core AI Lead-Gen Framework
Discover how to deploy simple, zero-cost AI agents to scrape local intent signals, write hyper-personalized outreach, and filter responses.

- **Step 1: Listening for Intent**
  Use public APIs or simple searches to find people actively seeking solutions in the {niche} space.
- **Step 2: AI Copy Generation**
  Craft custom prompts that write engaging, non-spammy outreach in under 3 seconds.
- **Step 3: Auto-scheduling**
  Funnel hot leads straight into a automated scheduling calendar.

---

### Module 2: The 21-Day Action Map
Follow this exact daily blueprint to scale from zero to your first $5,000 month:

1. **Days 1–7:** Configure checkout gateways, set up landing pages, and define key customer benefits.
2. **Days 8–14:** Generate viral hooks and dispatch initial outreach emails.
3. **Days 15–21:** Secure active conversions, collect automated payments, and transfer earnings straight to your bank account.

---

### Module 3: Frequently Asked Questions (FAQ)
- **Q: Do I need coding skills?**
  *A: No. All integrations are entirely no-code/low-code.*
- **Q: How much does it cost to get started?**
  *A: Under $15. Most tools have generous free-tier plans.*
"""
        return {
            "title": title,
            "niche": niche,
            "problem": problem,
            "category": category,
            "markdown_content": markdown_content
        }
