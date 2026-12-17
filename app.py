# ==================================================
# 🧠 Insight360 – Personality Analyzer
# ==================================================
import datetime
import math
import os
import time

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Insight360", page_icon="🧠", layout="wide")

GREEN, LIGHT_GREEN, BROWN, TAN, BG = "#2d6a4f", "#52b788", "#7f5539", "#b08968", "#2d2d2d"

# ==================================================
# STYLE + ANIMATIONS
# ==================================================
st.markdown("""
<style>
@keyframes gradientMove {0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
@keyframes fadeUp {from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:translateY(0)}}
@keyframes grow {from{width:0}to{width:var(--w)}}
@keyframes pop {0%{opacity:0;transform:scale(.3) rotate(-8deg)}70%{transform:scale(1.12) rotate(2deg)}100%{opacity:1;transform:scale(1) rotate(0)}}
@keyframes pulse {0%{box-shadow:0 0 0 0 rgba(82,183,136,.55)}70%{box-shadow:0 0 0 16px rgba(82,183,136,0)}100%{box-shadow:0 0 0 0 rgba(82,183,136,0)}}
@keyframes float {0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}

.main-title{font-size:3rem;font-weight:800;text-align:center;margin:0;
  background:linear-gradient(90deg,#52b788,#b08968,#52b788,#b08968);background-size:300% 300%;
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;animation:gradientMove 6s ease infinite;}
.sub-title{text-align:center;color:#bdbdbd;margin-bottom:1.2rem;animation:fadeUp .9s ease both;}
.brain{display:inline-block;animation:float 3s ease-in-out infinite;}

.hero{background:linear-gradient(135deg,#2d6a4f 0%,#1f1f1f 70%);border:1px solid #52b78855;border-radius:20px;
  padding:28px;text-align:center;animation:fadeUp .8s ease both;margin-bottom:18px;}
.letters{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin:10px 0 6px;}
.letter{background:#1f1f1f;border:2px solid #52b788;border-radius:16px;padding:10px 22px;min-width:96px;opacity:0;
  animation:pop .7s cubic-bezier(.2,1.2,.3,1) forwards;}
.letter b{display:block;font-size:2.8rem;color:#52b788;line-height:1.1}
.letter span{font-size:.78rem;color:#cfcfcf;letter-spacing:.06em;text-transform:uppercase}
.archetype{font-size:1.5rem;font-weight:700;margin-top:10px}
.tagline{color:#d0d0d0;font-style:italic}

.card{background:#2d2d2d;border-radius:14px;padding:16px 18px;border:1px solid #3d3d3d;margin-bottom:12px;animation:fadeUp .7s ease both;}
.card h4{margin:0 0 6px 0}
.bar-row{margin:9px 0}
.bar-head{display:flex;justify-content:space-between;font-size:.92rem;margin-bottom:3px}
.bar-bg{background:#1f1f1f;border-radius:10px;height:14px;overflow:hidden}
.bar-fill{height:100%;border-radius:10px;width:0;animation:grow 1.3s cubic-bezier(.2,.8,.2,1) forwards;}
.badge{padding:2px 10px;border-radius:12px;font-size:.75rem;font-weight:700;color:#fff}
.b-elite{background:#2d6a4f}.b-avg{background:#b7791f}.b-low{background:#a4343a}
.career{display:flex;justify-content:space-between;align-items:center}
.pct{font-size:1.6rem;font-weight:800;color:#52b788}
.phase{border-left:4px solid #52b788;padding:6px 14px;margin:8px 0;background:#262626;border-radius:0 10px 10px 0;animation:fadeUp .7s ease both;}

div.stButton>button[kind="primary"]{background:linear-gradient(90deg,#2d6a4f,#52b788);border:none;font-weight:800;
  font-size:1.15rem;padding:.7rem 1rem;border-radius:14px;animation:pulse 2.2s infinite;transition:transform .2s;}
div.stButton>button[kind="primary"]:hover{transform:scale(1.03);}
[data-testid="stMetric"]{background:#2d2d2d;border:1px solid #3d3d3d;border-radius:14px;padding:12px 16px;animation:fadeUp .7s ease both;}

@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Poppins:wght@400;500;600&display=swap');
html, body, [class*="css"] {font-family:'Poppins',sans-serif;}
.main-title{font-family:'Playfair Display',Georgia,serif !important;font-size:3.4rem !important;letter-spacing:.5px;line-height:1.1;}
.sub-title{font-size:1rem !important;}
.sec{display:flex;align-items:center;gap:16px;margin:34px 0 14px;padding-bottom:12px;border-bottom:3px solid transparent;
  border-image:linear-gradient(90deg,#52b788,#b08968,transparent) 1;animation:fadeUp .7s ease both;}
.sec-ico{background:linear-gradient(135deg,#2d6a4f,#52b788);border-radius:16px;padding:7px 12px;font-size:1.5rem;line-height:1.1;box-shadow:0 6px 18px rgba(82,183,136,.25);}
.sec h2{font-family:'Playfair Display',Georgia,serif;font-size:1.9rem;font-weight:800;margin:0;padding:0;color:#f6f1e7;line-height:1.15;}
.sec p{margin:2px 0 0;color:#a9b8ae;font-size:.92rem;}
.job{background:linear-gradient(160deg,#2d6a4f 0%,#262626 75%);border:1px solid #52b78866;border-radius:18px;padding:20px 16px;text-align:center;animation:fadeUp .8s ease both;height:100%;}
.job-medal{font-size:2.4rem;animation:float 3s ease-in-out infinite}
.job-name{font-family:'Playfair Display',Georgia,serif;font-size:1.35rem;font-weight:700;margin:6px 0;min-height:3.4rem;display:flex;align-items:center;justify-content:center;}
.job .pct{font-size:2.6rem;line-height:1}
.job-why{margin-top:12px;font-size:.88rem;color:#d4e6da;background:#1f1f1f88;border-radius:10px;padding:8px 10px;}
.super{background:linear-gradient(90deg,#b0896833,#52b78833);border:1px solid #b0896866;border-radius:14px;padding:12px 18px;margin-bottom:14px;font-size:1.05rem;animation:fadeUp .7s ease both;}
.mission{background:#2d2d2d;border:1px solid #3d3d3d;border-top:5px solid #52b788;border-radius:16px;padding:18px 16px;animation:fadeUp .8s ease both;height:100%;}
.m-emoji{font-size:2.2rem}.m-title{font-family:'Playfair Display',Georgia,serif;font-size:1.3rem;font-weight:700;margin:2px 0 10px;}
.m-bar{position:relative;background:#1f1f1f;height:12px;border-radius:8px;margin:6px 0 4px;}
.m-now{height:100%;border-radius:8px;width:0;background:linear-gradient(90deg,#b08968,#52b788);animation:grow 1.4s ease forwards;}
.m-goal{position:absolute;top:-4px;width:4px;height:20px;background:#e9c46a;border-radius:3px;}
.m-score{font-weight:700;color:#52b788;margin-bottom:10px}.m-score span{color:#e9c46a;font-weight:500;font-size:.9rem}
.m-line{font-size:.92rem;margin:6px 0;color:#e8e8e8}
.m-badge{margin-top:12px;background:#52b78822;border:1px dashed #52b788;border-radius:10px;padding:6px 10px;font-size:.85rem;text-align:center;color:#b7e4c7;}

div[data-testid="stSlider"]{background:linear-gradient(135deg,#2d2d2d 0%,#262b28 100%);border:1px solid #3d3d3d;border-left:6px solid #52b788;
  border-radius:14px;padding:10px 18px 2px;margin-bottom:10px;box-shadow:0 4px 14px rgba(0,0,0,.25);transition:transform .2s,border-color .2s;}
div[data-testid="stSlider"]:hover{transform:translateX(4px);border-left-color:#e9c46a;}
div[data-testid="stSlider"] label p{font-size:1rem !important;font-weight:600 !important;color:#ffffff !important;line-height:1.5;
  background:linear-gradient(transparent 62%,rgba(82,183,136,.45) 62%);display:inline;padding:0 4px;}

/* ---------- TABS ---------- */
[data-testid="stTabs"] [role="tablist"]{gap:4px;border-bottom:2px solid #3a3a3a;}
[data-testid="stTab"]{height:auto !important;padding:8px 14px !important;border-radius:10px 10px 0 0;border:none !important;outline:none !important;box-shadow:none !important;transition:background .25s;}
[data-testid="stTab"]:focus,[data-testid="stTab"]:focus-visible{outline:none !important;box-shadow:none !important;}
[data-testid="stTab"] p{font-family:'Poppins',sans-serif !important;font-size:1.12rem !important;font-weight:600 !important;margin:0;}
[data-testid="stTab"] [data-testid="stMarkdownContainer"]{line-height:1.2;}
[data-testid="stTab"]:hover{background:#52b78814;}
[data-testid="stTab"]:hover p{color:#e9c46a;}
[data-testid="stTab"][aria-selected="true"]{background:linear-gradient(180deg,#52b78824,transparent);}
[data-testid="stTab"][aria-selected="true"] p{color:#52b788 !important;}
[data-testid="stTab"] > div[data-rac]{background-color:#52b788 !important;height:3px !important;border-radius:3px;}
[data-testid="stTabs"] [data-testid="stTabs"] [data-testid="stTab"]{padding:6px 9px !important;}
[data-testid="stTabs"] [data-testid="stTabs"] [data-testid="stTab"] p{font-size:.84rem !important;font-weight:600 !important;}

/* ---------- NEON SLIDER (1 to 10, half points allowed) ---------- */
[data-testid="stSlider"] [role="group"]{padding-top:30px;}
[data-testid="stSlider"] [data-orientation="horizontal"][style] > div:first-child{
  position:relative;overflow:visible !important;height:8px !important;border-radius:8px !important;
  background-image:none !important;background-color:#16302c !important;box-shadow:inset 0 1px 3px rgba(0,0,0,.6);}
[data-testid="stSlider"] [data-orientation="horizontal"][style] > div:first-child::before{
  content:"";position:absolute;left:0;top:0;bottom:0;width:0;border-radius:8px;
  background:linear-gradient(90deg,#00b894,#1de9b6);box-shadow:0 0 6px #1de9b6,0 0 16px rgba(29,233,182,.65);transition:width .12s ease;}
[data-testid="stSlider"] [data-orientation="horizontal"][style] > div:nth-child(2){
  width:20px !important;height:20px !important;box-sizing:border-box;background:#ffffff !important;border:none !important;
  box-shadow:0 0 0 3px rgba(29,233,182,.45),0 0 14px #1de9b6 !important;transition:transform .15s,box-shadow .15s;cursor:grab;}
[data-testid="stSlider"] [data-orientation="horizontal"][style] > div:nth-child(2):hover{transform:translate(-50%,-50%) scale(1.15) !important;
  box-shadow:0 0 0 5px rgba(29,233,182,.4),0 0 20px #1de9b6 !important;}
[data-testid="stSliderThumbValue"]{top:-34px !important;left:50% !important;transform:translateX(-50%) !important;bottom:auto !important;
  background:rgba(29,233,182,.10);border:1px solid #1de9b6;border-radius:10px;padding:1px 11px;box-shadow:0 0 10px rgba(29,233,182,.45);white-space:nowrap;}
[data-testid="stSliderThumbValue"] p{font-size:.9rem !important;font-weight:700 !important;color:#ffffff !important;margin:0 !important;}
[data-testid="stSliderTickBar"]{display:none !important;}
[data-testid="stSlider"]::after{content:"1 2 3 4 5 6 7 8 9 10";display:block;text-align:justify;text-align-last:justify;
  padding:4px 0 8px 1px;font-size:.78rem;font-weight:600;color:#7f918c;}

/* ---------- COMPACT: 5-6 sliders visible per screen ---------- */
.block-container{padding-top:2.2rem !important;}
.main-title{font-size:2.5rem !important;}
.sub-title{margin-bottom:.3rem !important;font-size:.9rem !important;}
[data-testid="stTabs"] [data-testid="stVerticalBlock"]{gap:.4rem !important;}
div[data-testid="stSlider"]{padding:4px 14px 0 !important;margin-bottom:0 !important;border-left-width:4px !important;border-radius:10px !important;box-shadow:none !important;}
div[data-testid="stSlider"]:hover{transform:none !important;}
div[data-testid="stSlider"] label{min-height:0 !important;margin:0 !important;padding:0 !important;}
div[data-testid="stSlider"] label p{font-size:.86rem !important;line-height:1.25 !important;}
[data-testid="stSlider"] [role="group"]{padding-top:20px !important;padding-bottom:0 !important;}
[data-testid="stSlider"] [data-orientation="horizontal"][style]{height:22px !important;padding-top:8px !important;padding-bottom:8px !important;}
[data-testid="stSlider"] [data-orientation="horizontal"][style] > div:first-child{height:6px !important;border-radius:6px !important;}
[data-testid="stSlider"] [data-orientation="horizontal"][style] > div:first-child::before{border-radius:6px;box-shadow:0 0 5px #1de9b6,0 0 12px rgba(29,233,182,.6);}
[data-testid="stSlider"] [data-orientation="horizontal"][style] > div:nth-child(2){width:15px !important;height:15px !important;box-shadow:0 0 0 2px rgba(29,233,182,.45),0 0 10px #1de9b6 !important;}
[data-testid="stSliderThumbValue"]{top:-25px !important;padding:0 8px !important;border-radius:8px !important;}
[data-testid="stSliderThumbValue"] p{font-size:.76rem !important;}
[data-testid="stSlider"]::after{padding:0 0 3px 1px !important;font-size:.64rem !important;}
</style>



""", unsafe_allow_html=True)

def _slider_fill_css():
    """Neon fill that follows the handle - pure CSS, works in any theme.
    The handle's inline style (left: xx%) is matched for each of the 19 possible values (1.0 ... 10.0 in 0.5 steps)."""
    rules = []
    for i in range(19):
        pct = i / 18 * 100
        full = f"{pct:.4f}".rstrip("0").rstrip(".") + "%"
        key = "0%" if i == 0 else "50%" if i == 9 else "100%" if i == 18 else f"{math.floor(pct * 100) / 100:.2f}"
        rules.append('[data-testid="stSlider"] [data-orientation="horizontal"][style]:has(> div[style*="left: %s"]) > div:first-child::before{width:%s;}' % (key, full))
    return "\n".join(rules)


st.markdown(f"<style>{_slider_fill_css()}</style>", unsafe_allow_html=True)

st.markdown('<h1 class="main-title"><span class="brain">🧠</span> Insight360</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Discover your personality · AI confidence · Career match · Growth missions</p>',
            unsafe_allow_html=True)

# ==================================================
# QUESTION BANK  (key, label, dimension, direction)   -> 40 questions
# direction +1 : high score -> E / N / T / J      -1 : high score -> I / S / F / P
# ==================================================
QUESTIONS = {
    "👥 Social Intelligence": [
        ("social_energy", "I feel energised after spending time with lots of people", "IE", +1),
        ("meet_people", "I easily start conversations with strangers", "IE", +1),
        ("teamwork", "I prefer working in a group rather than alone", "IE", +1),
        ("empathy", "I quickly notice and care about other people's feelings", "TF", -1),
        ("communication", "I explain my ideas clearly and confidently", None, 0),
        ("listening", "I listen carefully without interrupting", None, 0),
        ("recharge_alone", "I need quiet time alone to recharge after socialising", "IE", -1),
        ("crowd_comfort", "I feel comfortable being the centre of attention", "IE", +1),
        ("kind_in_conflict", "In an argument I choose kindness over winning", "TF", -1),
        ("stay_in_touch", "I stay in regular contact with many friends", "IE", +1),
    ],
    "🧠 Personality Core": [
        ("curiosity", "I love exploring abstract ideas and theories", "NS", +1),
        ("big_picture", "I focus on future possibilities more than present details", "NS", +1),
        ("logic", "I decide with logic and facts more than feelings", "TF", +1),
        ("organization", "I keep my life planned and organised", "JP", +1),
        ("adaptability", "I adapt quickly when plans suddenly change", "JP", -1),
        ("stability", "I stay calm and balanced under pressure", None, 0),
        ("details", "I notice small details that other people miss", "NS", -1),
        ("hands_on", "I prefer practical, hands-on work over theory", "NS", -1),
        ("fairness", "I stay fair and objective even with people I like", "TF", +1),
        ("values_first", "My personal values guide me more than rules or facts", "TF", -1),
    ],
    "🚀 Leadership": [
        ("decisiveness", "I make decisions quickly and stick to them", "JP", +1),
        ("initiative", "I take the first step without waiting to be told", None, 0),
        ("vision", "I can picture where a team or project should be in 5 years", "NS", +1),
        ("responsibility", "I take ownership of results – good or bad", "JP", +1),
        ("influence", "People naturally listen to me and follow my lead", "IE", +1),
        ("delegation", "I trust others and hand over tasks easily", None, 0),
        ("motivate", "I can lift people's motivation when they feel low", None, 0),
        ("stand_up", "I speak up when I disagree, even with seniors", "IE", +1),
        ("deadline", "I finish my tasks before the deadline", "JP", +1),
        ("calm_leader", "I stay calm when I am responsible for a group", None, 0),
    ],
    "🎯 Growth & Goals": [
        ("goal_clarity", "I have clear written goals for my future", "JP", +1),
        ("discipline", "I follow through on routines even when I'm not motivated", "JP", +1),
        ("learning", "I constantly learn new skills and concepts", "NS", +1),
        ("resilience", "I bounce back quickly after failure", None, 0),
        ("risk_taking", "I'm comfortable taking risks and trying the unknown", "JP", -1),
        ("curious_learn", "Every week I read, watch or practise something new", "NS", +1),
        ("feedback", "I accept feedback without getting defensive", None, 0),
        ("tracking", "I track my progress towards my goals", "JP", +1),
        ("time_mgmt", "I manage my time well and avoid procrastination", "JP", +1),
        ("comfort_zone", "I regularly step outside my comfort zone", "JP", -1),
    ],
}

# Trait scores = average of these sliders
TRAIT_MAP = {
    "Social Intelligence": ["social_energy", "meet_people", "teamwork", "crowd_comfort", "stay_in_touch"],
    "Empathy": ["empathy", "listening", "kind_in_conflict"],
    "Communication": ["communication", "influence", "stand_up"],
    "Analytical Thinking": ["logic", "curiosity", "fairness", "details"],
    "Creativity": ["curiosity", "big_picture", "learning", "curious_learn"],
    "Leadership": ["decisiveness", "initiative", "influence", "responsibility", "delegation", "motivate"],
    "Discipline": ["organization", "discipline", "goal_clarity", "deadline", "tracking", "time_mgmt"],
    "Adaptability": ["adaptability", "risk_taking", "comfort_zone", "feedback"],
    "Resilience": ["stability", "resilience", "calm_leader"],
    "Vision": ["vision", "big_picture", "goal_clarity"],
}
TRAIT_ORDER = list(TRAIT_MAP.keys())

DIM_INFO = {
    "IE": (("E", "Extrovert"), ("I", "Introvert")),
    "NS": (("N", "Intuitive"), ("S", "Sensing")),
    "TF": (("T", "Thinking"), ("F", "Feeling")),
    "JP": (("J", "Judging"), ("P", "Perceiving")),
}

TYPES = {  # name, tagline, strengths, watch-out
    "INTJ": ("The Architect", "Strategic minds with a plan for everything.", "Long-term strategy, independence, high standards", "Can seem cold or overly critical"),
    "INTP": ("The Logician", "Inventive thinkers with a thirst for knowledge.", "Analysis, originality, problem solving", "May overthink and delay action"),
    "ENTJ": ("The Commander", "Bold leaders who find a way – or make one.", "Leadership, efficiency, decisiveness", "May be impatient or domineering"),
    "ENTP": ("The Debater", "Quick-witted innovators who love a challenge.", "Creativity, debate, adaptability", "May struggle to finish projects"),
    "INFJ": ("The Advocate", "Quiet visionaries with deep convictions.", "Insight, empathy, purpose-driven focus", "Perfectionism and burnout risk"),
    "INFP": ("The Mediator", "Gentle idealists guided by their values.", "Imagination, authenticity, compassion", "Can be self-critical or avoid conflict"),
    "ENFJ": ("The Protagonist", "Charismatic mentors who inspire others.", "Communication, motivation, empathy", "May neglect own needs"),
    "ENFP": ("The Campaigner", "Enthusiastic, creative free spirits.", "Energy, creativity, connecting with people", "Can lose focus on routine tasks"),
    "ISTJ": ("The Logistician", "Reliable and fact-minded – the backbone of any team.", "Dependability, organisation, integrity", "Resistance to sudden change"),
    "ISFJ": ("The Defender", "Warm protectors always ready to help.", "Loyalty, patience, attention to detail", "Difficulty saying no"),
    "ESTJ": ("The Executive", "Excellent administrators who manage people and things.", "Structure, leadership, clarity", "Can be rigid or blunt"),
    "ESFJ": ("The Consul", "Caring, social people who love to help.", "Teamwork, warmth, reliability", "Sensitive to criticism"),
    "ISTP": ("The Virtuoso", "Bold, practical experimenters and tool masters.", "Hands-on problem solving, calm in a crisis", "May seem detached or take risks"),
    "ISFP": ("The Adventurer", "Flexible artists ready to explore new things.", "Creativity, curiosity, kindness", "May avoid long-term planning"),
    "ESTP": ("The Entrepreneur", "Energetic doers who live on the edge.", "Action, persuasion, quick thinking", "Can be impulsive"),
    "ESFP": ("The Entertainer", "Spontaneous, energetic and fun to be around.", "Enthusiasm, people skills, optimism", "Short-term focus"),
}

# Career profiles: required level (0-100) for each trait in TRAIT_ORDER, 0 = not important
#            Social Empath Comm Analyt Creat Lead Disc Adapt Resil Vision
CAREERS = {
    "Software Engineer / Data Scientist": [0, 0, 0, 85, 65, 0, 70, 55, 0, 55],
    "Entrepreneur / Founder": [0, 0, 70, 0, 0, 85, 0, 75, 85, 85],
    "Psychologist / Counselor": [70, 90, 75, 55, 0, 0, 0, 0, 70, 0],
    "Teacher / Trainer": [75, 75, 85, 0, 0, 0, 70, 0, 0, 0],
    "Project / Operations Manager": [0, 0, 75, 65, 0, 80, 85, 65, 0, 0],
    "Marketing / Creative Director": [75, 0, 80, 0, 90, 0, 0, 75, 0, 70],
    "Researcher / Scientist": [0, 0, 0, 90, 75, 0, 75, 0, 65, 65],
    "Doctor / Healthcare Professional": [0, 80, 70, 75, 0, 0, 85, 0, 85, 0],
    "Sales / Business Development": [90, 0, 85, 0, 0, 60, 0, 70, 80, 0],
    "Writer / Content Writer": [0, 65, 0, 0, 90, 0, 60, 60, 0, 70],
    "Lawyer / Business Analyst": [0, 0, 85, 85, 0, 60, 80, 0, 70, 0],
    "HR / People Leader": [85, 85, 80, 0, 0, 70, 60, 0, 0, 0],
    "Nurse / Caregiver": [60, 90, 70, 55, 0, 0, 80, 0, 80, 0],
    "Pharmacist": [0, 50, 65, 80, 0, 0, 90, 0, 0, 0],
    "Dentist": [0, 60, 65, 70, 0, 0, 85, 0, 70, 0],
    "Physiotherapist": [60, 80, 70, 60, 0, 0, 70, 0, 65, 0],
    "Mechanical Engineer": [0, 0, 0, 85, 70, 0, 75, 0, 0, 60],
    "Civil Engineer": [0, 0, 65, 80, 0, 60, 80, 0, 0, 65],
    "Electrical / Electronics Engineer": [0, 0, 0, 88, 65, 0, 75, 0, 0, 0],
    "Architect": [0, 0, 70, 70, 90, 0, 70, 0, 0, 85],
    "Interior Designer": [65, 60, 70, 0, 90, 0, 65, 70, 0, 0],
    "Graphic / UI-UX Designer": [0, 60, 65, 0, 92, 0, 65, 70, 0, 0],
    "Cybersecurity Analyst": [0, 0, 0, 90, 60, 0, 80, 70, 70, 0],
    "AI / Machine Learning Engineer": [0, 0, 0, 92, 80, 0, 75, 65, 0, 70],
    "Web / Mobile App Developer": [0, 0, 0, 80, 75, 0, 75, 70, 0, 0],
    "Game Developer": [0, 0, 60, 75, 90, 0, 70, 0, 0, 70],
    "Data Analyst": [0, 0, 70, 90, 0, 0, 75, 0, 0, 0],
    "Accountant / Auditor": [0, 0, 60, 80, 0, 0, 92, 0, 0, 0],
    "Banker / Financial Analyst": [0, 0, 70, 88, 0, 0, 80, 0, 70, 0],
    "Economist": [0, 0, 70, 90, 60, 0, 70, 0, 0, 80],
    "Stock Trader / Investor": [0, 0, 0, 85, 0, 0, 80, 75, 90, 0],
    "Insurance / Risk Advisor": [60, 0, 75, 75, 0, 0, 75, 0, 0, 0],
    "Journalist / Reporter": [70, 0, 90, 65, 70, 0, 0, 80, 70, 0],
    "Public Relations Officer": [85, 0, 90, 0, 70, 0, 0, 80, 0, 0],
    "Social Media Manager": [75, 0, 80, 0, 85, 0, 0, 85, 0, 0],
    "Content Creator / YouTuber": [70, 0, 85, 0, 90, 0, 70, 0, 70, 0],
    "Film Director / Producer": [0, 0, 80, 0, 92, 85, 0, 0, 70, 90],
    "Photographer / Videographer": [60, 0, 0, 0, 90, 0, 0, 70, 0, 60],
    "Musician / Music Producer": [0, 0, 0, 0, 92, 0, 75, 0, 70, 0],
    "Actor / TV Presenter": [80, 0, 88, 0, 85, 0, 0, 80, 75, 0],
    "Fashion Designer": [60, 0, 65, 0, 92, 0, 60, 0, 0, 80],
    "Chef / Restaurant Owner": [60, 0, 0, 0, 80, 70, 75, 80, 80, 0],
    "Event Planner": [85, 0, 80, 0, 70, 70, 85, 85, 0, 0],
    "Hotel / Tourism Manager": [85, 70, 80, 0, 0, 70, 70, 80, 0, 0],
    "Pilot / Air Traffic Controller": [0, 0, 75, 80, 0, 0, 92, 0, 90, 0],
    "Army / Police Officer": [0, 0, 0, 0, 0, 75, 90, 0, 92, 0],
    "Civil Servant / Administrator": [0, 0, 80, 70, 0, 75, 80, 0, 0, 0],
    "Judge / Legal Advisor": [0, 0, 80, 92, 0, 0, 85, 0, 0, 0],
    "Politician / Policy Maker": [85, 0, 90, 0, 0, 85, 0, 0, 85, 80],
    "NGO Worker / Social Worker": [75, 92, 75, 0, 0, 0, 0, 0, 85, 0],
    "School Principal / Education Manager": [75, 70, 85, 0, 0, 85, 85, 0, 0, 70],
    "University Professor / Lecturer": [0, 0, 85, 85, 0, 0, 75, 0, 0, 70],
    "Career / Life Coach": [85, 85, 90, 0, 0, 0, 0, 0, 0, 70],
    "Librarian / Archivist": [0, 0, 0, 70, 0, 0, 90, 0, 0, 0],
    "Translator / Linguist": [0, 0, 85, 70, 0, 0, 80, 0, 0, 0],
    "Agricultural Scientist / Farm Manager": [0, 0, 0, 75, 0, 70, 80, 70, 0, 65],
    "Environmental Scientist": [0, 0, 60, 85, 70, 0, 0, 0, 0, 85],
    "Supply Chain / Logistics Manager": [0, 0, 70, 80, 0, 70, 85, 80, 0, 0],
    "Real Estate Agent": [85, 0, 85, 0, 0, 0, 0, 75, 80, 0],
    "Product Manager": [60, 0, 85, 75, 70, 80, 0, 75, 0, 80],
    "Business Consultant": [0, 0, 88, 88, 0, 0, 0, 80, 70, 0],
    "Quality / Compliance Officer": [0, 0, 0, 75, 0, 0, 92, 0, 0, 0],
}

# Mini-missions for the roadmap: emoji, daily habit, weekly challenge, badge
MISSIONS = {
    "Social Intelligence": ("🤝", "Say hello and ask one question to someone new", "Join one club, group or event", "Connector"),
    "Empathy": ("💚", "Listen to one person for 5 minutes without interrupting", "Ask 3 people how they really feel", "Heart Reader"),
    "Communication": ("🎤", "Explain one idea in 3 sentences, out loud", "Give a 2-minute talk to friends", "Clear Voice"),
    "Analytical Thinking": ("🔍", "Solve one puzzle or write pros and cons", "Split one news story into facts vs opinions", "Sharp Mind"),
    "Creativity": ("🎨", "Write 5 wild ideas every morning", "Make something new and share it", "Idea Spark"),
    "Leadership": ("🧭", "Take charge of one small task", "Lead a team activity from start to finish", "Captain"),
    "Discipline": ("⏱️", "Follow one 20-minute routine at the same time daily", "Plan your top 3 tasks every Sunday", "Iron Habit"),
    "Adaptability": ("🌊", "Change one small daily routine on purpose", "Try one thing outside your comfort zone", "Flow Master"),
    "Resilience": ("🛡️", "Breathe slowly for 2 minutes when stressed", "After a setback, write what you learned", "Unbreakable"),
    "Vision": ("🔭", "Write one future goal each morning", "Break your biggest goal into 4 monthly steps", "Future Seer"),
}

# ==================================================
# HELPERS
# ==================================================
def dark_layout(fig, height=380, **kw):
    fig.update_layout(paper_bgcolor=BG, plot_bgcolor=BG, font_color="white", height=height,
                      margin=dict(l=10, r=20, t=50, b=10), **kw)
    return fig


def bar_html(label, pct, color, delay=0.0, right=None, badge=None):
    right = right if right is not None else f"{pct:.0f}%"
    b = f' <span class="badge {badge[1]}">{badge[0]}</span>' if badge else ""
    return (f'<div class="bar-row"><div class="bar-head"><span>{label}{b}</span><b>{right}</b></div>'
            f'<div class="bar-bg"><div class="bar-fill" style="--w:{pct:.0f}%;background:{color};'
            f'animation-delay:{delay:.2f}s"></div></div></div>')


def level(score):
    if score >= 80:
        return "Elite", "b-elite", LIGHT_GREEN
    if score >= 60:
        return "Average", "b-avg", "#d9a441"
    return "Needs Improvement", "b-low", "#d2555c"


def analyse(name):
    vals = {k: st.session_state[k] for qs in QUESTIONS.values() for k, *_ in qs}

    # --- MBTI dimensions
    dim_scores = {}
    for d in DIM_INFO:
        items = [(vals[k], sgn) for qs in QUESTIONS.values() for k, _, dm, sgn in qs if dm == d]
        adj = [v if s > 0 else 11 - v for v, s in items]
        dim_scores[d] = (np.mean(adj) - 1) / 9 * 100          # 0-100 toward E / N / T / J
    ptype = ""
    for d, (a, b) in DIM_INFO.items():
        ptype += a[0] if dim_scores[d] >= 50 else b[0]
    clarity = np.mean([abs(s - 50) * 2 for s in dim_scores.values()])
    confidence = float(min(98, 50 + clarity * 0.5))

    # --- traits
    traits = {t: float(np.mean([vals[k] for k in ks]) * 10) for t, ks in TRAIT_MAP.items()}
    cats = {c: float(np.mean([vals[k] for k, *_ in qs]) * 10) for c, qs in QUESTIONS.items()}

    # --- careers (62 profiles) -> keep only the 3 best, with the reasons they fit
    scored = []
    for c, req in CAREERS.items():
        need = {t: q for t, q in zip(TRAIT_ORDER, req) if q > 0}
        gaps = [max(0, q - traits[t]) + 0.25 * max(0, traits[t] - q) for t, q in need.items()]
        fit = float(np.clip(100 - np.mean(gaps), 0, 100))
        why = sorted(need, key=lambda t: -(traits[t] - need[t]))[:2]
        scored.append((c, fit, why))
    scored.sort(key=lambda x: -x[1])
    careers = {c: {"fit": f, "why": w} for c, f, w in scored[:3]}

    return dict(name=name or "Explorer", type=ptype, dim=dim_scores, confidence=confidence, traits=traits,
                cats=cats, careers=careers, date=datetime.date.today().isoformat())


def build_report(r):
    nm, tg, st_, wo = TYPES[r["type"]][0], TYPES[r["type"]][1], TYPES[r["type"]][2], TYPES[r["type"]][3]
    low = sorted(r["traits"].items(), key=lambda x: x[1])[:3]
    L = ["=" * 56, "        INSIGHT360 – PERSONALITY REPORT", "=" * 56,
         f"Name : {r['name']}", f"Date : {r['date']}", "",
         f"PERSONALITY TYPE : {r['type']} – {nm}", f"AI CONFIDENCE   : {r['confidence']:.0f}%", f"Summary         : {tg}",
         f"Strengths       : {st_}", f"Watch-out       : {wo}", "", "CATEGORY SCORES"]
    L += [f"  {c.split(' ', 1)[1]:<22}{s:5.0f}/100" for c, s in r["cats"].items()]
    L += ["", "QUALITY SCORES"]
    L += [f"  {t:<22}{s:5.0f}%  [{level(s)[0]}]" for t, s in sorted(r["traits"].items(), key=lambda x: -x[1])]
    L += ["", "TOP 3 CAREER MATCHES"]
    L += [f"  {i + 1}. {c:<38}{v['fit']:5.0f}%   (fits: {', '.join(v['why'])})" for i, (c, v) in enumerate(r["careers"].items())]
    L += ["", "YOUR 3 POWER-UP MISSIONS"]
    for t, sc in low:
        e, daily, weekly, badge = MISSIONS[t]
        L += [f"  * {t} ({sc:.0f}% -> goal {min(100, sc + 15):.0f}%)", f"      Daily  : {daily}", f"      Weekly : {weekly}", f"      Badge  : {badge}"]
    L += ["", "Note: self-assessment for reflection and fun – not a clinical or hiring tool.", "=" * 56]
    return "\n".join(L)


def section_title(icon, title, sub=""):
    st.markdown(f'<div class="sec"><div class="sec-ico">{icon}</div><div><h2>{title}</h2>'
                f'<p>{sub}</p></div></div>', unsafe_allow_html=True)


def quality_rings(scores):
    """Dashboard of 10 progress rings - one ring per quality, colour shows the level."""
    names = list(scores.keys()); cols = 5
    fig = go.Figure()
    for i, name in enumerate(names):
        sc = float(scores[name]); col = level(sc)[2]
        row, c = divmod(i, cols)
        x0, x1 = c / cols + 0.012, (c + 1) / cols - 0.012
        y0, y1 = (0.54, 0.97) if row == 0 else (0.06, 0.49)
        fig.add_trace(go.Pie(values=[sc, 100 - sc], hole=0.74, sort=False, direction="clockwise", rotation=0,
                             marker=dict(colors=[col, "#3a3a3a"], line=dict(color=BG, width=2)), textinfo="none",
                             hovertemplate=f"<b>{name}</b><br>{sc:.0f}%<extra></extra>", showlegend=False,
                             domain=dict(x=[x0, x1], y=[y0, y1])))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        fig.add_annotation(x=cx, y=cy, text=f"<b>{sc:.0f}%</b>", showarrow=False, font=dict(size=20, color=col), xref="paper", yref="paper", xanchor="center", yanchor="middle")
        fig.add_annotation(x=cx, y=y0 + 0.01, text=name, showarrow=False, font=dict(size=12, color="#e6e6e6"), xref="paper", yref="paper", xanchor="center", yanchor="top")
    return dark_layout(fig, 430)


# ==================================================
# SIDEBAR
# ==================================================
with st.sidebar:
    st.header("👤 Profile")
    user_name = st.text_input("Your name (for the report)", placeholder="e.g. Hamza Ali", key="user_name")
    st.caption("Tip: answer honestly – how you ARE, not how you want to be.")

    def reset_all():
        # clear sliders, name, text box and results -> ready for the next person
        for k in list(st.session_state.keys()):
            del st.session_state[k]

    st.button("🔄 New person / Reset", on_click=reset_all, width="stretch")

tab_assess, tab_ml = st.tabs(["🧭 Personality Assessment", "🤖 AI Text Analyzer (ML)"])

# ==================================================
# TAB 1 – ASSESSMENT
# ==================================================
with tab_assess:
    cat_tabs = st.tabs(list(QUESTIONS.keys()))
    for ct, (cat, qs) in zip(cat_tabs, QUESTIONS.items()):
        with ct:
            for key, label, _, _ in qs:
                st.slider(label, 1.0, 10.0, 5.0, step=0.5, format="%.1f", key=key)

    st.write("")
    go_btn = st.button("🚀 GENERATE MY PERSONALITY PROFILE", type="primary", width="stretch")

    if go_btn:
        box = st.empty()
        prog = st.progress(0)
        steps = ["🔍 Reading your social patterns…", "🧠 Decoding personality core…", "🚀 Measuring leadership signals…",
                 "🎯 Mapping growth & goals…", "🎯 Assembling your personality profile…"]
        for i, s in enumerate(steps):
            box.info(s)
            for p in range(i * 20, (i + 1) * 20 + 1, 5):
                prog.progress(min(p, 100))
                time.sleep(0.05)
        box.empty()
        prog.empty()
        st.session_state["result"] = analyse(user_name)
        st.session_state["celebrate"] = True

    r = st.session_state.get("result")
    if r:
        if st.session_state.pop("celebrate", False) and r["confidence"] >= 70:
            st.balloons()
        nm, tagline, strengths, watch = TYPES[r["type"]]
        st.markdown("---")

        # ---------- HERO ----------
        letters_html = ""
        for i, (d, (a, b)) in enumerate(DIM_INFO.items()):
            win = a if r["dim"][d] >= 50 else b
            letters_html += (f'<div class="letter" style="animation-delay:{i * 0.25:.2f}s"><b>{win[0]}</b>'
                             f'<span>{win[1]}</span></div>')
        st.markdown(f"""
        <div class="hero">
          <div style="color:#bdbdbd">{r['name']}, your personality type is</div>
          <div class="letters">{letters_html}</div>
          <div class="archetype">{r['type']} · {nm}</div>
          <div class="tagline">“{tagline}”</div>
        </div>""", unsafe_allow_html=True)

        # ---------- KPI CARDS ----------
        section_title("📌", "Your Key Scores", "Confidence and the four category scores")
        k = st.columns(5)
        k[0].metric("🎯 AI Confidence", f"{r['confidence']:.0f}%")
        for col, (cat, sc) in zip(k[1:], r["cats"].items()):
            col.metric(cat, f"{sc:.0f}%", delta=f"{sc - 50:+.0f} vs average")

        c1, c2 = st.columns([1, 1.2])
        with c1:
            g = go.Figure(go.Indicator(mode="gauge+number", value=r["confidence"],
                                       title={"text": "AI Confidence Score"},
                                       number={"suffix": "%"},
                                       gauge={"axis": {"range": [0, 100]}, "bar": {"color": LIGHT_GREEN},
                                              "steps": [{"range": [0, 60], "color": "#4a3a2e"},
                                                        {"range": [60, 80], "color": "#3d4f3f"},
                                                        {"range": [80, 100], "color": "#2d6a4f"}]}))
            st.plotly_chart(dark_layout(g, 300), width="stretch")
            st.caption("How clearly your answers point to one type (self-assessment, not a clinical measure).")
        with c2:
            st.markdown("##### ⚖️ Your four dimensions")
            html = ""
            for i, (d, (a, b)) in enumerate(DIM_INFO.items()):
                p = r["dim"][d]
                win, lose, strength = (a, b, p) if p >= 50 else (b, a, 100 - p)
                html += bar_html(f"{win[1]} <span style='color:#888'>vs {lose[1]}</span>", strength,
                                 f"linear-gradient(90deg,{GREEN},{LIGHT_GREEN})", i * 0.2, right=f"{strength:.0f}%")
            st.markdown(f'<div class="card">{html}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="card"><h4>💪 Strengths</h4>{strengths}<br><br><h4>⚠️ Watch-out</h4>{watch}</div>',
                        unsafe_allow_html=True)

        # ---------- PERSONALITY PROFILE RINGS ----------
        section_title("🎯", "Your Personality Profile", "One ring for each of your 10 qualities – the fuller the ring, the stronger the quality")
        st.plotly_chart(quality_rings(r["traits"]), width="stretch")
        st.caption("🟢 Elite (80%+)    🟡 Average (60–79%)    🔴 Needs Improvement (below 60%)")

        # ---------- STRENGTH METER ----------
        section_title("🏅", "Strength Meter", "Elite, Average or Needs Improvement for every quality")
        mc = st.columns(2)
        items = sorted(r["traits"].items(), key=lambda x: -x[1])
        for idx, col in enumerate(mc):
            html = ""
            for j, (t, s) in enumerate(items[idx::2]):
                lv, cls, color = level(s)
                html += bar_html(t, s, color, j * 0.15, badge=(lv, cls))
            col.markdown(f'<div class="card">{html}</div>', unsafe_allow_html=True)

        # ---------- TOP 3 CAREERS ----------
        section_title("💼", "Your Top 3 Careers", "Picked from 62 careers – the ones that fit your quality profile best")
        medals = ["🥇", "🥈", "🥉"]
        cc = st.columns(3)
        for i, (cname, v) in enumerate(r["careers"].items()):
            cc[i].markdown(
                f'<div class="job" style="animation-delay:{i * .25}s"><div class="job-medal">{medals[i]}</div>'
                f'<div class="job-name">{cname}</div><div class="pct">{v["fit"]:.0f}%</div><small>match</small>'
                f'<div class="job-why">Why it fits: <b>{v["why"][0]}</b> &amp; <b>{v["why"][1]}</b></div></div>',
                unsafe_allow_html=True)

        # ---------- POWER-UP MISSIONS ----------
        best = max(r["traits"].items(), key=lambda x: x[1])
        section_title("🚀", "Your 3 Power-Up Missions", "Small daily steps for your 3 weakest qualities – about 15 minutes a day")
        st.markdown(f'<div class="super">⭐ Your superpower is <b>{best[0]}</b> ({best[1]:.0f}%). Use it to power every mission below.</div>',
                    unsafe_allow_html=True)
        mc = st.columns(3)
        for i, (t, sc) in enumerate(sorted(r["traits"].items(), key=lambda x: x[1])[:3]):
            emo, daily, weekly, badge = MISSIONS[t]
            goal = min(100, sc + 15)
            mc[i].markdown(
                f'<div class="mission" style="animation-delay:{i * .25}s"><div class="m-emoji">{emo}</div>'
                f'<div class="m-title">{t}</div>'
                f'<div class="m-bar"><div class="m-now" style="--w:{sc:.0f}%"></div><div class="m-goal" style="left:{goal:.0f}%"></div></div>'
                f'<div class="m-score">{sc:.0f}% <span>→ goal {goal:.0f}%</span></div>'
                f'<div class="m-line">🔥 <b>Daily:</b> {daily}</div><div class="m-line">🏆 <b>Weekly:</b> {weekly}</div>'
                f'<div class="m-badge">🎖️ Unlock the “{badge}” badge</div></div>', unsafe_allow_html=True)
        st.caption("After 30 days, retake the test and see how far your bars moved.")

        # ---------- DOWNLOAD ----------
        section_title("📄", "Take It With You", "Download your report or your scores")
        d1, d2 = st.columns(2)
        d1.download_button("📄 Download Personality Report", build_report(r), file_name=f"Insight360_Report_{r['name']}.txt",
                           mime="text/plain", width="stretch")
        csv = pd.DataFrame({"Quality": list(r["traits"]), "Score": [round(v, 1) for v in r["traits"].values()]}).to_csv(index=False)
        d2.download_button("📊 Download Scores (CSV)", csv, file_name=f"Insight360_Scores_{r['name']}.csv",
                           mime="text/csv", width="stretch")

# ==================================================
# TAB 2 – ML TEXT ANALYZER
# ==================================================
@st.cache_resource(show_spinner="Loading ML model…")
def get_model():
    import ml_engine
    if not os.path.exists("mindscope_model.joblib"):
        return None, "mindscope_model.joblib not found. Put it next to app.py (or run `python train_model.py mbti_1.csv`)."
    try:
        return ml_engine.load_model("mindscope_model.joblib"), None
    except Exception as e:  # version mismatch etc.
        return None, f"Model could not be loaded ({type(e).__name__}). Re-create it with `python train_model.py mbti_1.csv`."


with tab_ml:
    section_title("🤖", "Predict Personality From Your Writing", "Paste 10 or more posts and let the ML model read your style")
    st.write("Paste **10+ messages, tweets or forum posts** (one per line). The model was trained on 8,675 people "
             "(MBTI forum dataset) using TF-IDF text + 32 engineered features (sentiment, punctuation, vocabulary, word-groups).")
    text = st.text_area("Your posts (one per line)", height=220, key="ml_text", placeholder="I love planning trips with friends...\nHonestly I'd rather stay home with a book...")
    if st.button("🔮 Analyze my writing", type="primary", key="ml_btn"):
        posts = [p for p in text.split("\n") if len(p.strip()) > 3]
        model, err = get_model()
        if err:
            st.error(err)
        elif len(posts) < 10:
            st.warning(f"Please enter at least 10 posts (you entered {len(posts)}). Short input gives unreliable results.")
        else:
            import ml_engine
            with st.spinner("Analysing your writing style…"):
                ptype, probs, feats = ml_engine.predict_from_posts(model, posts)
                time.sleep(0.6)
            st.markdown(f'<div class="hero"><div style="color:#bdbdbd">Your writing suggests</div>'
                        f'<div class="archetype" style="font-size:2.6rem;color:#52b788">{ptype}</div>'
                        f'<div class="archetype">{TYPES[ptype][0]}</div><div class="tagline">“{TYPES[ptype][1]}”</div></div>',
                        unsafe_allow_html=True)
            names = {lt: nm_ for pair in DIM_INFO.values() for lt, nm_ in pair}
            html = ""
            for i, (d, p) in enumerate(probs.items()):
                p = float(np.clip(p, 0.02, 0.98))
                first, second = ml_engine.LETTERS[d]
                win, pct = (first, p) if p >= .5 else (second, 1 - p)
                html += bar_html(names[win], pct * 100, f"linear-gradient(90deg,{GREEN},{LIGHT_GREEN})", i * .2)
            st.markdown(f'<div class="card"><h4>Model certainty per letter</h4>{html}</div>', unsafe_allow_html=True)
            m = st.columns(4)
            m[0].metric("😊 Avg sentiment", f"{feats['avg_sentiment']:+.2f}")
            m[1].metric("📚 Lexical diversity", f"{feats['lexical_diversity']:.2f}")
            m[2].metric("🧠 Think vs Feel", f"{feats['think_vs_feel'] * 100:.0f}% T")
            m[3].metric("❓ Questions / post", f"{feats['questions_per_post']:.2f}")
            r = st.session_state.get("result")
            if r:
                same = sum(a == b for a, b in zip(ptype, r["type"]))
                st.info(f"Compared with your slider result **{r['type']}**: {same}/4 letters match.")
            st.caption("Per-letter accuracy of this model on unseen data is roughly 64–79% (all 16 types ≈ 30%). Treat it as a fun hint, not a diagnosis.")

# ==================================================
# HOW TO USE
# ==================================================
st.markdown("---")

with st.expander("📖 How To Use Insight360"):
    st.subheader("Step 1")
    st.write("Move each slider from 1 to 10 to match your personality, habits and behaviour.")

    st.subheader("Step 2")
    st.write("Complete all assessment sections:")
    st.markdown("""
    - 👥 Social Intelligence
    - 🧠 Personality Core
    - 🚀 Leadership
    - 🎯 Growth & Goals
    """)

    st.subheader("Step 3")
    st.write("Click **🚀 GENERATE MY PERSONALITY PROFILE**")

    st.subheader("Step 4")
    st.write("View your results:")
    st.markdown("""
    - 🎯 Personality Type
    - 📊 AI Confidence Score
    - 🎯 Personality Profile rings + strength meter
    - 💼 Your Top 3 Careers (from 62)
    - 🚀 3 Power-Up Missions
    """)

    st.subheader("Step 5")
    st.write("Download your report using the **📄 Download Personality Report** button.")

    st.subheader("Score Guide")
    score_guide = pd.DataFrame({
        "Score": ["1-2", "3-4", "5", "6-7", "8-9", "10"],
        "Meaning": ["Very Low", "Low", "Average", "Good", "High", "Exceptional"],
    })
    st.table(score_guide)

    st.subheader("Required Libraries")
    st.code("streamlit\npandas\nnumpy\nplotly\nscikit-learn\nscipy\njoblib\nvaderSentiment", language="text")

    st.subheader("Run Application")
    st.code("streamlit run app.py", language="bash")

st.caption("Insight360 · for self-reflection and learning – not a clinical, hiring or diagnostic tool.")
