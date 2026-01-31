package com.marketmind;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.*;
import org.springframework.stereotype.Service;

/**
 * MarketMind : Generative AI–Powered Sales & Marketing Intelligence Platform
 * Single-file combined backend code
 */

@SpringBootApplication
public class MarketMindApplication {

    public static void main(String[] args) {
        SpringApplication.run(MarketMindApplication.class, args);
    }
}

/* ===================== CONTROLLER ===================== */

@RestController
@RequestMapping("/api/marketmind")
@CrossOrigin
class MarketingController {

    private final AIService aiService;

    public MarketingController(AIService aiService) {
        this.aiService = aiService;
    }

    @PostMapping("/campaign")
    public AIResponse generateCampaign(@RequestBody CampaignRequest request) {
        return aiService.generateCampaign(request);
    }

    @PostMapping("/sales-pitch")
    public AIResponse generateSalesPitch(@RequestBody CampaignRequest request) {
        return aiService.generateSalesPitch(request);
    }

    @PostMapping("/lead-score")
    public AIResponse scoreLead(@RequestBody LeadRequest request) {
        return aiService.scoreLead(request);
    }

    @GetMapping("/market-insights")
    public AIResponse marketInsights() {
        return aiService.marketInsights();
    }
}

/* ===================== SERVICE ===================== */

@Service
class AIService {

    // Placeholder logic (can integrate Gemini / IBM / HuggingFace / Groq later)

    public AIResponse generateCampaign(CampaignRequest req) {
        String output =
                "Campaign Generated:\n" +
                "Product: " + req.getProduct() + "\n" +
                "Target Audience: " + req.getAudience() + "\n" +
                "Marketing Channel: " + req.getChannel() + "\n" +
                "Strategy: AI-powered personalized outreach for higher conversions.";

        return new AIResponse(output);
    }

    public AIResponse generateSalesPitch(CampaignRequest req) {
        String pitch =
                "Sales Pitch:\n" +
                "Our " + req.getProduct() +
                " helps " + req.getAudience() +
                " achieve better ROI using data-driven AI marketing intelligence.";

        return new AIResponse(pitch);
    }

    public AIResponse scoreLead(LeadRequest req) {
        int score = req.getBudget() >= 10000 ? 90 : 60;

        String response =
                "Lead Evaluation:\n" +
                "Company: " + req.getCompany() + "\n" +
                "Budget: $" + req.getBudget() + "\n" +
                "Lead Score: " + score + "/100";

        return new AIResponse(response);
    }

    public AIResponse marketInsights() {
        return new AIResponse(
                "Market Insight:\n" +
                "AI-driven marketing automation increases conversion rates by up to 30% " +
                "and reduces customer acquisition cost significantly."
        );
    }
}

/* ===================== MODELS ===================== */

class CampaignRequest {
    private String product;
    private String audience;
    private String channel;

    public String getProduct() {
        return product;
    }

    public void setProduct(String product) {
        this.product = product;
    }

    public String getAudience() {
        return audience;
    }

    public void setAudience(String audience) {
        this.audience = audience;
    }

    public String getChannel() {
        return channel;
    }

    public void setChannel(String channel) {
        this.channel = channel;
    }
}

class LeadRequest {
    private String company;
    private int budget;

    public String getCompany() {
        return company;
    }

    public void setCompany(String company) {
        this.company = company;
    }

    public int getBudget() {
        return budget;
    }

    public void setBudget(int budget) {
        this.budget = budget;
    }
}

class AIResponse {
    private String result;

    public AIResponse(String result) {
        this.result = result;
    }

    public String getResult() {
        return result;
    }
}
