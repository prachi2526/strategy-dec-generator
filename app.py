import streamlit as st
from researcher import research_company
from strategist import build_strategy
from deck_builder import build_deck

st.set_page_config(
    page_title="Strategy Deck Generator",
    page_icon="💡",
    layout="wide"
)

st.markdown("""
<style>
    .main { background-color: #f8f9fa; }
    .stApp { background-color: #f8f9fa; }
    .hero {
        background: linear-gradient(135deg, #002855 0%, #00543A 100%);
        padding: 3rem 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        text-align: center;
    }
    .hero h1 {
        color: white;
        font-size: 2.8rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    .hero p {
        color: #a8c4d4;
        font-size: 1.1rem;
    }
    .example-label {
        font-size: 0.85rem;
        font-weight: 600;
        color: #666;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.5rem;
    }
    .section-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        border-left: 4px solid #00543A;
        box-shadow: 0 1px 4px rgba(0,0,0,0.06);
    }
    .section-card h4 {
        color: #002855;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-transform: uppercase;
        font-size: 0.8rem;
        letter-spacing: 0.1em;
    }
    .download-area {
        background: linear-gradient(135deg, #00543A, #007a55);
        border-radius: 12px;
        padding: 2rem;
        text-align: center;
        margin: 1.5rem 0;
    }
    .footer {
        text-align: center;
        color: #999;
        font-size: 0.8rem;
        margin-top: 3rem;
        padding-top: 1rem;
        border-top: 1px solid #eee;
    }
</style>
""", unsafe_allow_html=True)

# Hero
st.markdown("""
<div class="hero">
    <h1>💡 Strategy Deck Generator</h1>
    <p>Enter a company and business problem — get a BCG-style PowerPoint deck backed by real web research</p>
</div>
""", unsafe_allow_html=True)

# Examples
EXAMPLES = [
    ("Netflix", "subscriber growth slowdown"),
    ("Spotify", "podcast monetization strategy"),
    ("Tesla", "increasing competition in EV market"),
    ("Airbnb", "regulatory pressure in major cities"),
]

st.markdown('<div class="example-label">Try an example</div>', unsafe_allow_html=True)
cols = st.columns(4)
for i, (company, problem) in enumerate(EXAMPLES):
    if cols[i].button(f"**{company}**\n{problem}", use_container_width=True):
        st.session_state.company = company
        st.session_state.problem = problem

st.divider()

# Input
col1, col2 = st.columns(2)
with col1:
    company = st.text_input(
        "🏢 Company name",
        value=st.session_state.get("company", ""),
        placeholder="e.g. Netflix"
    )
with col2:
    problem = st.text_input(
        "❓ Business problem",
        value=st.session_state.get("problem", ""),
        placeholder="e.g. subscriber growth slowdown"
    )

st.markdown("<br>", unsafe_allow_html=True)
generate = st.button("⚡ Generate Strategy Deck", type="primary", use_container_width=True)

if generate:
    if not company.strip() or not problem.strip():
        st.warning("Please enter both a company name and a business problem.")
    else:
        progress = st.progress(0, text="Starting research...")

        with st.spinner(""):
            progress.progress(20, text="🔍 Searching the web for real data...")
            research_data = research_company(company, problem)
            progress.progress(50, text=f"✅ Found {len(research_data['sources'])} sources — building strategy...")
            strategy = build_strategy(research_data)
            sections = strategy["sections"]
            progress.progress(80, text="📊 Generating PowerPoint deck...")
            output_path = f"{company.replace(' ', '_')}_strategy_deck.pptx"
            build_deck(strategy, output_path)
            progress.progress(100, text="✅ Done!")

        st.success(f"Strategy deck for **{company}** is ready!")

        st.markdown('<div class="download-area">', unsafe_allow_html=True)
        with open(output_path, "rb") as f:
            st.download_button(
                label="⬇️ Download PowerPoint Deck",
                data=f,
                file_name=output_path,
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                use_container_width=True
            )
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("### Strategy Breakdown")
        for title, key in [
            ("Executive Summary", "EXECUTIVE SUMMARY"),
            ("Situation", "SITUATION"),
            ("Complication", "COMPLICATION"),
            ("Resolution", "RESOLUTION"),
            ("Key Facts", "KEY FACTS"),
        ]:
            st.markdown(f"""
            <div class="section-card">
                <h4>{title}</h4>
                <p style="color:#333; line-height:1.7">{sections.get(key, "").replace(chr(10), "<br>")}</p>
            </div>
            """, unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    Powered by LangChain · Groq · Llama 3.3 70B · Tavily · python-pptx
</div>
""", unsafe_allow_html=True)