from http.server import HTTPServer, BaseHTTPRequestHandler


# ===================== SERVICE =====================

class AIService:

    def generate_campaign(self, req):
        return (
            "Campaign Generated\n"
            f"Product: {req.product}\n"
            f"Audience: {req.audience}\n"
            f"Channel: {req.channel}\n"
            "Strategy: AI-powered personalized marketing"
        )

    def generate_sales_pitch(self, req):
        return (
            "Sales Pitch\n"
            f"Our {req.product} helps {req.audience} grow faster using AI insights."
        )

    def score_lead(self, req):
        score = 90 if req.budget >= 10000 else 60
        return (
            "Lead Scoring\n"
            f"Company: {req.company}\n"
            f"Budget: ${req.budget}\n"
            f"Score: {score}/100"
        )

    def market_insights(self):
        return (
            "Market Insight\n"
            "AI-driven marketing improves conversion rates by 30%"
        )


# ===================== MODELS =====================

class CampaignRequest:
    def __init__(self, product, audience, channel):
        self.product = product
        self.audience = audience
        self.channel = channel


class LeadRequest:
    def __init__(self, company, budget):
        self.company = company
        self.budget = budget


# ===================== HTTP HANDLER =====================

class MarketMindHandler(BaseHTTPRequestHandler):

    ai_service = AIService()

    def do_GET(self):

        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(self.home_page().encode())

        elif self.path == "/campaign":
            req = CampaignRequest("AI CRM", "Small Businesses", "Email Marketing")
            self.respond(self.ai_service.generate_campaign(req))

        elif self.path == "/sales-pitch":
            req = CampaignRequest("AI CRM", "Startups", "Social Media")
            self.respond(self.ai_service.generate_sales_pitch(req))

        elif self.path == "/lead-score":
            req = LeadRequest("TechCorp", 15000)
            self.respond(self.ai_service.score_lead(req))

        elif self.path == "/market-insights":
            self.respond(self.ai_service.market_insights())

        else:
            self.send_error(404, "Not Found")

    def respond(self, message):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(message.encode())

    def home_page(self):
        return """
<!DOCTYPE html>
<html>
<head>
    <title>MarketMind AI Platform</title>
    <style>
        body { font-family: Arial; background: #f4f4f4; padding: 20px; }
        h2 { color: #333; }
        button { padding: 10px 15px; margin: 5px; cursor: pointer; }
        pre { background: white; padding: 15px; border-radius: 5px; }
    </style>
</head>
<body>

<h2>MarketMind – Generative AI Sales & Marketing Intelligence</h2>

<button onclick="callAPI('/campaign')">Generate Campaign</button>
<button onclick="callAPI('/sales-pitch')">Sales Pitch</button>
<button onclick="callAPI('/lead-score')">Lead Score</button>
<button onclick="callAPI('/market-insights')">Market Insights</button>

<pre id="output"></pre>

<script>
function callAPI(endpoint) {
    fetch(endpoint)
        .then(res => res.text())
        .then(data => document.getElementById("output").textContent = data);
}
</script>

</body>
</html>
"""


# ===================== MAIN =====================

def main():
    server = HTTPServer(("localhost", 8080), MarketMindHandler)
    print("MarketMind running at http://localhost:8080")
    server.serve_forever()


if __name__ == "__main__":
    main()
