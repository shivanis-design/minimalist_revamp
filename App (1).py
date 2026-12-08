"""
Minimalist Routine Diagnostic Engine & 5-Unit DSMA Analytics Solution
Digital Analytics Product Development Project | MBA561B | CIA 4

A Streamlit product integrating a consumer-facing D2C Routine Diagnostic
storefront with authentic Minimalist-style product packaging visuals,
simulated GA4/UTM event telemetry, Instagram campaign insights tracking,
FY 2025-26 e-commerce & social BI, and DPDP Act compliance.

Run:  pip install -r requirements.txt
      streamlit run app.py
"""

import base64
from datetime import datetime
import os
import re

import pandas as pd
import streamlit as st

# ----------------------------------------------------------------------------
# PAGE CONFIG + STYLING (beminimalist.co Aesthetic + Smooth Micro-Interactions)
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="Routine Diagnostic & Analytics | Minimalist (student prototype)",
    page_icon="◼",
    layout="wide",
)

st.markdown(
    """
    <style>
    html, body, [class*="css"], .stApp {
        font-family: -apple-system, "Segoe UI", "Helvetica Neue", Helvetica, Arial, sans-serif;
        background-color: #FFFFFF;
        color: #111111;
        scroll-behavior: smooth;
    }
    .block-container { padding-top: 0 !important; max-width: 1240px; }
    #MainMenu, footer { visibility: hidden; }
    header[data-testid="stHeader"] { background: transparent; }

    /* smooth fade-in on view change */
    @keyframes fadeSlideIn {
        from { opacity: 0; transform: translateY(6px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .hero, .pcard, .total-card {
        animation: fadeSlideIn 0.24s cubic-bezier(0.22, 1, 0.36, 1);
    }

    /* announcement bar */
    .announce {
        background: #111111; color: #FFFFFF; text-align: center;
        font-size: 0.82rem; letter-spacing: 0.04em; padding: 0.55rem 1rem;
        margin: 0 -5rem 0 -5rem;
    }
    /* header */
    .site-header {
        display: flex; align-items: center; justify-content: space-between;
        padding: 1rem 0 0.8rem 0; border-bottom: 1px solid #E6E6E6; margin-bottom: 0.4rem;
    }
    .wordmark { font-size: 1.55rem; font-weight: 700; letter-spacing: -0.04em; }
    .wordmark small { font-size: 0.7rem; font-weight: 500; color: #777777; letter-spacing: 0.02em; margin-left: 0.5rem; }

    /* hero */
    .hero { background: #F5F5F5; border-radius: 12px; padding: 1.6rem 1.8rem; margin-bottom: 1.4rem; }
    .hero h1 { font-size: 2rem; font-weight: 700; letter-spacing: -0.03em; margin: 0 0 0.3rem 0; color: #111111; }
    .hero p { margin: 0; color: #555555; font-size: 0.98rem; }

    .section-title { font-size: 1.25rem; font-weight: 700; letter-spacing: -0.02em; margin: 0.4rem 0 0.7rem 0; }

    /* product card */
    .pcard {
        border: 1px solid #EBEBEB; border-radius: 12px; padding: 1rem 1.15rem;
        margin-bottom: 0.9rem; background: #FFFFFF;
        transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.22s ease, border-color 0.22s ease;
    }
    .pcard:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 24px rgba(0, 0, 0, 0.06);
        border-color: #D4D4D4;
    }
    .pcard .top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.35rem; }
    .step-label { font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.12em; color: #777777; font-weight: 600; }
    .badge { background: #111111; color: #FFFFFF; font-size: 0.66rem; font-weight: 600; padding: 0.16rem 0.55rem; border-radius: 4px; letter-spacing: 0.04em; text-transform: uppercase; }
    .pname { font-size: 1.08rem; font-weight: 700; letter-spacing: -0.015em; margin: 0.15rem 0 0.2rem 0; color: #111111; }
    .pline { color: #555555; font-size: 0.86rem; margin-bottom: 0.5rem; line-height: 1.4; }
    .price-row { display: flex; align-items: baseline; gap: 0.6rem; margin-top: 0.65rem; padding-top: 0.55rem; border-top: 1px solid #F2F2F2; }
    .price { font-size: 1.15rem; font-weight: 700; color: #111111; }
    .size { font-size: 0.78rem; color: #555555; background: #F5F5F5; border-radius: 4px; padding: 0.1rem 0.45rem; }
    .src { font-size: 0.72rem; color: #888888; margin-left: auto; }
    .safety { display: inline-block; font-size: 0.73rem; font-weight: 600; border: 1px solid #111111; border-radius: 4px; padding: 0.08rem 0.5rem; margin: 0.2rem 0 0.45rem 0; }
    .muted { color: #555555; font-size: 0.84rem; line-height: 1.45; }
    .pill { display: inline-block; border: 1px solid #111111; border-radius: 999px; padding: 0.08rem 0.65rem; font-size: 0.76rem; margin-right: 0.4rem; }
    .pill-solid { display: inline-block; background: #111111; color: #FFFFFF; border-radius: 999px; padding: 0.08rem 0.65rem; font-size: 0.76rem; margin-right: 0.4rem; }

    .total-card { background: #111111; color: #FFFFFF; border-radius: 12px; padding: 1.1rem 1.3rem; margin-bottom: 0.9rem; }
    .total-card .lbl { font-size: 0.72rem; letter-spacing: 0.12em; text-transform: uppercase; color: #BBBBBB; }
    .total-card .amt { font-size: 1.9rem; font-weight: 700; }

    /* primary buttons with tactile transitions */
    div.stButton > button {
        background-color: #111111; color: #FFFFFF; border: 1px solid #111111;
        border-radius: 6px; padding: 0.6rem 1.2rem; font-weight: 600; width: 100%;
        transition: background-color 0.18s ease, color 0.18s ease, transform 0.1s ease, box-shadow 0.18s ease;
    }
    div.stButton > button:hover {
        background-color: #FFFFFF; color: #111111; border: 1px solid #111111;
        box-shadow: 0 3px 10px rgba(0,0,0,0.08);
    }
    div.stButton > button:active {
        transform: scale(0.985);
    }

    /* sidebar */
    [data-testid="stSidebar"] { background-color: #F7F7F5; border-right: 1px solid #E6E6E6; }
    [data-testid="stSidebar"] * { color: #111111; }
    .event-row {
        border-left: 3px solid #111111; padding: 0.3rem 0.6rem; margin: 0.35rem 0;
        background: #FFFFFF; border-radius: 0 6px 6px 0;
        font-family: "SFMono-Regular", Consolas, "Courier New", monospace; font-size: 0.76rem;
    }

    /* pillars */
    .pillars { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.9rem; margin: 0.6rem 0 1rem 0; }
    .pillar { border: 1px solid #E6E6E6; border-radius: 12px; padding: 1rem 1.1rem; background: #FAFAF8; }
    .pillar b { display: block; font-size: 0.98rem; margin-bottom: 0.25rem; }
    .pillar span { font-size: 0.84rem; color: #555555; line-height: 1.4; }
    .exec { border: 1px solid #111111; border-radius: 12px; padding: 1.1rem 1.3rem; }
    .disclaimer { color: #888888; font-size: 0.78rem; margin-top: 0.8rem; text-align: center; }

    /* Minimalist studio product stage */
    .pimg {
        background: radial-gradient(circle at 50% 42%, #FFFFFF 0%, #F3F3F3 72%, #EAEAEA 100%);
        border-radius: 10px; height: 225px; display: flex; align-items: center;
        justify-content: center; margin-bottom: 0.8rem; overflow: hidden;
        position: relative; border: 1px solid #EFEFEF;
    }
    .pimg img, .pimg svg {
        transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1);
    }
    .pcard:hover .pimg img, .pcard:hover .pimg svg {
        transform: scale(1.04);
    }
    .pimg img { max-height: 205px; max-width: 90%; object-fit: contain; filter: drop-shadow(0 10px 14px rgba(0,0,0,0.08)); }
    .pimg svg { height: 205px; width: auto; }

    /* force light widgets */
    [data-testid="stWidgetLabel"] *, [data-testid="stWidgetLabel"] p { color: #111111 !important; }
    label[data-baseweb="checkbox"] p, [data-testid="stCheckbox"] p, [data-testid="stToggle"] p { color: #111111 !important; }
    [data-testid="stMetricLabel"] *, [data-testid="stMetricValue"], [data-testid="stMetricValue"] * { color: #111111 !important; }
    [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * { color: #666666 !important; }
    div[data-baseweb="select"] > div { background: #FFFFFF !important; border: 1px solid #CFCFCF !important; border-radius: 8px; }
    div[data-baseweb="select"] * { color: #111111 !important; }
    div[data-baseweb="select"] svg { fill: #111111 !important; }
    div[data-baseweb="popover"] ul, ul[role="listbox"] { background: #FFFFFF !important; }
    li[role="option"] { color: #111111 !important; background: #FFFFFF !important; }
    li[role="option"]:hover { background: #F0F0EE !important; }
    div[data-baseweb="input"] > div { background: #FFFFFF !important; border: 1px solid #CFCFCF !important; border-radius: 8px; }
    div[data-baseweb="input"] input { color: #111111 !important; }
    [data-testid="stRadio"] label p { color: #111111 !important; }
    button[data-baseweb="tab"] p { color: #111111 !important; font-weight: 600 !important; }

    div.stButton > button, div.stButton > button p { color: #FFFFFF !important; }
    div.stButton > button:hover, div.stButton > button:hover p { color: #111111 !important; }

    /* top navigation buttons */
    div[class*="st-key-nav_"] div.stButton > button {
        background: transparent !important; border: none !important; border-bottom: 2px solid transparent !important;
        border-radius: 0 !important; padding: 0.35rem 0 !important; font-weight: 500 !important;
        justify-content: flex-start !important; width: auto !important; box-shadow: none !important;
        transition: border-color 0.2s ease, color 0.2s ease !important;
    }
    div[class*="st-key-nav_"] div.stButton > button, div[class*="st-key-nav_"] div.stButton > button p { color: #444444 !important; }
    div[class*="st-key-nav_"] div.stButton > button:hover { border-bottom: 2px solid #999999 !important; background: transparent !important; }
    div[class*="st-key-nav_"] div.stButton > button:hover p { color: #111111 !important; }
    div.st-key-nav_cart div.stButton > button {
        border: 1px solid #111111 !important; border-radius: 999px !important; padding: 0.35rem 0.95rem !important;
        justify-content: center !important; font-weight: 600 !important; float: right;
    }
    div.st-key-nav_cart div.stButton > button:hover {
        background: #111111 !important;
    }
    div.st-key-nav_cart div.stButton > button:hover p {
        color: #FFFFFF !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# SIMULATED UTM ATTRIBUTION CAPTURE
# ----------------------------------------------------------------------------
qp = st.query_params
UTM_SOURCE = qp.get("utm_source", "direct")
UTM_MEDIUM = qp.get("utm_medium", "none")
UTM_CAMPAIGN = qp.get("utm_campaign", "organic")

# ----------------------------------------------------------------------------
# CATALOGUE (INR)
# ----------------------------------------------------------------------------
GENTLE_CLEANSER = {
    "name": "Gentle Non-Exfoliating Cleanser",
    "active": "Mild, sulphate-free surfactants (no strong actives)",
    "line": "Cleans without stripping, so your treatment step does the work",
    "price": 249, "size": "100 ml", "tag": "est", "badge": "Starter-safe",
}
ACTIVE_CLEANSER = {
    "name": "Salicylic Acid + LHA 2% Cleanser",
    "active": "2% Salicylic Acid + LHA (wash-off)",
    "line": "Deep-cleans pores and controls oil",
    "price": 269, "size": "100 ml", "tag": "site", "badge": "Best Seller",
}
MOISTURISER = {
    "name": "Vitamin B5 10% Moisturiser",
    "active": "10% Vitamin B5 (Panthenol)",
    "line": "Barrier support while your skin adjusts to an active",
    "price": 314, "size": "50 g", "tag": "site", "badge": "Best Seller",
}
SUNSCREEN = {
    "name": "SPF 50 Sunscreen",
    "active": "Broad-spectrum SPF 50",
    "line": "Daily protection that locks in tone and anti-ageing results",
    "price": 224, "size": "50 g", "tag": "site", "badge": "Best Seller",
}


def _t(name, active, price, size, tag, badge, line, risk, frequency, purge, layering, strong=False):
    return {
        "name": name, "active": active, "price": price, "size": size, "tag": tag,
        "badge": badge, "line": line, "risk": risk, "frequency": frequency,
        "purge": purge, "layering": layering, "strong": strong,
    }


TREATMENTS = {
    "Acne & Blemishes": {
        "gentle": _t("Azelaic Acid 10% Serum", "10% Azelaic Acid", 399, "30 ml", "est", "Gentle start",
                     "Helps clear blemishes and calm redness", "Low",
                     "PM, 3 nights a week, then daily after 2 weeks",
                     "Mild tingling is possible. Genuine purging is unlikely at this strength.",
                     "Apply on dry skin, then moisturiser. Do not combine with exfoliating acids."),
        "standard": _t("Salicylic Acid 2% Face Serum", "2% Salicylic Acid (BHA)", 249, "10 ml", "site", "Best Seller",
                       "Clears blemishes, whiteheads and blackheads", "Moderate",
                       "PM, alternate nights for 2 weeks, then nightly if comfortable",
                       "Small breakouts in your usual acne zones for 2 to 6 weeks can be purging. New areas or anything beyond 8 weeks means stop and review.",
                       "Use before moisturiser. Do not add a retinoid or Vitamin C on the same night.", True),
        "advanced": _t("Salicylic Acid 2% Face Serum", "2% Salicylic Acid (BHA)", 249, "10 ml", "site", "Best Seller",
                       "Clears blemishes, whiteheads and blackheads", "Moderate",
                       "PM nightly, with one rest night a week",
                       "Purging, if any, usually settles within 4 to 6 weeks.",
                       "Keep other exfoliants out of the routine. Niacinamide can be added on alternate mornings.", True),
    },
    "Pigmentation & Dark Spots": {
        "gentle": _t("Alpha Arbutin 2% Face Serum", "2% Alpha Arbutin", 349, "30 ml", "est", "Gentle start",
                     "Fades dark spots and marks gradually", "Low", "AM and PM",
                     "Purging is not expected. Results typically need 8 to 12 weeks.",
                     "Apply to clean skin, then moisturiser, then sunscreen in the morning."),
        "standard": _t("Vitamin C 10% Face Serum", "10% Vitamin C", 299, "10 ml", "site", "Best Seller",
                       "Brightens skin and fades dark spots", "Moderate", "AM, then sunscreen",
                       "Purging is uncommon. Stinging means reduce to alternate days.",
                       "Apply before moisturiser and sunscreen. Keep retinoids and strong acids to the evening."),
        "advanced": _t("Vitamin C 20% Face Serum", "20% Vitamin C", 499, "30 ml", "est", "Advanced",
                       "Stronger brightening for experienced users", "Moderate to High", "AM only, then sunscreen",
                       "Redness or stinging can occur. Drop to alternate days if so.",
                       "Morning only, never in the same routine as an exfoliating acid.", True),
    },
    "Fine Lines & Ageing": {
        "gentle": _t("Copper Peptide + PDRN 1.25% Face Serum", "1.25% Copper Peptide + PDRN", 629, "10 ml", "site", "New Launch",
                     "Supports firmness and visible repair, no retinoid", "Low", "AM and PM",
                     "Not expected.",
                     "Apply on damp skin, then moisturiser. Generally safe with most products."),
        "standard": _t("Retinol 0.3% Face Serum", "0.3% Retinol", 349, "30 ml", "est", "Intermediate",
                       "Targets fine lines and uneven texture", "Moderate",
                       "PM, twice a week for 2 weeks, then every other night",
                       "Dryness, flaking and a breakout phase of 2 to 6 weeks are common.",
                       "Night only. Buffer with moisturiser if skin feels tight. No acids on retinol nights. Sunscreen daily.", True),
        "advanced": _t("Retinol 0.6% Face Serum", "0.6% Retinol", 399, "30 ml", "est", "Advanced",
                       "Stronger anti-ageing for experienced users", "High",
                       "PM, every other night, building to nightly only if tolerated",
                       "Expect some peeling or breakouts for up to 6 to 8 weeks.",
                       "Night only. No exfoliating acids or Vitamin C in the same routine. Sunscreen is essential.", True),
    },
    "Dullness & Uneven Tone": {
        "gentle": _t("Niacinamide 10% Face Serum", "10% Niacinamide", 249, "10 ml", "site", "Best Seller",
                     "Evens tone and refines texture", "Low to Moderate",
                     "Start once a day (AM) for a week, then add PM if comfortable",
                     "Rare. Slight flushing means drop to once a day.",
                     "Apply to clean skin before moisturiser. Safe alongside most routines."),
        "standard": _t("Niacinamide 10% Face Serum", "10% Niacinamide", 249, "10 ml", "site", "Best Seller",
                       "Evens tone and refines texture", "Low to Moderate",
                       "AM and PM",
                       "Rare. Slight flushing means drop to once a day.",
                       "Apply to clean skin before moisturiser. Safe alongside most routines."),
        "advanced": _t("Lactic Acid 5% Face Serum", "5% Lactic Acid (AHA)", 349, "30 ml", "est", "Advanced",
                       "Gentle exfoliation for glow and smoother texture", "Moderate",
                       "PM, twice a week, building to alternate nights",
                       "Short-term texture or small breakouts can occur for 2 to 4 weeks.",
                       "Night only. Do not combine with retinoids or Vitamin C on the same night. Sunscreen daily.", True),
    },
    "Large Pores & Excess Oil": {
        "gentle": _t("Niacinamide 10% Face Serum", "10% Niacinamide", 249, "10 ml", "site", "Best Seller",
                     "Controls oil and visibly refines pores", "Low to Moderate",
                     "Start once a day for a week, then AM and PM",
                     "Rare. Slight flushing or tightness means reduce frequency.",
                     "Apply before moisturiser. Avoid pairing with Vitamin C in the same step."),
        "standard": _t("Niacinamide 10% Face Serum", "10% Niacinamide", 249, "10 ml", "site", "Best Seller",
                       "Controls oil and visibly refines pores", "Low to Moderate",
                       "AM and PM",
                       "Rare. Slight flushing or tightness means reduce frequency.",
                       "Apply before moisturiser. Avoid pairing with Vitamin C in the same step."),
        "advanced": _t("Salicylic Acid 2% Face Serum", "2% Salicylic Acid (BHA)", 249, "10 ml", "site", "Best Seller",
                       "Unclogs pores and controls oil", "Moderate", "PM, alternate nights",
                       "Surface congestion may surface for 2 to 6 weeks.",
                       "Keep other exfoliants out of the routine. Moisturise after.", True),
    },
    "Dehydration & Tightness": {
        "gentle": _t("Hyaluronic Acid 2% + B5 Face Serum", "2% Hyaluronic Acid + Vitamin B5", 399, "30 ml", "est", "Hydration",
                     "Plumps and relieves tightness", "Low", "AM and PM on damp skin",
                     "Not expected.", "Apply on slightly damp skin and seal with moisturiser."),
    },
}
TREATMENTS["Dehydration & Tightness"]["standard"] = TREATMENTS["Dehydration & Tightness"]["gentle"]
TREATMENTS["Dehydration & Tightness"]["advanced"] = TREATMENTS["Dehydration & Tightness"]["gentle"]

SUN_PROTECT_CONCERNS = {"Pigmentation & Dark Spots", "Fine Lines & Ageing", "Dullness & Uneven Tone"}

FAQ = {
    "What is purging and is it normal?": (
        "Purging is a temporary increase in breakouts when an active speeds up cell turnover. "
        "It appears where you usually break out and fades within about 4 to 6 weeks. "
        "Breakouts in new areas, itching or swelling are irritation or allergy, not purging. Stop and consult a dermatologist."
    ),
    "Can I layer two serums together?": (
        "Keep one strong active per routine and pair it with a soothing or hydrating product. "
        "Do not combine retinoids, exfoliating acids and Vitamin C on the same night."
    ),
    "How do percentages differ, for example 10% vs 2%?": (
        "The percentage is the concentration of one ingredient, not a ranking of strength across ingredients. "
        "2% Salicylic Acid is a strong exfoliant. 10% Niacinamide is generally well tolerated. "
        "Compare within an ingredient and judge tolerance by your skin type and experience."
    ),
}

# ----------------------------------------------------------------------------
# SESSION STATE + SIMULATED GA4-STYLE EVENT LOGGING
# ----------------------------------------------------------------------------
if "events" not in st.session_state:
    st.session_state.events = [
        {
            "event_name": "page_view",
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "params": {
                "page_title": "Routine Diagnostic",
                "utm_source": UTM_SOURCE,
                "utm_medium": UTM_MEDIUM,
                "utm_campaign": UTM_CAMPAIGN,
            },
        }
    ]
if "regimen" not in st.session_state:
    st.session_state.regimen = None
if "cart_added" not in st.session_state:
    st.session_state.cart_added = False
if "cart" not in st.session_state:
    st.session_state.cart = {}
if "page" not in st.session_state:
    st.session_state.page = "Routine Diagnostic"
if "ig_actual" not in st.session_state:
    # Pre-filled from the Instagram Professional Dashboard (last 30 days)
    st.session_state.ig_actual = {
        "posts": 3, "reach": 81, "profile_visits": 12,
        "int_reels": 22, "int_posts": 15, "int_stories": 0, "int_live": 0,
    }

# Snapshot of the Instagram Professional Dashboard for @minimalist.revamp (30 days)
IG_DASHBOARD = {
    "views": 143, "views_delta": "+100% vs. Nov 6", "viewers": 81,
    "follower_views": 36, "non_follower_views": 107, "profile_visits": 12,
    "views_by_type": {"Reels": 121, "Posts": 22, "Stories": 0, "Live videos": 0},
    "interactions_by_type": {"Reels": 22, "Posts": 15, "Stories": 0, "Live videos": 0},
    "content": [
        {"Content": "Active skincare shouldn't be a ...", "Posted": "2d ago", "Views": 69, "Likes": 12, "Comments": 1, "Shares": 2},
        {"Content": "Be honest: how many half-empt...", "Posted": "2d ago", "Views": 87, "Likes": 12, "Comments": 3, "Shares": 2},
        {"Content": "Choosing the right actives sho...", "Posted": "2d ago", "Views": 29, "Likes": 12, "Comments": 1, "Shares": 6},
    ],
}
IG_ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")


def log_event(name, **params):
    full_params = dict(params, utm_source=UTM_SOURCE, utm_medium=UTM_MEDIUM, utm_campaign=UTM_CAMPAIGN)
    st.session_state.events.append(
        {"event_name": name, "timestamp": datetime.now().strftime("%H:%M:%S"), "params": full_params}
    )


def count_events(name):
    return sum(1 for e in st.session_state.events if e["event_name"] == name)


# ----------------------------------------------------------------------------
# RECOMMENDATION ENGINE
# ----------------------------------------------------------------------------
def pick_tier(skin_type, experience):
    if skin_type == "Sensitive" or experience == "Beginner (never used actives)":
        return "gentle"
    if experience == "Intermediate (used 1 to 2 actives)":
        return "standard"
    return "advanced"


def pick_cleanser(skin_type, tier, treat):
    if skin_type in ("Oily", "Combination") and tier != "gentle" and not treat["strong"]:
        return ACTIVE_CLEANSER
    return GENTLE_CLEANSER


def build_regimen(skin_type, concern, experience, budget):
    tier = pick_tier(skin_type, experience)
    treat = TREATMENTS[concern][tier]
    cleanse = pick_cleanser(skin_type, tier, treat)

    if concern in SUN_PROTECT_CONCERNS:
        protect = dict(SUNSCREEN)
        protect["step_title"] = "Protect"
        protect["why"] = "Actives that target tone and ageing raise sun sensitivity. Daily SPF protects results and prevents new pigmentation."
    else:
        protect = dict(MOISTURISER)
        protect["step_title"] = "Moisturise"
        protect["why"] = "A barrier-supporting moisturiser reduces dryness and irritation while your skin adjusts to the active."

    total = cleanse["price"] + treat["price"] + protect["price"]
    return {
        "tier": tier, "skin_type": skin_type, "concern": concern, "experience": experience,
        "budget": budget, "cleanse": cleanse, "treat": treat, "protect": protect,
        "total": total, "essential_total": cleanse["price"] + treat["price"],
    }


def on_generate():
    r = build_regimen(
        st.session_state["in_skin"], st.session_state["in_concern"],
        st.session_state["in_exp"], st.session_state["in_budget"],
    )
    st.session_state.regimen = r
    st.session_state.cart_added = False
    log_event("routine_quiz_complete", skin_type=r["skin_type"], concern=r["concern"],
              experience_tier=r["tier"], budget_inr=r["budget"])
    st.toast("Custom 3-step routine generated.", icon="✓")


def on_add_to_cart():
    r = st.session_state.regimen
    if r is None:
        return
    st.session_state.cart_added = True
    for step in ("cleanse", "treat", "protect"):
        name = r[step]["name"]
        st.session_state.cart[name] = st.session_state.cart.get(name, 0) + 1
    log_event("routine_add_to_cart", value_inr=r["total"], items=3, treat_active=r["treat"]["active"])
    st.toast(f"3-step routine added to cart (₹{r['total']:,}).", icon="🛒")


def on_faq_toggle(question):
    if st.session_state.get(f"faq_{question}"):
        log_event("ingredient_faq_expand", question=question)


# ----------------------------------------------------------------------------
# FLAT CATALOGUE, CART AND PAGE NAVIGATION
# ----------------------------------------------------------------------------
PAGES = ["Shop", "Best Sellers", "Skin & Body Care", "Routine Diagnostic", "Track Order", "Analytics BI"]


def _build_catalogue():
    items = {}

    def add(p, category):
        if p["name"] not in items:
            q = dict(p)
            q["category"] = category
            items[p["name"]] = q

    add(ACTIVE_CLEANSER, "Cleanser")
    add(GENTLE_CLEANSER, "Cleanser")
    for tiers in TREATMENTS.values():
        for t in tiers.values():
            add(t, "Serum")
    add(MOISTURISER, "Moisturiser")
    add(SUNSCREEN, "Sunscreen")
    return items


CATALOGUE = _build_catalogue()

ORDER_STEPS = ["Order placed", "Packed", "Shipped", "Out for delivery", "Delivered"]
RTO_STEPS = ["Order placed", "Packed", "Shipped", "Delivery attempt failed", "Return to origin initiated"]
ORDERS = {
    "MN-10021": {"status": "Delivered", "steps": ORDER_STEPS, "done": 5,
                 "items": ["Niacinamide 10% Face Serum", "Vitamin B5 10% Moisturiser"],
                 "note": "Delivered. Start the serum once a day for a week before adding a second use."},
    "MN-10022": {"status": "In transit", "steps": ORDER_STEPS, "done": 3,
                 "items": ["Salicylic Acid 2% Face Serum", "Salicylic Acid + LHA 2% Cleanser"],
                 "note": "Heads up: this order stacks two salicylic acid products. Use the Routine Diagnostic to check your pairing."},
    "MN-10023": {"status": "Return to origin", "steps": RTO_STEPS, "done": 5,
                 "items": ["Retinol 0.6% Face Serum"],
                 "note": "Delivery failed and the parcel is returning to origin. A routine quiz before purchase can reduce mismatched orders like this."},
}


def cart_totals():
    cart = st.session_state.cart
    n = sum(cart.values())
    value = sum(CATALOGUE[name]["price"] * qty for name, qty in cart.items() if name in CATALOGUE)
    return n, value


def go(page):
    if st.session_state.page != page:
        st.session_state.page = page
        log_event("page_view", page_title=page)


def on_add_product(name, source):
    cart = st.session_state.cart
    cart[name] = cart.get(name, 0) + 1
    log_event("add_to_cart", item=name, source=source)
    st.toast(f"Added {name} to cart.", icon="🛒")


def on_dec_product(name):
    cart = st.session_state.cart
    if name in cart:
        if cart[name] > 1:
            cart[name] -= 1
        else:
            cart.pop(name, None)


def on_remove_product(name):
    st.session_state.cart.pop(name, None)
    st.toast(f"Removed {name} from cart.", icon="✕")


def on_clear_cart():
    st.session_state.cart = {}
    st.session_state.cart_added = False
    st.toast("Cart cleared.", icon="✓")


def on_clear_logs():
    st.session_state.events = []
    st.session_state.regimen = None
    st.session_state.cart_added = False
    st.session_state.cart = {}
    st.toast("Session telemetry reset.", icon="✓")


def price_label(p):
    prefix = "From " if p["size"] == "from" else ""
    return f"{prefix}₹{p['price']:,}"


# ----------------------------------------------------------------------------
# AUTHENTIC MINIMALIST STUDIO PRODUCT PACKAGING RENDERER
# ----------------------------------------------------------------------------
IMG_DIR = os.path.join(os.path.dirname(os.path.abspath(globals().get("__file__", "app.py"))), "images")
_IMG_CACHE = {}

PACKAGING_META = {
    "Gentle Non-Exfoliating Cleanser": ("MILD", "Oat Extract 06%", "Gentle Cleanser", "100 ml / 3.4 fl.oz", "tube_white"),
    "Salicylic Acid + LHA 2% Cleanser": ("2%", "Salicylic Acid + LHA", "Daily Cleanser", "100 ml / 3.4 fl.oz", "tube_black"),
    "Azelaic Acid 10% Serum": ("10%", "Azelaic Acid + Niacinamide", "Blemish & Redness", "30 ml / 1.0 fl.oz", "dropper_amber"),
    "Salicylic Acid 2% Face Serum": ("2%", "Salicylic Acid (BHA)", "Acne & Blackheads", "30 ml / 1.0 fl.oz", "dropper_amber"),
    "Alpha Arbutin 2% Face Serum": ("2%", "Alpha Arbutin + HA", "Hyperpigmentation", "30 ml / 1.0 fl.oz", "dropper_amber"),
    "Vitamin C 10% Face Serum": ("10%", "Vitamin C (Ethyl Ascorbic)", "Glow & Dark Spots", "30 ml / 1.0 fl.oz", "dropper_amber"),
    "Vitamin C 20% Face Serum": ("20%", "Vitamin C + Ferulic", "Advanced Brightening", "30 ml / 1.0 fl.oz", "dropper_amber"),
    "Copper Peptide + PDRN 1.25% Face Serum": ("1.25%", "Copper Peptide + PDRN", "Skin Repair Serum", "30 ml / 1.0 fl.oz", "dropper_amber"),
    "Retinol 0.3% Face Serum": ("0.3%", "Retinol + Q10", "Fine Lines & Ageing", "30 ml / 1.0 fl.oz", "dropper_amber"),
    "Retinol 0.6% Face Serum": ("0.6%", "Retinol + Squalane", "Advanced Anti-Ageing", "30 ml / 1.0 fl.oz", "dropper_amber"),
    "Niacinamide 10% Face Serum": ("10%", "Niacinamide + Zinc", "Blemish & Oil Control", "30 ml / 1.0 fl.oz", "dropper_amber"),
    "Lactic Acid 5% Face Serum": ("5%", "Lactic Acid + HA", "Gentle Exfoliation", "30 ml / 1.0 fl.oz", "dropper_amber"),
    "Hyaluronic Acid 2% + B5 Face Serum": ("2%", "Hyaluronic Acid + B5", "Multi-Molecular Hydration", "30 ml / 1.0 fl.oz", "dropper_amber"),
    "Vitamin B5 10% Moisturiser": ("10%", "Vitamin B5 (Panthenol)", "Oil-Free Moisturiser", "50 g / 1.7 oz", "jar"),
    "SPF 50 Sunscreen": ("SPF 50", "Multi-Vitamin PA++++", "Broad Spectrum Sunscreen", "50 g / 1.7 oz", "tube_white"),
}


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def image_data_uri(name):
    if name in _IMG_CACHE:
        return _IMG_CACHE[name]
    for ext, mime in (("png", "image/png"), ("jpg", "image/jpeg"), ("jpeg", "image/jpeg"), ("webp", "image/webp")):
        path = os.path.join(IMG_DIR, f"{slug(name)}.{ext}")
        if os.path.exists(path):
            with open(path, "rb") as f:
                uri = f"data:{mime};base64," + base64.b64encode(f.read()).decode()
            _IMG_CACHE[name] = uri
            return uri
    return None


def minimalist_studio_svg(p, uid_suffix=""):
    """Generates a studio-lit Minimalist bottle/tube/jar with clinical label typography."""
    name = p["name"]
    pct, active_lbl, sub_lbl, vol_lbl, vessel = PACKAGING_META.get(
        name, ("ACTIVE", p["active"][:22], p.get("category", "Skincare"), p.get("size", "30 ml"), "dropper_amber")
    )
    uid = f"{slug(name)}_{uid_suffix}" if uid_suffix else slug(name)

    defs = f"""
    <defs>
      <radialGradient id="sh_{uid}" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stop-color="#000000" stop-opacity="0.22"/>
        <stop offset="70%" stop-color="#000000" stop-opacity="0.06"/>
        <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
      </radialGradient>
      <linearGradient id="amber_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" stop-color="#2A1A10"/>
        <stop offset="22%" stop-color="#4A2E1B"/>
        <stop offset="55%" stop-color="#352012"/>
        <stop offset="88%" stop-color="#1E120A"/>
        <stop offset="100%" stop-color="#120A05"/>
      </linearGradient>
      <linearGradient id="cap_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" stop-color="#141414"/>
        <stop offset="30%" stop-color="#333333"/>
        <stop offset="70%" stop-color="#181818"/>
        <stop offset="100%" stop-color="#0A0A0A"/>
      </linearGradient>
      <linearGradient id="tube_w_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" stop-color="#E6E6E6"/>
        <stop offset="28%" stop-color="#FFFFFF"/>
        <stop offset="75%" stop-color="#F7F7F7"/>
        <stop offset="100%" stop-color="#DCDCDC"/>
      </linearGradient>
      <linearGradient id="tube_b_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" stop-color="#141414"/>
        <stop offset="28%" stop-color="#2E2E2E"/>
        <stop offset="75%" stop-color="#1C1C1C"/>
        <stop offset="100%" stop-color="#0D0D0D"/>
      </linearGradient>
    </defs>
    """

    if vessel == "jar":
        parts = active_lbl.split(" ")
        jar_title = f"{pct} {parts[0]} {parts[1]}" if len(parts) > 1 else f"{pct} {parts[0]}"
        body = f"""
        <ellipse cx="90" cy="184" rx="48" ry="8" fill="url(#sh_{uid})"/>
        <rect x="44" y="72" width="92" height="26" rx="4" fill="url(#cap_{uid})"/>
        <line x1="44" y1="96" x2="136" y2="96" stroke="#000000" stroke-width="1.5"/>
        <rect x="46" y="98" width="88" height="82" rx="8" fill="url(#tube_w_{uid})" stroke="#D6D6D6" stroke-width="1"/>
        <text x="54" y="114" font-size="8.5" font-weight="800" fill="#111111" letter-spacing="-0.3">Minimalist</text>
        <line x1="54" y1="118" x2="126" y2="118" stroke="#111111" stroke-width="0.6"/>
        <text x="54" y="133" font-size="11.5" font-weight="800" fill="#111111">{jar_title}</text>
        <text x="54" y="144" font-size="6.8" font-weight="500" fill="#444444">{sub_lbl}</text>
        <text x="54" y="168" font-size="5.6" fill="#777777">{vol_lbl}</text>
        """
    elif vessel in ("tube_white", "tube_black"):
        is_black = vessel == "tube_black"
        fill_grad = f"url(#tube_b_{uid})" if is_black else f"url(#tube_w_{uid})"
        txt_main = "#FFFFFF" if is_black else "#111111"
        txt_sub = "#CCCCCC" if is_black else "#444444"
        stroke_col = "#111111" if is_black else "#D4D4D4"
        body = f"""
        <ellipse cx="90" cy="186" rx="36" ry="7" fill="url(#sh_{uid})"/>
        <rect x="54" y="18" width="72" height="8" rx="1.5" fill="{fill_grad}" stroke="{stroke_col}" stroke-width="0.8"/>
        <line x1="54" y1="22" x2="126" y2="22" stroke="{stroke_col}" stroke-width="0.6"/>
        <path d="M54 26 L126 26 L118 152 L62 152 Z" fill="{fill_grad}" stroke="{stroke_col}" stroke-width="0.9"/>
        <rect x="68" y="152" width="44" height="30" rx="3" fill="url(#cap_{uid})"/>
        <text x="64" y="46" font-size="9" font-weight="800" fill="{txt_main}" letter-spacing="-0.3">Minimalist</text>
        <line x1="64" y1="50" x2="116" y2="50" stroke="{txt_main}" stroke-width="0.6"/>
        <text x="64" y="68" font-size="13" font-weight="800" fill="{txt_main}">{pct}</text>
        <text x="64" y="80" font-size="6.8" font-weight="700" fill="{txt_main}">{active_lbl}</text>
        <text x="64" y="90" font-size="6.2" fill="{txt_sub}">{sub_lbl}</text>
        <text x="64" y="140" font-size="5.5" fill="{txt_sub}">{vol_lbl}</text>
        """
    else:
        body = f"""
        <ellipse cx="90" cy="186" rx="34" ry="7" fill="url(#sh_{uid})"/>
        <path d="M81 18 Q81 10 90 10 Q99 10 99 18 L100 36 L80 36 Z" fill="url(#cap_{uid})"/>
        <rect x="74" y="36" width="32" height="17" rx="2.5" fill="url(#cap_{uid})"/>
        <line x1="74" y1="41" x2="106" y2="41" stroke="#3A3A3A" stroke-width="0.7"/>
        <line x1="74" y1="47" x2="106" y2="47" stroke="#3A3A3A" stroke-width="0.7"/>
        <path d="M76 53 L104 53 L116 68 L116 176 Q116 182 110 182 L70 182 Q64 182 64 176 L64 68 Z" fill="url(#amber_{uid})"/>
        <rect x="69" y="68" width="4" height="106" rx="2" fill="#FFFFFF" opacity="0.16"/>
        <rect x="64" y="76" width="52" height="94" fill="#FAFAFA"/>
        <rect x="64" y="76" width="52" height="94" fill="none" stroke="#E2E2E2" stroke-width="0.5"/>
        <text x="69" y="90" font-size="8.2" font-weight="800" fill="#111111" letter-spacing="-0.3">Minimalist</text>
        <line x1="69" y1="93.5" x2="111" y2="93.5" stroke="#111111" stroke-width="0.6"/>
        <text x="69" y="109" font-size="12.5" font-weight="800" fill="#111111" letter-spacing="-0.4">{pct}</text>
        <text x="69" y="120" font-size="6.1" font-weight="700" fill="#111111">{active_lbl[:22]}</text>
        <text x="69" y="129" font-size="5.5" fill="#555555">{sub_lbl[:24]}</text>
        <line x1="69" y1="156" x2="111" y2="156" stroke="#DDDDDD" stroke-width="0.5"/>
        <text x="69" y="164" font-size="5.0" fill="#666666">{vol_lbl}</text>
        """

    return (
        f'<svg viewBox="0 0 180 196" xmlns="http://www.w3.org/2000/svg" '
        f'style="font-family: -apple-system, Helvetica, Arial, sans-serif;" '
        f'role="img" aria-label="{name}">{defs}{body}</svg>'
    )


def product_image_html(p, uid_suffix=""):
    uri = image_data_uri(p["name"])
    inner = f'<img src="{uri}" alt="{p["name"]}">' if uri else minimalist_studio_svg(p, uid_suffix=uid_suffix)
    return f'<div class="pimg">{inner}</div>'


def product_card(label, p, extra_html="", uid_suffix=""):
    src = "Site price" if p["tag"] == "site" else "Indicative price"
    size = f'<span class="size">{p["size"]}</span>' if p["size"] != "from" else ""
    if "category" not in p and p["name"] in CATALOGUE:
        p = dict(p, category=CATALOGUE[p["name"]]["category"])
    html = (
        '<div class="pcard">'
        + product_image_html(p, uid_suffix=uid_suffix)
        + f'<div class="top"><span class="step-label">{label}</span><span class="badge">{p["badge"]}</span></div>'
        + f'<div class="pname">{p["name"]}</div>'
        + f'<div class="pline">{p["line"]}</div>'
        + f'<div class="muted">Active: {p["active"]}</div>'
        + extra_html
        + f'<div class="price-row"><span class="price">{price_label(p)}</span>{size}<span class="src">{src}</span></div>'
        + "</div>"
    )
    st.markdown(html, unsafe_allow_html=True)


def product_grid(products, ctx):
    if not products:
        st.info("No products match this filter.")
        return
    for start in range(0, len(products), 3):
        cols = st.columns(3, gap="medium")
        for idx, (col, p) in enumerate(zip(cols, products[start:start + 3])):
            with col:
                product_card(p["category"], p, uid_suffix=f"{ctx}_{start+idx}")
                st.button(
                    "Add to cart",
                    key=f"add_{ctx}_{slug(p['name'])}",
                    on_click=on_add_product,
                    args=(p["name"], ctx),
                    use_container_width=True,
                )


def page_banner(title, text):
    st.markdown(f'<div class="hero"><h1>{title}</h1><p>{text}</p></div>', unsafe_allow_html=True)


def page_shop():
    page_banner("Shop all", "Every product in the diagnostic catalogue. Not sure what suits you? Try the Routine Diagnostic.")
    product_grid(list(CATALOGUE.values()), "shop")
    st.write("")
    st.button("Find my routine instead", key="cta_shop_diag", on_click=go, args=("Routine Diagnostic",))


def page_best():
    page_banner("Best Sellers", "The products shoppers pick most often.")
    product_grid([p for p in CATALOGUE.values() if p["badge"] == "Best Seller"], "best")


def page_care():
    page_banner("Skin & Body Care", "Browse by step in your routine.")
    cat = st.radio("Product type", ["All", "Cleanser", "Serum", "Moisturiser", "Sunscreen"], horizontal=True, key="care_cat")
    items = [p for p in CATALOGUE.values() if cat == "All" or p["category"] == cat]
    product_grid(items, "care")


def page_diagnostic():
    page_banner("Which active is right for your skin?",
                "Choose your skin type, concern and experience. Get a safe 3-step routine, with the active, its strength and how to start.")
    left, right = st.columns([1, 1.5], gap="large")

    with left:
        st.markdown('<div class="section-title">Your skin profile</div>', unsafe_allow_html=True)
        st.selectbox("Primary Skin Type", ["Oily", "Dry", "Combination", "Sensitive", "Normal"], key="in_skin")
        st.selectbox("Main Skin Concern", list(TREATMENTS.keys()), key="in_concern")
        st.selectbox(
            "Active Serum Experience Level",
            ["Beginner (never used actives)", "Intermediate (used 1 to 2 actives)", "Advanced (regular active user)"],
            key="in_exp",
        )
        st.slider("Target Budget (INR) for the full regimen", min_value=500, max_value=3000, value=1500, step=50, key="in_budget")
        st.button("Build my routine", on_click=on_generate, key="btn_generate", use_container_width=True)

        st.markdown('<div class="section-title" style="margin-top:1.4rem;">Ingredient questions</div>', unsafe_allow_html=True)
        st.caption("Open any question for a plain-language answer.")
        for idx, q in enumerate(FAQ):
            st.toggle(q, key=f"faq_{q}", on_change=on_faq_toggle, args=(q,))
            if st.session_state.get(f"faq_{q}"):
                st.markdown(f'<div class="pcard"><span class="muted">{FAQ[q]}</span></div>', unsafe_allow_html=True)

    with right:
        r = st.session_state.regimen
        if r is None:
            st.markdown('<div class="section-title">Your custom routine</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="pcard"><span class="muted">Complete the profile and press <b>Build my routine</b>. '
                "Your three steps will appear here.</span></div>",
                unsafe_allow_html=True,
            )
            return
        st.markdown('<div class="section-title">Your custom 3-step routine</div>', unsafe_allow_html=True)
        st.markdown(
            f'<span class="pill-solid">{r["skin_type"]} skin</span>'
            f'<span class="pill">{r["concern"]}</span>'
            f'<span class="pill">{r["experience"].split(" (")[0]}</span>',
            unsafe_allow_html=True,
        )
        st.write("")
        product_card("Step 1 · Cleanse", r["cleanse"], uid_suffix="diag_1")
        t = r["treat"]
        treat_extra = (
            f'<div class="safety">Safety: {t["risk"]} irritation risk</div>'
            f'<div class="muted"><b>How often:</b> {t["frequency"]}</div>'
            f'<div class="muted"><b>Purging note:</b> {t["purge"]}</div>'
            f'<div class="muted"><b>Layering:</b> {t["layering"]}</div>'
        )
        product_card("Step 2 · Treat", t, treat_extra, uid_suffix="diag_2")
        p3 = r["protect"]
        product_card(f"Step 3 · {p3['step_title']}", p3, f'<div class="muted" style="margin-top:0.3rem;">{p3["why"]}</div>', uid_suffix="diag_3")

        within = r["total"] <= r["budget"]
        status = "Within budget" if within else f"Over budget by ₹{r['total'] - r['budget']:,}"
        st.markdown(
            f"""
            <div class="total-card">
              <div class="lbl">Total routine price</div>
              <div class="amt">₹{r["total"]:,}</div>
              <div style="font-size:0.85rem;">Budget: ₹{r["budget"]:,} · {status}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if not within:
            if r["essential_total"] <= r["budget"]:
                st.info(f"Start with Cleanse + Treat only (₹{r['essential_total']:,}). Add the third step once budget allows. "
                        "Do not skip sunscreen if you use a tone or ageing active.")
            else:
                st.warning("Even the first two steps exceed this budget. Begin with the Treat step alone and use a gentle cleanser you already own.")

        if st.session_state.cart_added:
            st.success(f"Routine added to cart. Value: ₹{r['total']:,}")
            st.button("View cart", key="btn_view_cart", on_click=go, args=("Cart",), use_container_width=True)
        else:
            st.button("Add routine to cart", on_click=on_add_to_cart, key="btn_cart", use_container_width=True)
        st.caption("Safety note: patch-test any new active on the inner forearm for 24 hours. If you have a skin condition, "
                   "are pregnant or nursing, check with a dermatologist before starting retinoids or acids.")


def page_track():
    page_banner("Track your order", "Enter an order ID to see where it is. Demo orders for this prototype: MN-10021, MN-10022, MN-10023.")
    oid = st.text_input("Order ID", value="", placeholder="e.g. MN-10021", key="track_id").strip().upper()
    if not oid:
        return
    order = ORDERS.get(oid)
    if order is None:
        st.warning("No order found with that ID. Try one of the demo IDs above.")
        return
    if st.session_state.get("last_tracked") != oid:
        st.session_state.last_tracked = oid
        log_event("order_track", order_id=oid, status=order["status"])
    rows = ""
    for i, step in enumerate(order["steps"]):
        done = i < order["done"]
        marker = "Done" if done else "Pending"
        weight = "700" if done else "400"
        rows += (f'<div class="event-row" style="border-left-width:{3 if done else 1}px;font-weight:{weight};">'
                 f'{step} <span style="float:right;">{marker}</span></div>')
    items = "".join(f"<li>{n}</li>" for n in order["items"])
    st.markdown(
        f"""
        <div class="pcard">
          <div class="top"><span class="step-label">Order {oid}</span><span class="badge">{order["status"]}</span></div>
          <div class="pname">Status: {order["status"]}</div>
          <div class="pline"><ul style="margin:0.2rem 0 0 1.1rem;padding:0;">{items}</ul></div>
          {rows}
          <div class="muted" style="margin-top:0.7rem;">{order["note"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.button("Check my routine", key="cta_track_diag", on_click=go, args=("Routine Diagnostic",))


def page_cart():
    page_banner("Your cart", "Items you added from the shop or the Routine Diagnostic.")
    cart = st.session_state.cart
    if not cart:
        st.info("Your cart is empty.")
        st.button("Go to shop", key="cta_cart_shop", on_click=go, args=("Shop",))
        return
    for idx, (name, qty) in enumerate(list(cart.items())):
        p = CATALOGUE.get(name)
        if p is None:
            continue
        s_name = slug(name)
        c1, c2, c3, c4, c5, c6 = st.columns([1.2, 3.1, 1.3, 0.55, 0.55, 0.95])
        with c1:
            st.markdown(product_image_html(p, uid_suffix=f"cart_{idx}"), unsafe_allow_html=True)
        with c2:
            st.markdown(f'<div class="pname" style="margin-top:1.1rem;">{name}</div><div class="muted">{p["active"]} · {p["size"]}</div>',
                        unsafe_allow_html=True)
        with c3:
            st.markdown(f'<div class="price" style="margin-top:1.1rem;">₹{p["price"] * qty:,}</div><div class="muted">Qty {qty}</div>',
                        unsafe_allow_html=True)
        with c4:
            st.write("")
            st.button("−", key=f"dec_{s_name}", on_click=on_dec_product, args=(name,), use_container_width=True)
        with c5:
            st.write("")
            st.button("+", key=f"inc_{s_name}", on_click=on_add_product, args=(name, "cart"), use_container_width=True)
        with c6:
            st.write("")
            st.button("Remove", key=f"rm_{s_name}", on_click=on_remove_product, args=(name,), use_container_width=True)
    n, value = cart_totals()
    st.markdown(
        f'<div class="total-card"><div class="lbl">Cart total ({n} items)</div><div class="amt">₹{value:,}</div>'
        '<div style="font-size:0.85rem;">Checkout is not part of this prototype.</div></div>',
        unsafe_allow_html=True,
    )
    st.button("Clear cart", key="btn_clear_cart", on_click=on_clear_cart)


# ----------------------------------------------------------------------------
# 5-UNIT DSMA ANALYTICS & BI DASHBOARD PAGE (CIA 4)
# ----------------------------------------------------------------------------
def page_analytics_bi():
    page_banner(
        "5-Unit Digital & Social Media Analytics Dashboard",
        f"Simulated GA4 & UTM Attribution: source={UTM_SOURCE} · medium={UTM_MEDIUM} · campaign={UTM_CAMPAIGN} | Session Telemetry, Campaign Insights & FY 25-26 BI",
    )

    t1, t2, t3, t4 = st.tabs([
        "1. Simulated GA4 & UTM Funnel (Unit II & III)",
        "2. Sales & Feature BI (Unit I & II)",
        "3. IG Campaign + Social & NLP (Unit I & III)",
        "4. Ethics, DPDP & Strategy (Unit IV & V)",
    ])

    # --- TAB 1: SIMULATED GA4 & UTM TELEMETRY ---
    with t1:
        st.markdown('<div class="section-title">Simulated GA4 Event Stream & UTM Acquisition Funnel</div>', unsafe_allow_html=True)
        n_quiz = count_events("routine_quiz_complete")
        n_faq = count_events("ingredient_faq_expand")
        n_cart = count_events("routine_add_to_cart") + count_events("add_to_cart")

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Simulated Events", len(st.session_state.events))
        m2.metric("Quiz Completions", n_quiz)
        m3.metric("FAQ Expansions", n_faq)
        m4.metric("Cart Additions", n_cart)

        funnel_df = pd.DataFrame({
            "Stage": ["1. Page Views", "2. Quiz Completed", "3. FAQ Expanded", "4. Added to Cart"],
            "Events": [max(1, count_events("page_view")), n_quiz, n_faq, n_cart],
        }).set_index("Stage")
        st.bar_chart(funnel_df, color="#111111")

        if st.session_state.events:
            ev_rows = []
            for e in st.session_state.events:
                row = {"event_name": e["event_name"], "timestamp": e["timestamp"]}
                row.update(e["params"])
                ev_rows.append(row)
            ev_df = pd.DataFrame(ev_rows)
            st.dataframe(ev_df, use_container_width=True)
            st.download_button(
                "Download Simulated GA4 Session Log (.csv)",
                ev_df.to_csv(index=False),
                file_name="simulated_ga4_utm_events.csv",
                mime="text/csv",
                key="dl_live_csv",
            )
        else:
            st.info("Interact with the Routine Diagnostic or Shop tabs to generate simulated GA4/UTM events.")

    # --- TAB 2: SIMULATED SALES & FEATURE IMPACT ---
    with t2:
        st.markdown('<div class="section-title">FY 2025–26 Sales & Diagnostic Feature Impact (2,886 Orders)</div>', unsafe_allow_html=True)
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Total Orders", "2,886")
        k2.metric("Net Sales", "₹26,71,419")
        k3.metric("Overall AOV", "₹925.65")
        k4.metric("Return Rate", "10.50%")

        feat_df = pd.DataFrame({
            "Storefront Feature": ["Custom Routine Builder", "AI Skin Analyzer", "None (Standard Browse)", "Express 2-Hr Delivery"],
            "Orders": [163, 179, 2372, 172],
            "Net Sales (INR)": [192642.12, 178503.26, 2169127.07, 131146.46],
            "AOV (INR)": [1181.85, 997.22, 914.47, 762.48],
            "Return Rate (%)": [11.66, 8.94, 10.62, 9.30],
        })

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Average Order Value (₹) by Feature Used**")
            st.bar_chart(feat_df.set_index("Storefront Feature")["AOV (INR)"], color="#111111")
        with c2:
            st.markdown("**Return Rate (%) by Feature Used**")
            st.bar_chart(feat_df.set_index("Storefront Feature")["Return Rate (%)"], color="#666666")

        st.dataframe(feat_df, use_container_width=True)
        st.markdown(
            '<div class="pcard"><span class="muted"><b>Key Finding:</b> <code>Custom Routine Builder</code> lifts AOV by <b>+29.2% (₹1,181.85 vs ₹914.47)</b>, '
            "but suffers the highest return rate (<b>11.66%</b>) due to unguided active stacking. Meanwhile, <code>AI Skin Analyzer</code> lowers returns to <b>8.94%</b>. "
            "Our Routine Diagnostic merges both: multi-step bundle AOV with hard-coded active safety locks.</span></div>",
            unsafe_allow_html=True,
        )

    # --- TAB 3: INSTAGRAM CAMPAIGN + SIMULATED SOCIAL & NLP ---
    with t3:
        st.markdown('<div class="section-title">Instagram Professional Dashboard (@minimalist.revamp, last 30 days)</div>', unsafe_allow_html=True)
        d = IG_DASHBOARD
        d1, d2, d3, d4, d5 = st.columns(5)
        d1.metric("Views", f"{d['views']:,}", d["views_delta"])
        d2.metric("Viewers", f"{d['viewers']:,}")
        d3.metric("Follower Views", f"{d['follower_views']:,}")
        d4.metric("Non-follower Views", f"{d['non_follower_views']:,}")
        d5.metric("Profile Visits", f"{d['profile_visits']:,}")

        nf_share = round(d["non_follower_views"] / d["views"] * 100, 1)
        reel_share = round(d["views_by_type"]["Reels"] / d["views"] * 100, 1)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Views by Content Type**")
            st.bar_chart(pd.Series(d["views_by_type"], name="Views"), color="#111111")
        with c2:
            st.markdown("**Interactions by Content Type**")
            st.bar_chart(pd.Series(d["interactions_by_type"], name="Interactions"), color="#666666")

        st.markdown("**Latest Content (30 days)**")
        st.dataframe(pd.DataFrame(d["content"]), use_container_width=True, hide_index=True)

        shots = [
            ("ig_views_interactions.png", "Views & interactions by content type"),
            ("ig_interactions_profile.png", "Interactions & profile visits"),
            ("ig_latest_content.png", "Latest content (30 days)"),
        ]
        shots = [(os.path.join(IG_ASSETS, f), cap) for f, cap in shots if os.path.exists(os.path.join(IG_ASSETS, f))]
        if shots:
            with st.expander("Dashboard screenshots", expanded=True):
                for col, (path, cap) in zip(st.columns(len(shots)), shots):
                    col.image(path, caption=cap, use_container_width=True)
        else:
            st.caption("Add the dashboard screenshots to an `assets/` folder next to App.py to display them here.")

        st.markdown(
            f"""
            <div class="pcard">
              <p class="muted"><b>Reach is discovery-led:</b> {nf_share}% of views came from non-followers ({d['non_follower_views']} vs {d['follower_views']}).</p>
              <p class="muted"><b>Reels carry the account:</b> {reel_share}% of views and the largest share of interactions (22 of 37).</p>
              <p class="muted" style="margin-bottom:0;"><b>Stories and Live are unused:</b> 0 views and 0 interactions in the last 30 days.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="section-title" style="margin-top:1.4rem;">Campaign Performance Tracker (@minimalist.revamp)</div>', unsafe_allow_html=True)
        with st.expander("Enter / Update Instagram Insights from Professional Dashboard", expanded=False):
            a1, a2, a3 = st.columns(3)
            st.session_state.ig_actual["posts"] = a1.number_input("Posts & Reels", min_value=1, value=st.session_state.ig_actual["posts"])
            st.session_state.ig_actual["reach"] = a2.number_input("Accounts Reached", min_value=0, value=st.session_state.ig_actual["reach"])
            st.session_state.ig_actual["profile_visits"] = a3.number_input("Profile Visits", min_value=0, value=st.session_state.ig_actual["profile_visits"])

            a5, a6, a7, a8 = st.columns(4)
            st.session_state.ig_actual["int_reels"] = a5.number_input("Reel Interactions", min_value=0, value=st.session_state.ig_actual["int_reels"])
            st.session_state.ig_actual["int_posts"] = a6.number_input("Post Interactions", min_value=0, value=st.session_state.ig_actual["int_posts"])
            st.session_state.ig_actual["int_stories"] = a7.number_input("Story Interactions", min_value=0, value=st.session_state.ig_actual["int_stories"])
            st.session_state.ig_actual["int_live"] = a8.number_input("Live Interactions", min_value=0, value=st.session_state.ig_actual["int_live"])

        ig = st.session_state.ig_actual
        interactions = ig["int_reels"] + ig["int_posts"] + ig["int_stories"] + ig["int_live"]
        er_pct = round((interactions / ig["reach"]) * 100, 2) if ig["reach"] > 0 else 0.0
        visit_pct = round((ig["profile_visits"] / ig["reach"]) * 100, 2) if ig["reach"] > 0 else 0.0

        ik1, ik2, ik3, ik4 = st.columns(4)
        ik1.metric("Accounts Reached", f"{ig['reach']:,}")
        ik2.metric("Total Interactions", f"{interactions:,}")
        ik3.metric("Engagement Rate", f"{er_pct}%")
        ik4.metric("Profile Visits (rate)", f"{ig['profile_visits']:,} ({visit_pct}%)")

        st.markdown('<div class="section-title" style="margin-top:1.2rem;">Simulated Social Benchmark (2,835 Posts) & CIA-2 NLP Audit</div>', unsafe_allow_html=True)
        plat_df = pd.DataFrame({
            "Platform": ["Instagram", "LinkedIn", "YouTube", "X", "Facebook"],
            "Posts": [1252, 262, 460, 335, 526],
            "Avg Engagement Rate (%)": [3.42, 3.02, 2.51, 1.19, 1.18],
            "Total Link Clicks": [6088658, 297091, 562039, 74839, 456760],
        })
        nlp_df = pd.DataFrame({
            "Metric": ["Sentiment Polarity", "Purchase Intent (/10)", "Net Promoter Score", "Trust Score (/10)"],
            "v1 (Original PDP)": [0.18, 5.4, 12, 4.8],
            "v2 (Routine Revamp)": [0.46, 8.2, 48, 8.7],
        })

        p1, p2 = st.columns(2)
        with p1:
            st.markdown("**Simulated Platform Engagement Rate (%)**")
            st.bar_chart(plat_df.set_index("Platform")["Avg Engagement Rate (%)"], color="#111111")
        with p2:
            st.markdown("**CIA-2 Multi-Tool NLP Audit: v1 PDP vs v2 Revamp**")
            st.bar_chart(nlp_df.set_index("Metric"), color=["#999999", "#111111"])

        camp_df = pd.DataFrame({
            "utm_campaign": ["organic", "FESTIVE_RADIANCE_25", "NEWYEAR_SKIN_RESET", "GLOW_MONSOON_25"],
            "Social Posts": [1354, 496, 482, 503],
            "Ad Spend (INR)": [8747049.69, 3230690.10, 2664759.92, 3454743.98],
            "Link Clicks": [3536303, 1267408, 1385661, 1290015],
            "Orders": [1396, 584, 460, 446],
            "Net Sales (INR)": [1320361.86, 513278.36, 454407.20, 383371.49],
            "Return Rate (%)": [10.24, 12.33, 10.22, 9.19],
        })
        st.markdown("**Cross-Sheet Campaign Attribution (`Social_Media_Clean` ⋈ `Sales_Clean`)**")
        st.dataframe(camp_df, use_container_width=True)

    # --- TAB 4: ETHICS, DPDP ACT & STRATEGIC RECOMMENDATIONS ---
    with t4:
        st.markdown('<div class="section-title">Unit IV: Digital Personal Data Protection (DPDP) Act & Ethical Governance</div>', unsafe_allow_html=True)
        st.table(pd.DataFrame({
            "Compliance Pillar": [
                "Data Minimization (DPDP Act 2023)",
                "Telemetry & UTM Transparency",
                "Dermatological Safety Overrides",
                "AI Sentiment Bias Mitigation",
            ],
            "Implementation in Routine Diagnostic": [
                "Collects zero PII—no names, emails, phone numbers, or facial images are requested or stored.",
                "Simulates anonymized GA4 micro-conversion schema and UTM attribution locally in session state.",
                "Blocks Retinol + AHA/BHA stacking and locks Beginners/Sensitive profiles into gentle actives automatically.",
                "Cross-validated LLM sentiment outputs across Gemini & ChatGPT and audited with synthetic buyer personas.",
            ],
        }))

        st.markdown('<div class="section-title">Unit V: Data-Driven Recommendations</div>', unsafe_allow_html=True)
        st.markdown(
            """
            <div class="pcard">
              <p class="muted"><b>1. Replace Static PDP Bundles with Guided 3-Step Diagnostics:</b> Captures the +29.2% AOV lift of multi-product routines while eliminating the 36.6% return cluster driven by wrong active concentrations and irritation.</p>
              <p class="muted"><b>2. Prioritize Instagram Reels & Educational Carousels:</b> Instagram delivers a 3.42% engagement rate and 81.4% of all social link clicks, outperforming Facebook (1.18%) and X (1.19%) by nearly 3×.</p>
              <p class="muted"><b>3. Surface Purging & Layering FAQs Before Checkout:</b> Captures micro-conversion intent (<code>ingredient_faq_expand</code>) and lowers post-delivery anxiety.</p>
              <p class="muted" style="margin-bottom:0;"><b>4. Separate Boosted Organic from Unpaid Organic UTMs:</b> Enforce distinct <code>utm_medium=paid_social</code> vs <code>organic_social</code> tags to prevent ROAS distortion in attribution tables.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ---- header, announcement bar and real navigation ----
active = st.session_state.page
n_items, cart_value = cart_totals()

nav_css = "".join(
    f'div.st-key-nav_{i} div.stButton > button {{ border-bottom: 2px solid #111111 !important; font-weight: 700 !important; }}'
    f'div.st-key-nav_{i} div.stButton > button p {{ color: #111111 !important; }}'
    for i, pg in enumerate(PAGES) if pg == active
)
if active == "Cart":
    nav_css += "div.st-key-nav_cart div.stButton > button { background: #111111 !important; }" \
               "div.st-key-nav_cart div.stButton > button p { color: #FFFFFF !important; }"
st.markdown(f"<style>{nav_css}</style>", unsafe_allow_html=True)

st.markdown(
    '<div class="announce">Routine Diagnostic · Find your safe starting routine in four questions</div>'
    '<div class="site-header"><div class="wordmark">minimalist<small>student prototype</small></div></div>',
    unsafe_allow_html=True,
)
nav_cols = st.columns([0.7, 1.1, 1.5, 1.7, 1.1, 1.2, 1.4])
for i, pg in enumerate(PAGES):
    with nav_cols[i]:
        st.button(pg, key=f"nav_{i}", on_click=go, args=(pg,))
with nav_cols[6]:
    st.button(f"Cart ₹{cart_value:,} ({n_items})", key="nav_cart", on_click=go, args=("Cart",))
st.markdown('<div style="border-bottom:1px solid #F0F0F0;margin:0 0 1.2rem 0;"></div>', unsafe_allow_html=True)

# ---- page body ----
{
    "Shop": page_shop,
    "Best Sellers": page_best,
    "Skin & Body Care": page_care,
    "Routine Diagnostic": page_diagnostic,
    "Track Order": page_track,
    "Analytics BI": page_analytics_bi,
    "Cart": page_cart,
}.get(active, page_diagnostic)()

# ----------------------------------------------------------------------------
# SIDEBAR: SIMULATED GA4 EVENT MONITOR
# ----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## Simulated GA4 Event Monitor")
    st.caption(f"UTM: `{UTM_SOURCE}` / `{UTM_MEDIUM}` / `{UTM_CAMPAIGN}`")

    n_quiz = count_events("routine_quiz_complete")
    n_faq = count_events("ingredient_faq_expand")
    n_cart = count_events("routine_add_to_cart")

    c1, c2, c3 = st.columns(3)
    c1.metric("Quiz", n_quiz)
    c2.metric("FAQ", n_faq)
    c3.metric("Cart", n_cart)

    st.markdown("#### Micro-conversion funnel")
    quiz_to_cart = (n_cart / n_quiz * 100) if n_quiz else 0.0
    faq_assist = (n_faq / n_quiz * 100) if n_quiz else 0.0
    st.markdown(
        f'<div class="pcard"><span class="muted">Quiz → Cart rate: <b>{quiz_to_cart:.0f}%</b><br>'
        f"FAQ opens per quiz: <b>{faq_assist:.0f}%</b></span></div>",
        unsafe_allow_html=True,
    )

    st.markdown("#### Event stream (latest first)")
    if not st.session_state.events:
        st.markdown('<div class="muted">No events yet. Interact with the app.</div>', unsafe_allow_html=True)
    else:
        for e in reversed(st.session_state.events[-12:]):
            params = ", ".join(f"{k}={v}" for k, v in e["params"].items())
            st.markdown(
                f'<div class="event-row"><b>{e["event_name"]}</b><br>{e["timestamp"]}<br>{params}</div>',
                unsafe_allow_html=True,
            )

    st.button("Clear event log", key="btn_clear", on_click=on_clear_logs, use_container_width=True)

# ----------------------------------------------------------------------------
# BRAND PILLARS + EXECUTIVE SUMMARY FOOTER
# ----------------------------------------------------------------------------
st.markdown("---")
st.markdown(
    """
    <div class="section-title">Why this diagnostic exists</div>
    <div class="pillars">
      <div class="pillar"><b>Transparency</b><span>Every active and its percentage is shown, with what it does and how to start.</span></div>
      <div class="pillar"><b>Efficacy</b><span>Strength is matched to your experience, so the routine works without overwhelming skin.</span></div>
      <div class="pillar"><b>Affordable</b><span>A budget check with a start-small fallback, so the cost never blocks the first step.</span></div>
      <div class="pillar"><b>Only the best</b><span>Safety-first logic: no stacked exfoliants, purging guidance and layering rules built in.</span></div>
    </div>
    <div class="exec">
      <div class="step-label">Executive summary & DPDP Act 2023 notice</div>
      <p style="margin:0.4rem 0 0 0;">
      Visitors who read an ingredient page and leave are not low-intent. They are hesitating over what to buy,
      how strong it should be and whether it will clash with something they already use. This diagnostic answers
      those questions in one place and replaces choice overload with a single safe routine. Each step is captured
      as a simulated GA4 micro-conversion (<code>routine_quiz_complete</code>, <code>ingredient_faq_expand</code>,
      <code>routine_add_to_cart</code>) with UTM campaign attribution. In compliance with India's Digital Personal Data
      Protection (DPDP) Act 2023, zero personally identifiable information (PII) or facial images are collected.
      </p>
    </div>
    <div class="disclaimer">Student prototype for MBA561B (CIA 4 Capstone). Not an official Minimalist tool and not affiliated with the brand.
    "Site price" = seen on beminimalist.co (smallest size); "Indicative price" = estimate, verify before use.
    GA4 telemetry, Track Order records, and FY 25-26 BI datasets are simulated for academic analysis.</div>
    """,
    unsafe_allow_html=True,
)