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

    /* Minimalist studio product stage (matched to beminimalist.co studio grey #EAECEE) */
    .pimg {
        background: #EAECEE;
        border-radius: 10px; height: 235px; display: flex; align-items: center;
        justify-content: center; margin-bottom: 0.8rem; overflow: hidden;
        position: relative; border: 1px solid #E4E6E8;
    }
    .pimg img, .pimg svg {
        transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1);
    }
    .pcard:hover .pimg img, .pcard:hover .pimg svg {
        transform: scale(1.04);
    }
    .pimg img { height: 222px; width: auto; max-width: 92%; object-fit: contain; }
    .pimg svg { height: 212px; width: auto; }
    .hero-banner-wrap {
        border-radius: 12px; overflow: hidden; margin-bottom: 1.25rem;
        border: 1px solid #E6E6E6; background: #F5F7F9;
    }
    .hero-banner-wrap img {
        width: 100%; display: block; max-height: 280px; object-fit: cover; object-position: center;
    }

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

# Embedded real product photography (extracted from beminimalist.co Best Sellers & Hero)
HERO_BANNER_URI = "data:image/jpeg;base64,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X51invCOkqBFX/BUvzrE+CpfnWJ3g6SoEVf8FS/OsT4Kl+cYneDpK6oiLndAiIgIiICIiAiIgIiICIiAiIgIiICJgJgICJgJgICJgJgICJgJgICJgJgICJgJgICJgJgICJgJgICJgJgICJgJgICJgJgICJgJgICJgJgICJgJgICJgJgIGAmAiIGAmPBEQEREBERAREQERU1K2ta6f1yWJ4MpMIjaQWs7gfEoKlMBeVQKh1JK2lkZHOWERvkaXNa7GxIBGRnuyPeFb9ORX+n0rQw6prKOrvDY8VU9FGY4Xvz1a07gYx+odEF1RU1a2sfQyNoJY46g45HSty0b949yqBnA5uvfhBFQwMqnqW1rpqc0ssTIxJmYPaSXNx0Hgf6+RqUBFTFtb8Kh4li9T7LBj5Tz8+eufDCqVAIqanbWtqKg1MsT4i8diGNILW47/E5/r3CpQQ2T6FFFIbIiJoFAhRRBDAT6FFEEMJ0UcBEENlFEQQUURBDYKHduFMiAoKKIChsoogIiKBDfwTfwUUUgiIgbKGyiiCGUyooghkJlRRDQobKKIHemAiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgJhEQMBERAwiIgYREQEREDAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERB//2Q=="
EMBEDDED_PRODUCT_IMAGES = {
    "Salicylic Acid + LHA 2% Cleanser": "data:image/png;base64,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bJY/5Xd/93dPnjz5+c9//vDhw3x+roojokOHDi0VLF+zzsS6lAPbqViv1z/5yU/edtttjPgeOXLkzW9+89GjRz/+8Y//l//yXzgO5CIDY0y9Xr/llls+9rGPua7LZsKi1JYnxXY2cjmrEOLQoUOlUulf/uVf5ufnZ2dnfd8fGBhQSv34xz++7bbbRkZGcnj5ehQCWKf8idbx5L3OnSpCiN/7vd/jAO9973vf+973PillqVQyxszNzSmlfN//zd/8zQ996EPGmMHBwSAIuFqpVqvNz8/bDAIXnzmOc/ToUTY6tVrtt37rt8bGxs6fP/+BD3zgve9973333fenf/qnJ0+efPvb3/7yiBfWTR+LyIxcSH3AOCm5nta6XC7fdttt1113HRFxG9N9993Hq/s//sf/cBzn3Llzr3jFK/7wD//wrrvump2djaLo+9///rlz55jV5rvf/a5S6t3vfvcHP/jBv/qrv/qbv/mbUqlULpfn5uY+/elPcwz513/91x/84AfvuOOOPXv2XHXVVaOjozfffPODDz74iU98gt3SjbjxIihA9tHY0tdqtXe9610//OEPv/SlL7373e/mKnKt9czMDACcPn36lltu+a3f+q0HH3zwkUce4QJlrfXx48d///d//y1vecu3v/3tv/zLv3zf+9535513PvbYY7feeutHP/rRv/mbv3nrW99qB7SxEUmSZGxs7L777rvrrru01q9+9auJaHx8PBt5bshB50B5ZZEWG6HxqrBhdhzn6quv/sVf/MWBgYEPf/jDWR+eCxVvuummN73pTZs2bWo0GrZyad++fddff/3rX/96IcT+/ftf9apX1ev1iYmJSqXyC7/wCwDA1Sg278BOw7//9//+k5/8pOM4//W//leOP0+dOpXtwO8RRhanyBUf5gLLFSSZ6+G+pNUhfcWR+qRmbNafB6REUfSOd7zjwx/+cLVazeYJXdcNgoBjSJsH55ITrgNgmMGmGXfu3Hn+/Pm/+Iu/CILg4x//OHdB8WQ+ji0//OEP/7f/9t9OnDgxNja2b9++MAx/53d+J1evXCSSzY1iyj5TJNPrt0fV7aquhn9wgT2/gjpcZQ75ENHEiUKxffv27du3C4LJibM6ihvVWnV2DrSpzs65UjlCVmfndBRTokGb2tx8bW5eAuoors3NKxRoaO78zNbRzZ/4+P/vP/yH//D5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",
    "SPF 50 Sunscreen": "data:image/png;base64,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zeHDh7/3ve+9/e1vv+eee6655pq77757bm5uYmLin/7TfxoEwb333muMufXWW4no+eeff8973nP69AIqVkpFUepyichSMCOdUYBBhWGISgErQkBAZnoNaYIhHtT+X9j9y6IPa5VSu3fv/t73view7gsvvGCMef7551//+tfPzs4eO3bsT/7kTx599NFt27ZlWVav148cOWKtvfbaaw8dOiT4z5133nny5MkdO3bcfvvte/bsQcRTp049/fTTTh+88sorR44c2bJly8033yyDfw8dOuT7/q5du972trctLi4ePnw4CII777xT+lRfeeWVYRgKmCiVaN3JQ5cryhkly0aj0/kpBOvk7IiGf+c73/kLv/ALzHzVVVd95jOfueyyyyQieOWVVw4dOuR53uTk5MzMjDxXq1VBciYmJqQC8K677mo0Gp7n7d69e/PmzUS0ZcuW3/qt35qammLmN7zhDW9605tmZmbm5uZ+/OMfl0ql559/fvv27dddd9327dsrlcrMzMxll10mXxS3ccuWLVHU0J6sPVmbAZDi5e01EAU41F7gJia3CrTOr+jAZRDEFyvO+DxjzhQLG0KaJLbsKxbxf2h1hREMWGudpqkEh4uLi9PT01LQ4qgDMrJZcDpJHE9NTTUajTRNp6ensyxbXFwU4MFNJhQE0BhTLpcXFxcrlUoURY4pJJBzs9mUP2StNVlibZZmcd6lKI3SqJmkUZYYZtZiJBWCQmD1xmvedO01NwBqw66MwiLq0ayMB+fOw4UAWmtrWHSs/CjLIBGgZI3FE5Q1i+NYRqlLA6m8MCbLtNZJksi3pHgUERcXF4sDnZXKK+mcXxlFkUsPFiMLQZNyq69Ya5RGJfJFV5XQyzXOMWNe/uZ56xOsgFXQLsxoO4Bu0BYqVhq0h5YypwlcOOfawbkxIxL+uTBSNq4wCSQglIO75jGisQRyFsjBtRp0XxdgStIE8o4oOaVBiCSSf4LWFGmXscTCw8FZax45j7tPsDqb1xo0gxJ0uWjeHdONm5GVjqKoXC67tZEVFWhI2o7Im4IrOE6py+K4mFOyyTK+mpllELqrNpFZ8a4+VXLK0GqJIp8RgegWAqdsOoRgZAScDdMEq44Rink2wXlEGoTVrz30A42KAUmeJdXrJg6IpXDwn8ssi8KXnSo/invhFkakR6yPC3cloyin1Gg0RE84VeH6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",
    "Vitamin B5 10% Moisturiser": "data:image/png;base64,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BABmJzEOpR/vmgR69WRiQLLm9pPrf0+xe4EQYteuXbfffnu5XD516tTb3va2YrF48cUXHzlyRGu9e/fua6+9NgzD9evX12q1er1+5ZVXHj58eGRk5LLLLpufn8/n80QUhiHPulJqy5Ytr371qyuVyvz8/BVXXME6/M1vfjMRHTt27H3ve9+DDz7IN3z22WePjo4qpV566aX5+fnp6ek4ji+++OI3velNYRgqpZh09KqrrpqamuL1fezYMWPMO97xjiuvvDKfz8tGkMrlJVFKmVQCtGv6NJpgikG6NvK3fud3VnXuXXFOE/LF4jJouTZvfn7e87xt27aVSqXp6elSqbR58+YoijZv3rxjx4477rjj8ssvf+KJJy688ML5+fnHHnvsTW9606OPPlqr1S688MLnnntu586dk5OTQoh77rnn/PPPf+qpp06ePLljx46RkZFCocDR26effvqcc84plUq7du265JJLRkZGgiBYt27dueeee8EFF6xbt27r1q0nTpw477zzXnrppfPOO2/nzp3btm0LgmDTpk25XG7Dhg0jIyPr1q3btGnThg0bCoVCqVTauXNnEAS+75977rkAYAxpreM4Viqp1arV6nxUr0ZRHQlQCAA8a+u2LWft0JS2g05DE0CAhCT6yNJckuHVT/ubJRuoNpAoCIhodHTU87zAlx2FoFvCINcGcRuMjDvg/pO1vVJqZmamWCzm8/mDBw+ec845vOla9hBbIm0TeW2lgDUzM0RrtiMF8w1w51tmmuScQWstckY5N9OJooh73rLZGIZhkiRJkjKSzM3NzJw6cXL6eGXmVL1eEYZAoEB55dVvfs1rL0tIGAJCKcAgkCADaIC8PshNV6HuYKWSQUh04Pbp3zBkZhDbKcztRGA3GpYVRJyYmOBNd/v27dZZYOGw9nyGgZedi/n5ebfRittsb//+/azPoyjidc9pZHNzc5VKxe26att2cfkp35stOXLjh40wkpKIafaKkLlCyS534c4oidWjtxXdnMAVmX6np4zQgMy5wLaxQALSAGn2Tu+eNbYHjTWjXOVhQQiu8SCiRx555Mc//nEYhvV6fWpq6vDhwydOnNi7d2+9XudWcwcPHjx69OjBgwcPHDhQqVR2794dx/HMzMzU1NRjjz3GbRJ/9KMfJUny3HPPHThw4ODBg3Nzcw8//PCePXv4WlxqXq1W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Xazta5gI1wnQcgJ6EhAMUMcR45i+EGJqamrTpk1f/vKXf/d3f/ev//qvS6XS9PR0rVar1WpxHD/88MP333+/lPLZZ5+9/vrr3//+9wdBsG3bNt/3v/GNb/i+f/z48X379v3SL/3Sj3/84wcffPCGG254xzveQYRTU1N/8Ad/IIR4z3vec8899/3xH/+xSpKwXj85dfzggRdr1epdd931N3/zN+Vy+eMf/5Wvf/3rpdLIb/7mb372s5/N5f0kMb7vx3FkA4au/zlU5OanmSboph7GxsZ++7d/+0c/+tHv/M7vbN68+S1veQsbB/fee2+tVnv55ZdvvfXWKIo2bNjwR3/0Rw8//PDc3Nw3vvGNKIruvPPOT3/6088888xjjz32wQ9+8Ktf/WqSJL//+7+/e/fuY8eOXXPNNceOHRsbG7v55psffvjhKIrYM5ybm3vwwQe11n//93//kY985K1vfWu5XH7nO99Zq9V+4zd+IwiCJEmklEqpIAjaaxEzmPFPhaCXBLg16j1CNbypr1u37o1vfOPTTz/9yU9+slQquWCiEGLLli0333zzpz/96bGxsb1798rGa3x8/HWve93nP//5W2+9NQzDr371q1//+tdHRkaeeOKJ2267bWJi4hvf+MbnPve53/u934uiuu9LVuNxHAshCoXCq171qr/7u1u1TsbGxi666CKt9datW6HBTSeEIAKltCUqc1sfwRB0yB52TeC0F11ADvjDOI5vvvnmN77xjdddd50QIpfLCSHy+TxDOvl8nvEZxovA4RCcnJxkS01rPTo6amdodnZWCOH7fr1eX79+fa1W01qz9WCNwVtuueWmm266//77v/e979k7kR5qrV9++WVrMTDc5ApB7y67PxWC5tQaYywbYI8SVZ5aRBwbG/vCF77AHmAQBLlczvJK1ut1ngZexHyeer3O0K8tFGfct1QqIeJ1111XqVT++Z//ee/evZ/97Gc3btzILENBELCej6L6//gfH3j22WcZNRJCJEl0yy231Ov1mZmZ6elpdlOllADo+4HtmGzd0WGjsPOGUwg6VvhmQj5JknziE5+YmJhgMEdrvXHjRm6otX37dpaJs846iyGjLVu2lMtlKeXIyAi7/uzZK6VGR0dZB0xOTpbL5WuuueZjH/vYn/zJnwgh3vnOd+7duzeKomKxODEx4Xne1q1bx8bGbrnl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",
    "Niacinamide 10% Face Serum": "data:image/png;base64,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933OebVaRcZRlKvWetmyZVgmqFarq1atOuuss8yoaKVSwfgf0wGzN80kC6igOHdgL/AzK+7GdpNC9D/qBu6gtokL4MRZfzNG/IfaRmUKAea6GxpS7PzBg4jd/njEjSqgsfV931hgz/NgbOHOKASiC0h4qZRyXReLBUao5lmJRMLEodhqBrXGJExE0VpMsKx5hjDcHzOBIV5NPGRQm+tGw5DP57HfF5kp7f152PaPTgQTNszpUTxm8yECPvgwM0aCUKM9YoDBh/mOZgaDFYxR0EOZ5mNMRCfoJ5gJccCxpAR/8Rd/8V//9V+f/vSnc7nc008//Ytf/KJarVYqlf7+/v/8z//E6u2DDz6INgD1A6w1U+jafd8PwxChAhQt5xxT+UqlgsXiYrFobL4QAkWOUYshQVVKZTIZAOjs7Dxw4EAikWhra9NaZzIZ3I67e/fuSqViSE3rewwbZgf1yMFsdjDGDLz2ta/t6+vbvHnza1/72iuuuKJUKhUKhRUrVmzfvp1SeuONN6bT6ccee+y5557bsmVLGIYf+tCH7rrrrhtuuCGfz3/5y1/+7ne/+6UvfekjH/nIT3/60zVr1px//vnNzc39/f2U0oGBgWKxeNFFF4VheMMNN3R3d3/84x8vFouFQmHHjh24oHn//v3f+973brvttn/5l3/p6el5xzve8YUvfOHHP/7x//pf/+ull17q6OjwPO+kk0564IEHXnrpJcwa5s/vevWrXx3VDgjEhA1WU0k9kngixgST0f3zzjvvDW94w+rVq//xH/+xp6dn1apVyWTyjjvu4Jy3trb29/fv37//jW984+tf//pSqYRdv9lsNgiCwcHBuXPnvv3tb+/o6HjkkUeEEL7v33vvvT09PY899tgtt9zyk5/8JAiChx9+GGO6Uqm0f//+TCZz7bXX3n333Y8++uhtt922bt26NWvW/PznP0fiWtd1Tz31VELIJz/5ySuuuCKdTi9dunRwcHDNmjVNTU34p3POOQf5iwzF2jjzLY235JwIlgAXSkpAHkp96K1hF154IQB88YtfBIBdu3b19PS85z3vWb16dXt7O6V06dKlnPN0Or1nz553vetd2PgVBEEikcBh4c9+9rO//e1vV65cuXfv3ocffvid73znT3/609WrV3d1dTU1NS1btmzPnj0IGBeLxe3bt3d2dv7Zn/0Z5/wDH/jA7bfffsUVVzzwwANXX331hg0bTjrpJELImjVrkAelvb19xYoVBw8ePP/888vl8oUXXtjS0nLBBRcgMYrneZVKBXcdxMiICCFKASERbKCU0opQSkFTOU1MJVOME0RKQAihGiilCc9BnKDhziiEAZLJZLVaRd5wbAIzrWPY7It8AGYeyMSG9g3zSUwxMJtIpVIYyuFr4jtiTkgIKZfL6XR6aGiora2tUCgg6oARJYIQGFdiUImhIgYcQVAVQiDHnVShRk5LCyfQWn/3O98hRDc3N3XOaV+46NSLL7pkxcpV06gEMzowRNgH43As65k5cPwBk3jsCEINMKsNMEq3t+aiyLHgi2VizB5ReAgVI80M6lypVHIcp1QqofaYgG54eBihC8QnsM5kL9UIwzAWFcbCw/qGWJjWSbQZrQRmQTpK3azENlNgmMvZI4KYmGEvOWIGGOSbLTNKqbvuumtoaIhznslkUIpYg25pafne9773u9/9zkwcP/PMM6hShUKhUCjgO37zm9/s7+/3fX///v133333/fffn8vlHn/88c2bN997772IR2E9swFOWjNRM2Ei/ZixBPbuWbTbsWX32DyCuI2Big1aDLU+A/yVUtrc3Lxhw4ZSqfTLX/7y05/+9HXXXXfgwAFK6a9+9auf/exne/fuLRaLhJBbb721UChorW+66SbG2MMPP7xly5ZbbrmFELJgwYLly5c/9NBDvu8vXLhw5cqVd9xxR1tb27x581atWvXcc8+hvUFTMUF+OHP0YEYrAbpnwwVhysQYyqGPQM3A2hJW/dE449NNW4CpPgghOjo6+vv7Tz/99L6+vvPPP3/u3LlNTU0DAwO9vb0YXgghrrjiil/84hf4YDT+Z555JmpVV1fXtm3b9u7d29LS8utf//rZZ5+95ppr9u3bRykdHBy84IILUOHq28vs/peXkSidoIEhigRDP6z9YHiIfsG2ChgNmO5yxG7RlyNwhAYf50d3797d2dn59NNPd3V1+b6/ZMkSxti6detSqRR6ga6urqGhoZ6enkWLFjmOUy6X0ZuUy+VkMokQExafduzYsXjxYsQN8/m867qlUiEIAoSxNUhCUPYSKKOUgqRCiO/87//tOCybbenobFu46NQ1F796+VkrlYTZ9rIGN0z28AdcPIVytZdSY7iHWoJRIYZmsbXFaAwwVli4cGEYhpdeeim+GtaHVq1aZQ8pZ7PZ9vZ21CqElrXW2Wy2UCigvVm+fDljbMmSJVhRxK5GbF5CcoIgCBgnpuVcT8L3wQmVHRinfkh3YOpyKF07SjcgPCaN+L22kHB0Oh2sgWW0CmioTS0Aj/i+ffsKhYIQoq+vD9UCAZ++vj48/U1NTf/+7/+ezWYffPBBTC9/8pOf3HDDDel0GgCwWW379u3Dw8P4soYA3YIHlLFMsWH12exg2m6Y11UqlXQ6vXHjRt/3b7zxRqXUgQMH7rvvvv/6r/+6//77n3/+eWQmuPfee7HbQErpeV5vb293d/fcuXMJIT/5yU9aW1s3b95cqVQ6OztN6wPU0WDNUHj++BZzQ8i2fmrd87yzzjrrqaee6u7ubm1tffHFF88444x8Pp9IJJLJJIYUaA8SiUSlUgEA7CozU2m/+c1vgiC49957t2/fjo1PUMdVMxMQ4mMvJjh6FQrDMoTRxrp1637/+99fcskl/f39d9xxx6WXXorh4Zw5c7Cs8PTTT69YsQKXG1144YVBELS2tra0tHzoQx8qFArve9/70G2dd955lUqpVCpFIeoot3FNGzTMkIWYJ5YSwPg93QZdOOecc5YvX04IedWrXoUjJUEQvOY1r4Fap8nFF19cKBTQyM+dOxcjAAwDsasAkxcMJkxrglRhvS7OnMWox6c7OFxji1UARPewzGjGkDETwV4Ez/OwJoQIhGkmM2tQUZkQ1TDruuubSmbUypvj2RKMd+gb3m+SRjOUglLE9AEzTMNUC7VOdmwwCcMQ0wcDVJhU1tAejBeNzgaGM8hmmEgNVxmZQMEsPkZZmkZCU5tAvUHWLdQJ1CHHYdi55DgOkvij2xlXCTSdVYIGsjka8fN4tKXGemNtyRxrgyugmBEuNKbCmH3zgaUMCdEqoisDykCDNIhW9BQNRI+yI9shAmNMSdCUzSrBlOrZxKTn9fTosWKPLUK7VwwALAMAWo/TRla7L7qHzFqCaYocD0kpO57gY7j1eNWgCSYpGr7jNMYKHE7428RDwfWWwGa8nTjar+mBnkDYMwFE4ie4+GNeoF6W9Wl9PWvy+LaEAoxuNjKo0SvMbGfdwdQFpDHxmxJ2PWlqvTjHegQ6wcvOhL4SOiv1ydwOdeJJfVUQrEnk+vhjRk2n01nxH1L8Dddg1L/OIecLACZacnJilZIN+2/9QWkYMY03zAW1dmTTfGzPB5oEPbbpDIEd00AcoTk1rNeeijdgALY12BOPOMWGkBE+BcEDsPqhx6oFNZgETjjayUV90XnWEkz2hvju73//+3/6p3966qmnTGf6gQMH/vCHP0gpn3766R07dmDbGcLDOEiklOrr68OKMColYoIIAzuOY3QIQSQsDe/Zs+fb3/72/v37b7/99sceewwhZ9QtfHo+n8cGJJtcP7ZF45DGY1YJ4LCsNFIjb9u27Vvf+tbf/M3foAaEYfie97znda973fbt2//qr/7qsssucxwHpxKMtbj11lvPPffcrVu3omywAGiaWs2QMkoUu5mllD09PT//+c8PHDjwwx/+8F//9V9xUBU1oFQqrVu37v3vf7/duYRvd0zcjskU0TSKmS7kZ5999tZbb73uuuu+853vrF+/njGWzWY3bdqELYpoAwzJzQc/+MH29vZzzjkHDyIaiYGBgWw2i9MmlUqlUqnMmTMHm5VNrUhrPW/evCeeeALHFtavX3/TTTe95jWvueCC8/75n/+5p6fvLW95y/dv+t7cuXOxZc1uhcVVyKYBrmFCcSLsSj5iNxxBxw5PHFG67LLLvv71r7/hDW/4/ve/393d3dPTU6lU/uEf/iEMQ+StX7Zs2RNPPJFKpe65555yufyDH/xg+fLlH/vYx7q7u3fs2CGEeMc73nH33Xfncrk3vvGNn/vc5/L5/F/+5V8iF2YymVy6dOlb3/pWXH/wute97tRTT7366qv/4R/+4dJLL/3Rj35ULhfT6bTr8osvvjibzZomaSUBiOl5JISAVmN4C0ZjnYj7eNYdHI4lwMgOXYDruh//+MfDMFyzZk0qlfrwhz+Mnn5oaAiP8gsvvNDZ2fnd737X9/1Pf/rTOHyulHrmmWc2bdr0qU99ijH27W9/+61vfes111xzyy23DA8Pf/jDH06lUnfeeec3v/nN3bt3l8tlAMA+YyFEKpXauHEjACxfvvwrX/nKdddd9973vjeVSl1//fVtbW2GUMckBVZgSyezgHHWEkxKCdA4G1apOXPm/N3f/d2Xv/zlH/7wh5gggMVglUwm//qv/3r+/PlvfOMbH3roIbCqiMuXL3/zm9/80EMPSSnf//73SylvvPHG/fv39/f3f/rTn16yZInrup2dnUhwgXNtGC1ef/31+Xz+3/7t34aHh//+7z+HzKhoAxKJBLJf4aputPM20txwM840qsTUWwJ1pDwCtnVjcdZxnA9+8IOrV6++5ppr7BzP7KUwdEZmE56ZYjPiwTVn2EwMAHv37kV9KhQKOFiICSc2nR44cGDlypX33HNPa2vr448/3tLSksvlfvCDH5TLZexOAAAYu7+AAANQ+BEi6RsPMK2NBXyaNEC9Qv5Ok8fjBDEe94cfftjYAOS0NSgv+gXUHlP/NdV9lK4hrJNSXn755TfffPOTTz45MDBQKBTsx1NKi8Xi008//Y1vfOMLX/j7tra2L3zhCy0tLX/5//zF5s2bfd9Hkgo0WTV5Ey0BQIHWUoiI6p4S1EucbKcKCa7VBPYvhl0Sxo0NibY5A2mISJqtGw0lMi3u4JUaA3S6iNV84AMfeNvb3tbU1ISmmDF29dVXb9mypaOj40tf+lK5XJ4zZ86HPvQhHAdYunSpEKK5uRn7iZcvX75y5UpK6amnnjo8PCylbGpqeutb3zpnzpzvf//773znO3/0ox997nOfa2pqcl137ty5jz32WGtr64MPPsgYK5fL1157revy/v7+UqlUKpX+7u/+DlUEKa8BQIMCUht9Gf3wAv8FVF8htVK1NaukMZ+jQbpiEaUay4KmtVZ1jxkPmiSEGEFMA5kl/j8UFNTWSxv9PeSohk0OaA40zhmaxsAYPYW96BRqq0wxXcQHFAoF5LPHoWYMIzC8R/ZDQ3ChlMI5NYz7cO0V2huobUnGDmPcikQYAQCiidaa6OiDbdmy6Y477kgmPeZwz/NWX7jmkksuXf6qs5RS480iNpxSqqdyrX+wsRPY6aIpaWRX1LFaSkYiUzTj2C6MsJ2hksMIDq29seSGiQ6fgheiubkZO4xxgBAlmkqlkIcMSesxH8EOY+QxgRp3oT1Z5jgOkRo9gu/7aAZiNYgwlBjQSK2qVb9arUoZEqpBgY1kxwrc9QMz9a9s5GqyUIOFU4QoIndDCUE+bQWgldLTpwSvIBQyCydQAKgNxp0juynOlxlqQjzleD9eIxPlVSoVPD04/4oe2jzScJzir4axBgDCMMQ00EBDQggCTCvih1WMC0ks+NcacSdKmQYoFEZQnwCAUC1jnWoWKbIRua0oREcqzmqoFM7AcFprYVI6DFUYhob4X4ggDGUY+mEYMetIKY9JS4DMgzgghpyDNqMkPgBtAwoGD7FhsjGLz9CKoFTMTtNYW6mJP/BdzGMM8QU2mprx04iegqgaP0HNJdXkajRJKIn8iYZChTIndqyh1sZY38qglAB8nUi6wvd9HJtBiBO/45/CMBQiuh9vdtQ83UqAHGaHuSAYKY1RkGjbkaQIS0Fm1hjPsTk9yHCM95j2YrMpEaeL8JXN0w3HOjJdGN4JU4pEfcIQtVwuG4JMEZr0h2C7qa4NoIVCACUKoqeLIMyk0kFQ1VrrIDBsq7EeFrwf/2QEX6lUpIzkqoTEKTkcmEGdwB8MNTchRGlhyH6MvTkmLQFaclOERcmZINEMitQ7V8NGbPhNAABJ0u0XNBqAWoKjJnZeimqha7YdIEpVDM06Y0xK0CBhdCFHFMbiS2F2gOS8pVJp3759loCVEIFSIGVYm5FXUoZSaqWE1kTKMAylEGjho59lqIQMpNBShVoRDVJJ0CDxZ9AUiKrnVI54eKe49IenljFGanKilCoZ4jU1YY7NEm5yQhPW2X37CBkZHgL7ibHkym72NYRWBnaMQXiG7sq8uzmOthaamzE5ZgsDpVQpIISEUgKA0kKDFkIUSyNKAmitJIhQjRRyW7Zuig53ZN6VlKFSoJRQCnQUKiitCSqB1lJrAqCUlMZXmB4GlKzWimg0Qsh9McqAoacdNsYjGIZh2ksWCoUNGzYsW7as6+R5eKfB79AN17PIY3pm5jfM6KdZbYDyMJU6m+XKbhFANpNDVnvNc/HdsVhlx2iGTgvG9p3i+UXI0jTR4LIsXLuJ3iQMw5GRkd7e3miStRbbxyKAWBIY/S8UQOn67GAUUBrb2z5BS9WUKoGhFEFgx3XdXbt2Pfjggx3t7Zdddtlppy3NZrMG7EPLaSJzM/1jiGGMAFA5jIZhS4jRBluc5sqCtd+uocWynYipCNtQhPGyGCsYNMi+7ow5lCrEZHBYvVqt7ty5kzPXgBy4oMdIJ9bBbFxJ/YtrBaB0VKWMnjjGyJvvNR0COlbcRiem2h1gwu15Xlj1Dc/b5s2b165d29t74PTTT3/rW9+6atWq5uZmLNnhRLCZ7zS2AV/KOBFj26HGcmgsgUEI7DCwPtuuvzqxaBzVN7Zy28Rx9QqEuzRc161USsac/Pa3v1VKSZAmfPF9v1KpJBIujN2mPl5r69jDreodfP1zYyt4ptkSYLCN2wecGs8bflbHcVpb23t7+7///e9jCfjkk09evvysM88889RTT128ePG8efNQzIxBLWdTlFIpFSFUCAUAjsPqDaPpB7GBIz2Jyp3d7mGCg5hxNlm7lFIIwL9Tyo2iIJU+Y8xV/N57733yyScZY5oRrbHZUOI+FocxDOLqlcCuPdYBqdTUJ/H/Nuow+t1Ur6y/xxzHlCqB4zhms6RWGmEZBF4QgcGsprm5GcPmhx9+eO3atQjZplKpRCKRzWaz2ey8efMWLly4fPnypUuXIiVpDTesINaLLtn0hyFSZFPcTqZ2a3TFZPY2SGBoVA1VYjKZRCi6VCoNDQ2Wy+Wenr5du3bt27d3//79hWLeMN4qBUKESikALUJFKaEMtKYa4oOO9fZgYtswsQ227d+YBSFTqQQmv2eM8RrSYo8DK6Wk1FiDN1TSeK0LhUI+nx8YGEDZmJZO3FzpeZ7jOE1N6Uwm09zc3NTU1NTUlM1mkVSms7MznU4jiS2t3WAsu2Ts5Bnxo7wRZqlWq6VSaXh4uFAoVCqVUqmUy+UKhUJfX9/IyMjw8PDIyAgmfqoG47iuS4jmnDNOsNVACMEowwyeUiAARNdcGLB6kU8g9VgOFYtnbamjvdKE2k5hlN9vSuvWnJsmAOzWxXOM6TsC+AjcmlKbKQHjEzGkQGpTkxf4vo9h1+BgP9S6kM0JppQWCgXDcosfA1/KZpmzHYQN1JhFKDZKaEKE2CcxLsNYPgAFQIIgIKLGgC20UAF6AdflAKM7lrQiE8zENZxVmmDqvkEVKiogjUZL+L5TqgRSK6BEExBKOq6jteYJl3DGOJeVCqVAKQRBCKBqAaBiDNNibQgACAEpQwCQEtGheNhhsnyTWOJK7FiUZ3CbCahmzetgw+rEnWEmYrXEE5V2CSEEqJJRli6lDEO/dl6p47hKKoAxXmC8PVqYhdjdA9HnB1M0gtHK4Zg9C0CJVgoUgG0LGWNTjRPUgjuGAUEqlULKDzyaZvNh7IJOPvuY4OeGwWC9353Mm05AP2mdYFVrLmKWEUaDLBCNJlQz5lJKw1DE8lKwmqrrV+RE69tqWQ+qawxXACtPsVFUQhhqNmoApXRKlSAq6ivNnGiUJ8EdGYQGFTd2GGq7DF62EsBYItOJwYBDzhe/vA9QX/zFY4plPcaj8SkhQvxnG2I+NvRpd6wZoMxcMexqpDU8gxBCKau1t4zC7YxGhO+MMcpZxMwzxTgBdzj6dUJIOp1uamoaGhpyXVeEUZqAN5PajX/UDnGa6++MhYEN2XWPXMcn1VqaMwl14xIY5SQSLhZFo6TpULmr/SdTqoj9g2YmzmiPCb0pZebGXcd1XcdxptYSaKCEGikqpZqamkxzh5Q6DKWB/+zjO8ksaLyT3TAFaIirNAZoX+6wGCHEmiagWkMt4ZBKKTfhmHTJQMu28BoiFuP6pogPgwCAUArFPPre+CshnLmu63qe53keZlKpTHqqLQGeAFOYz2azJkKpofqhDffWn/7xzMAEwFnDMHu8EGHi2PuVl07QF5iJiXQ6jaCZgbFjo+wxBZ2g8c481oAimL8kPC+dbkomky1Nzel0GtPmdDqdSHqJRIJzd6qVYLQlKxSEkNbW1ksuueT222/HaoqJHPG4YPQb+TQ9CfCExI/7xKFifazQsGDzSmxf7XUidB8XrJr3chxnxcqzAhEaw15PcxH7r8ckipa75JjvUU4pbWlpyWQybW1tHR0dra2tmZbmdKopkUgwyy+Mvhqd2pjA1HyllKzWCvCqV71q9erVW7Zs2bVzZ6FQMGCc3RwQy+5UozYstIX16X5DC9GQPaqh9rxyj2ADUBjrRLUoAqtXr464M2t7O/TYkN6uaMdyV0KiGJEx1tTUNG/evEWLFi04ZVF7e7sJ9ZRSQo1yZdh1xYh8TxM9xe1lY8A4Amb/ydlnn71169bOzs5UKjU0NGjW3cmawAxSG1kRPSZxooTWp+kxbYgZ2ProAcbp3401QMeE1DiAt4Iee/NCEATVaiCEwqWIZ61cmUgksNELp5u1kAbAiaJIohljslZbxxaYVCrV2tra2dm5aOGSefPmtXW04+WilAJQIYQf2uAJBcBZWCCEKSAEah+7hhpNW2dRTTyAkQH+h77v45IaPC4G/jMkEnYPiBkawYzI/NowuraPvtEMgyHG2q3sxpOYohiYxTSYmJPaMNeQUgZBgKQIdqw+b9689rZOhDtNMO8wbj5qzZ0nPM+bM2dOa2trR0dHR0dHtqXNcRmjDk7GmSJcbd6ZmXkEc6UPmWi8/LmDybvMmC0dY9wi268KhcItt9yyadOmVCpVrVYHD/ZrrRmhpvkCr7hd0jVVYxSMbeRjtaL6pk2zS9suLNl2cgJSmRgCU59wYu3KJLr2sFsi6TU3Ny9YsMBxInAsmUx6nieCEJcptLe3z5s3b+7cuZ2dne3t7dlsNpPJMIcb9JMQhv1F5p4IAKiZH7QH41UT6sOOaVYCrbUWURcQhsrr16//6U9/OjAwwB1aqVSq5QriS9gxbV7K7Dq1q/6mf7ARfAuxwCJWTIMJuYnqr2PsWJtI1i4dGfEgMIdr1RNJD0G6lpaWZDLR0tLS0tIyZ86cBd3zFy5c2NXVlU6nsZHCeEDM/RhjZlAJ9cys/4oaamrlNMYYfsz6i2+UIEabMsVKgOIZrd2ZC1epVNJeslgsOo4zPDz85FNPrF27trenH4eBMHFAz+f7Ppak8UXMMCEhRIogdkZtmdnERLGtSPUir28vAwDCaH2SaXTO9lwom3QywznnLuOcYx28u7v75JNPPuWUU8xZx09unoKFdeMRzOcHSpUCs0+h3gRijm2Sr/FqTg2J1qZZCYxnFUKEVR8NKQBIFfq+D5r6vj84OLh169aNGzfu2rVraGgIi7BoRU3LuRCiVCppJWJBgG0DzWyGMZuxgK6+lBz3ESTuNYxBMrPPKGz04t0nz29ra2tpbfY8L5VK4cydUiqVSmHfAx56x3Gw4YxQbXdZjqaykTpGjXd2A5UJU2zB2z/XT/Y1oG2ejBKMR/V5eNgZgCYKAHAqD6zIH2fKqtWqUopqKBaLEa6ipLEW6GVRMNixmcvlXnzxxZdeemlwcLC3t7e3t7eQHzZu2DDWG/GYdlA8dsg83tBfVCoV0zBimloppUBYc3NzW1tbS0tLU1NTW1sbChtr4rgVA188kUg4jpNAUNZlKHLOOXOcRCKBD3OchDnKnFDOObAxE8TmiBsHqpQSYjTKIQy01rhVMrYvFsbZwNq4ODm9SmBOG35uIQSGitFch5JmUGbUR1psU7ZNllLK0Ec0Br9j+14YhqVSCX9G7UGfgmVMAAClgRJGKHedhOMyh7vcYQ5PJjwvlUwmPNdL4P0JN4l+1+iWXW62Fc6EAo7jME7wr5RSXWPKp5Qy5tQajRRIxRhTRFmHmJlNOrbTwYNQs6uSEELHMKHAeO1oseBmzD37evumKz+sj7pjHtr2fzHvqyd9q8ea4tiw0hI0xRENDRI0UVoRYEA0JZxQ891EXsZb25CO8Q4GCLcfZv8MjSjzJ24SaYh4xgQ8MeY9Ad41PThBw7YZG35phIo3xvknLhE1/PWwPmc9y/l4sqy/v6Ezrp+KOdzQKnbWDynmQ8Kd0wYWTVAQiyWTE1ys8RaSN6wzHe7FmuB0NlSUiWmrD4vUejzIcrzPc8hix8QP+P8BzTLqHxxE+H0AAAAASUVORK5CYII=",
}

# (pct, active_lbl, sub_lbl, vol_lbl, vessel, accent_bar_hex)
PACKAGING_META = {
    "Gentle Non-Exfoliating Cleanser": ("06%", "Oat Extract", "Gentle Cleanser", "100 ml / 3.4 fl.oz", "bottle_white", "#5A9BD5"),
    "Salicylic Acid + LHA 2% Cleanser": ("02%", "Salicylic Acid + LHA", "Daily Cleanser", "100 ml / 3.4 fl.oz", "bottle_white", "#E04F4F"),
    "Azelaic Acid 10% Serum": ("10%", "Azelaic Acid", "Blemish & Redness", "30 ml / 1.0 fl.oz", "dropper_amber", "#6BBF59"),
    "Salicylic Acid 2% Face Serum": ("02%", "Salicylic Acid", "Acne & Blackheads", "30 ml / 1.0 fl.oz", "dropper_amber", "#E04F4F"),
    "Alpha Arbutin 2% Face Serum": ("02%", "Alpha Arbutin", "Hyperpigmentation", "30 ml / 1.0 fl.oz", "dropper_amber", "#F28C38"),
    "Vitamin C 10% Face Serum": ("10%", "Vitamin C", "Glow & Dark Spots", "30 ml / 1.0 fl.oz", "dropper_amber", "#F28C38"),
    "Vitamin C 20% Face Serum": ("20%", "Vitamin C + Ferulic", "Advanced Brightening", "30 ml / 1.0 fl.oz", "dropper_amber", "#E66C2C"),
    "Copper Peptide + PDRN 1.25% Face Serum": ("1.25%", "Copper Peptide + PDRN", "Skin Repair Serum", "30 ml / 1.0 fl.oz", "dropper_amber", "#4A7EC2"),
    "Retinol 0.3% Face Serum": ("0.3%", "Retinol + Q10", "Fine Lines & Ageing", "30 ml / 1.0 fl.oz", "dropper_amber", "#7B61FF"),
    "Retinol 0.6% Face Serum": ("0.6%", "Retinol + Squalane", "Advanced Anti-Ageing", "30 ml / 1.0 fl.oz", "dropper_amber", "#6246EA"),
    "Niacinamide 10% Face Serum": ("10%", "Niacinamide", "Blemish & Oil Control", "30 ml / 1.0 fl.oz", "dropper_amber", "#8AC926"),
    "Lactic Acid 5% Face Serum": ("05%", "Lactic Acid + HA", "Gentle Exfoliation", "30 ml / 1.0 fl.oz", "dropper_amber", "#E04F4F"),
    "Hyaluronic Acid 2% + B5 Face Serum": ("02%", "Hyaluronic Acid + B5", "Multi-Molecular Hydration", "30 ml / 1.0 fl.oz", "dropper_amber", "#3B82F6"),
    "Vitamin B5 10% Moisturiser": ("10%", "Vitamin B5", "Oil-Free Moisturiser", "50 g / 1.7 oz", "tube_white", "#8AC926"),
    "SPF 50 Sunscreen": ("50", "SPF Sunscreen", "Broad Spectrum PA++++", "50 g / 1.7 oz", "tube_white", "#F28C38"),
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
    if name in EMBEDDED_PRODUCT_IMAGES:
        _IMG_CACHE[name] = EMBEDDED_PRODUCT_IMAGES[name]
        return EMBEDDED_PRODUCT_IMAGES[name]
    return None


def minimalist_studio_svg(p, uid_suffix=""):
    """Generates a studio-lit Minimalist bottle/tube with authentic colored active bar."""
    name = p["name"]
    pct, active_lbl, sub_lbl, vol_lbl, vessel, bar_hex = PACKAGING_META.get(
        name, ("ACTIVE", p["active"][:20], p.get("category", "Skincare"), p.get("size", "30 ml"), "dropper_amber", "#111111")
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
        <stop offset="0%" stop-color="#1D120B"/>
        <stop offset="25%" stop-color="#3B2516"/>
        <stop offset="60%" stop-color="#26170E"/>
        <stop offset="90%" stop-color="#140C07"/>
        <stop offset="100%" stop-color="#0B0604"/>
      </linearGradient>
      <linearGradient id="cap_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" stop-color="#111111"/>
        <stop offset="32%" stop-color="#2E2E2E"/>
        <stop offset="72%" stop-color="#171717"/>
        <stop offset="100%" stop-color="#090909"/>
      </linearGradient>
      <linearGradient id="white_b_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" stop-color="#E2E4E7"/>
        <stop offset="28%" stop-color="#FFFFFF"/>
        <stop offset="75%" stop-color="#F7F8F9"/>
        <stop offset="100%" stop-color="#D6D8DC"/>
      </linearGradient>
    </defs>
    """

    if vessel == "bottle_white":
        body = f"""
        <ellipse cx="95" cy="186" rx="40" ry="7" fill="url(#sh_{uid})"/>
        <rect x="68" y="18" width="44" height="28" rx="3" fill="url(#cap_{uid})"/>
        <line x1="68" y1="23" x2="112" y2="23" stroke="#3B3B3B" stroke-width="0.8"/>
        <path d="M56 58 Q56 46 68 46 L112 46 Q124 46 124 58 L124 176 Q124 184 114 184 L66 184 Q56 184 56 176 Z" fill="url(#white_b_{uid})" stroke="#DCDFE3" stroke-width="0.8"/>
        <rect x="57" y="72" width="66" height="92" fill="#FAFAFA"/>
        <text x="116" y="92" text-anchor="end" font-size="8.0" font-weight="700" fill="#111111">{active_lbl[:16]}</text>
        <line x1="63" y1="96" x2="101" y2="96" stroke="{bar_hex}" stroke-width="2.0"/>
        <text x="116" y="99" text-anchor="end" font-size="7.2" font-weight="600" fill="#444444">{pct}</text>
        <text x="116" y="113" text-anchor="end" font-size="5.5" font-weight="700" fill="#222222">{sub_lbl.upper()}</text>
        <text x="116" y="135" text-anchor="end" font-size="4.8" fill="#666666">{vol_lbl}</text>
        <text x="90" y="155" text-anchor="middle" font-size="8.8" font-weight="800" fill="#111111" letter-spacing="-0.3">Minimalist</text>
        """
    elif vessel == "tube_white":
        body = f"""
        <ellipse cx="95" cy="186" rx="34" ry="7" fill="url(#sh_{uid})"/>
        <rect x="54" y="16" width="72" height="8" rx="1.5" fill="url(#white_b_{uid})" stroke="#D4D6DA" stroke-width="0.8"/>
        <path d="M54 24 L126 24 L116 154 L64 154 Z" fill="url(#white_b_{uid})" stroke="#D4D6DA" stroke-width="0.8"/>
        <rect x="68" y="154" width="44" height="29" rx="2.5" fill="url(#cap_{uid})"/>
        <text x="114" y="48" text-anchor="end" font-size="8.2" font-weight="700" fill="#111111">{active_lbl[:16]}</text>
        <line x1="64" y1="52" x2="99" y2="52" stroke="{bar_hex}" stroke-width="2.0"/>
        <text x="114" y="55" text-anchor="end" font-size="7.2" font-weight="600" fill="#444444">{pct}</text>
        <text x="114" y="70" text-anchor="end" font-size="5.4" font-weight="700" fill="#222222">{sub_lbl.upper()}</text>
        <text x="114" y="86" text-anchor="end" font-size="4.8" fill="#666666">{vol_lbl}</text>
        <text x="90" y="143" text-anchor="middle" font-size="8.6" font-weight="800" fill="#111111" letter-spacing="-0.3">Minimalist</text>
        """
    else:
        body = f"""
        <ellipse cx="95" cy="186" rx="36" ry="7" fill="url(#sh_{uid})"/>
        <path d="M81 18 Q81 10 90 10 Q99 10 99 18 L100 36 L80 36 Z" fill="url(#cap_{uid})"/>
        <rect x="74" y="36" width="32" height="17" rx="2.5" fill="url(#cap_{uid})"/>
        <line x1="74" y1="41" x2="106" y2="41" stroke="#3A3A3A" stroke-width="0.7"/>
        <line x1="74" y1="47" x2="106" y2="47" stroke="#3A3A3A" stroke-width="0.7"/>
        <path d="M76 53 L104 53 L116 68 L116 176 Q116 183 109 183 L71 183 Q64 183 64 176 L64 68 Z" fill="url(#amber_{uid})"/>
        <rect x="69" y="68" width="3.5" height="106" rx="1.8" fill="#FFFFFF" opacity="0.16"/>
        <rect x="64" y="78" width="52" height="92" rx="2" fill="#FAFAFA"/>
        <text x="111" y="94" text-anchor="end" font-size="7.2" font-weight="700" fill="#111111">{active_lbl[:16]}</text>
        <line x1="68" y1="98" x2="96" y2="98" stroke="{bar_hex}" stroke-width="2.0"/>
        <text x="111" y="101" text-anchor="end" font-size="6.8" font-weight="600" fill="#444444">{pct}</text>
        <text x="111" y="114" text-anchor="end" font-size="5.0" font-weight="700" fill="#222222">FACE SERUM</text>
        <text x="111" y="123" text-anchor="end" font-size="4.6" fill="#555555">{sub_lbl[:20]}</text>
        <text x="111" y="135" text-anchor="end" font-size="4.4" fill="#666666">{vol_lbl}</text>
        <text x="90" y="159" text-anchor="middle" font-size="8.2" font-weight="800" fill="#111111" letter-spacing="-0.3">Minimalist</text>
        """

    return (
        f'<svg viewBox="0 0 185 196" xmlns="http://www.w3.org/2000/svg" '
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
    st.markdown(f'<div class="hero-banner-wrap"><img src="{HERO_BANNER_URI}" alt="Minimalist Campaign Hero"></div>', unsafe_allow_html=True)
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