# Minimalist Routine Diagnostic & 5-Unit DSMA Analytics Solution

A non-commercial academic prototype built for **MBA561B (Digital & Social Media Analytics — CIA 4 Capstone)** demonstrating an end-to-end D2C digital analytics product.

## Key Modules
1. **Consumer Routine Diagnostic Storefront:** Recommends a safety-gated 3-step skincare regimen (*Cleanse → Treat → Moisturise/Protect*) based on skin type, primary concern, active serum experience, and INR budget.
2. **Simulated GA4 & UTM Event Telemetry:** Captures `page_view`, `routine_quiz_complete`, `ingredient_faq_expand`, `routine_add_to_cart`, `add_to_cart`, and `order_track` events in-session alongside `utm_source`, `utm_medium`, and `utm_campaign` query parameters, with one-click CSV export.
3. **5-Unit Analytics BI Dashboard (`Analytics BI` tab):**
   - **Tab 1:** Simulated GA4 funnel & UTM acquisition telemetry.
   - **Tab 2:** FY 2025–26 Sales & Storefront Feature BI (`2,886` orders, `₹26,71,419` net sales).
   - **Tab 3:** Interactive `@minimalist.revamp` Instagram Insights tracker + cross-channel social benchmark (`2,835` posts) + multi-tool NLP sentiment audit (`v1` PDP vs `v2` Routine Revamp).
   - **Tab 4:** India DPDP Act 2023 data minimization compliance & strategic recommendations.

## Quickstart
```bash
pip install -r requirements.txt
streamlit run app.py