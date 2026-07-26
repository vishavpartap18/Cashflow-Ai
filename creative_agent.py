class CreativeAgent:
    """
    Creative Agent generates fully populated, high-converting product landing page
    HTML templates loaded with premium persuasive copywriting and visual promps.
    """
    
    def generate_visual_prompts(self, product_title: str) -> list:
        """Generates promotional image prompts for social media and marketing campaigns."""
        return [
            f"A professional, high-end 3D render of a book or software box labeled '{product_title}', metallic highlights, glowing neon cyan details, dark background, photorealistic, 8k resolution.",
            f"Minimalist vector illustration of an AI brain connecting to a Stripe checkout screen, clean blue gradients, corporate tech style, white background.",
            f"Cinematic close-up of a MacBook screen displaying the CashFlowAI dashboard with a 'Payout Success' modal, soft ambient lighting, modern home office background."
        ]

    def generate_landing_page(self, product_title: str, niche: str, problem: str, checkout_url: str = "https://buy.stripe.com/3cIfZj42d5WcfEx5Kv8so01") -> str:
        """Generates a premium, high-converting HTML/CSS landing page template."""
        html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{product_title} - Unlock Instant Access</title>
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap" rel="stylesheet">
    <style>
        body {{
            font-family: 'Inter', sans-serif;
        }}
    </style>
</head>
<body class="bg-slate-950 text-slate-100 min-h-screen selection:bg-cyan-500 selection:text-slate-900">

    <!-- Header / Nav -->
    <header class="border-b border-slate-900 bg-slate-950/80 backdrop-blur-md sticky top-0 z-50">
        <div class="max-w-6xl mx-auto px-6 py-4 flex justify-between items-center">
            <div class="flex items-center space-x-2">
                <span class="text-xl font-extrabold tracking-tight bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">CashFlowAI</span>
            </div>
            <a href="{checkout_url}" class="bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-semibold px-4 py-2 rounded-lg transition-all shadow-lg shadow-cyan-500/20 text-sm">
                Get Instant Access
            </a>
        </div>
    </header>

    <!-- Hero Section -->
    <section class="relative py-20 px-6 overflow-hidden">
        <div class="absolute inset-0 bg-[radial-gradient(circle_at_30%_30%,rgba(6,182,212,0.1),transparent_50%)]"></div>
        <div class="max-w-4xl mx-auto text-center relative z-10">
            <span class="text-cyan-400 font-semibold text-sm uppercase tracking-widest bg-cyan-950/50 px-3 py-1.5 rounded-full border border-cyan-800/30">
                Premium AI-Powered Blueprint
            </span>
            <h1 class="text-4xl md:text-6xl font-extrabold tracking-tight text-white mt-6 mb-6 leading-tight">
                {product_title}
            </h1>
            <p class="text-lg md:text-xl text-slate-400 max-w-2xl mx-auto mb-10 leading-relaxed">
                Struggling with <strong>{problem}</strong>? Our comprehensive, automated playbook gives you the exact tools and workflows to generate consistent revenue with 95% of the heavy lifting done by AI.
            </p>
            <div class="flex flex-col sm:flex-row justify-center items-center gap-4">
                <a href="{checkout_url}" class="w-full sm:w-auto bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-white font-bold px-8 py-4 rounded-xl transition-all transform hover:-translate-y-0.5 shadow-xl shadow-cyan-500/10 text-center">
                    Unlock Instant Access - Only $47.00 USD
                </a>
                <a href="#details" class="w-full sm:w-auto text-slate-400 hover:text-white font-medium px-6 py-4 text-center">
                    Learn More &darr;
                </a>
            </div>
        </div>
    </section>

    <!-- Value Breakdown / Details -->
    <section id="details" class="py-16 px-6 border-t border-slate-900 bg-slate-900/20">
        <div class="max-w-5xl mx-auto">
            <h2 class="text-3xl font-extrabold text-white text-center mb-12">What is Inside the Playbook?</h2>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
                <!-- Card 1 -->
                <div class="bg-slate-900/50 border border-slate-800 p-6 rounded-2xl">
                    <div class="w-12 h-12 rounded-xl bg-cyan-500/10 flex items-center justify-center text-cyan-400 text-xl font-bold mb-4">01</div>
                    <h3 class="text-lg font-bold text-white mb-2">AI Niche Sourcing</h3>
                    <p class="text-slate-400 text-sm leading-relaxed">
                        Learn how to identify prime customers in the {niche} space automatically using raw signals and social scraping.
                    </p>
                </div>
                <!-- Card 2 -->
                <div class="bg-slate-900/50 border border-slate-800 p-6 rounded-2xl">
                    <div class="w-12 h-12 rounded-xl bg-blue-500/10 flex items-center justify-center text-blue-400 text-xl font-bold mb-4">02</div>
                    <h3 class="text-lg font-bold text-white mb-2">Automated Landing Funnel</h3>
                    <p class="text-slate-400 text-sm leading-relaxed">
                        Convert visitors easily with optimized sales copy and instant checkouts directly wired to your Stripe account.
                    </p>
                </div>
                <!-- Card 3 -->
                <div class="bg-slate-900/50 border border-slate-800 p-6 rounded-2xl">
                    <div class="w-12 h-12 rounded-xl bg-purple-500/10 flex items-center justify-center text-purple-400 text-xl font-bold mb-4">03</div>
                    <h3 class="text-lg font-bold text-white mb-2">Automated Outreach</h3>
                    <p class="text-slate-400 text-sm leading-relaxed">
                        Set up automated email campaigns and social outreach templates designed to sell on autopilot while you sleep.
                    </p>
                </div>
            </div>
        </div>
    </section>

    <!-- FAQ Section -->
    <section class="py-16 px-6 border-t border-slate-900">
        <div class="max-w-3xl mx-auto">
            <h2 class="text-3xl font-extrabold text-white text-center mb-12">Frequently Asked Questions</h2>
            <div class="space-y-6">
                <div class="border-b border-slate-900 pb-4">
                    <h3 class="text-lg font-semibold text-white mb-2">Who is this for?</h3>
                    <p class="text-slate-400 text-sm">
                        This is specifically crafted for solopreneurs, digital marketers, and anyone looking to automate 95% of product creation, sales, and checkout setups.
                    </p>
                </div>
                <div class="border-b border-slate-900 pb-4">
                    <h3 class="text-lg font-semibold text-white mb-2">How fast will I see results?</h3>
                    <p class="text-slate-400 text-sm">
                        While individual effort varies, our automated 21-day blueprint outlines every single step to get payments routed directly to your account.
                    </p>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="border-t border-slate-900 bg-slate-950 py-12 text-center text-slate-500 text-sm">
        <p>&copy; 2026 CashFlowAI. All rights reserved.</p>
        <p class="mt-2 text-xs">Stripe is a trademark of Stripe, Inc. CashFlowAI is an independent automation tool.</p>
    </footer>

</body>
</html>"""
        return html_template
