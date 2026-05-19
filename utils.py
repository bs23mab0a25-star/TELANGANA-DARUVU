# utils.py

def get_base_css():
    return """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Telugu:wght@400;500;600;700&family=Poppins:wght@400;500;600;700&display=swap');

    :root {
        --kakatiya-brown: #8B4513;
        --bathukamma-yellow: #FFD700;
        --dappu-red: #DC143C;
        --bg-main: #FEFCF8;
        --text-dark: #2C1810;
        --text-muted: #6B4C3B;
    }

    html, body, [class*="css"] {
        font-family: 'Poppins', 'Noto Sans Telugu', sans-serif;
    }

    .stApp {
        background-color: #FEFCF8 !important;
    }

    /* Toranam watermark */
    .stApp::before {
        content: "🔶🔶🔶";
        position: fixed;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        font-size: 300px;
        opacity: 0.02;
        pointer-events: none;
        z-index: 0;
    }

    /* Header */
    .main-header {
        background: linear-gradient(135deg, #8B4513 0%, #A0522D 50%, #6B3410 100%);
        padding: 1rem 1.5rem;
        border-radius: 0 0 20px 20px;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 20px rgba(139,69,19,0.3);
    }

    .app-title {
        font-size: 2rem;
        font-weight: 700;
        color: #FFD700;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        margin: 0;
        font-family: 'Noto Sans Telugu', 'Poppins', sans-serif;
    }

    .app-tagline {
        font-size: 0.85rem;
        color: #FFE4B5;
        margin: 0;
        font-family: 'Noto Sans Telugu', sans-serif;
    }

    /* Artist Cards */
    .artist-card {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 1rem;
        border: 1px solid #F0E6D8;
        box-shadow: 0 2px 12px rgba(139,69,19,0.08);
        margin-bottom: 1rem;
        transition: transform 0.2s, box-shadow 0.2s;
    }

    .artist-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 24px rgba(139,69,19,0.15);
    }

    .artist-name {
        font-size: 1.05rem;
        font-weight: 600;
        color: #8B4513;
        margin-bottom: 0.25rem;
    }

    .artist-meta {
        font-size: 0.8rem;
        color: #6B4C3B;
        margin-bottom: 0.5rem;
    }

    /* Rating stars */
    .rating {
        color: #FFD700;
        font-size: 0.9rem;
    }

    /* Price tag */
    .price-tag {
        background: linear-gradient(135deg, #8B4513, #A0522D);
        color: #FFD700;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
    }

    /* Category cards */
    .category-card {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 1.25rem 1rem;
        text-align: center;
        border: 2px solid #F0E6D8;
        cursor: pointer;
        transition: all 0.2s;
        box-shadow: 0 2px 8px rgba(139,69,19,0.06);
    }

    .category-card:hover {
        border-color: #8B4513;
        background: #FFF8F0;
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(139,69,19,0.12);
    }

    .category-emoji {
        font-size: 2rem;
        display: block;
        margin-bottom: 0.5rem;
    }

    .category-name {
        font-size: 0.8rem;
        font-weight: 600;
        color: #8B4513;
    }

    /* Hero Banner */
    .hero-banner {
        background: linear-gradient(135deg, #8B4513 0%, #DC143C 50%, #8B0000 100%);
        border-radius: 20px;
        padding: 2rem;
        color: white;
        text-align: center;
        margin-bottom: 1.5rem;
        position: relative;
        overflow: hidden;
    }

    .hero-banner::before {
        content: "🥁 🎭 💃 🎵 🪆";
        position: absolute;
        top: -20px;
        left: 0;
        right: 0;
        font-size: 60px;
        opacity: 0.1;
        letter-spacing: 20px;
    }

    .hero-title {
        font-size: 1.8rem;
        font-weight: 700;
        color: #FFD700;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.4);
        font-family: 'Noto Sans Telugu', 'Poppins', sans-serif;
    }

    .hero-subtitle {
        font-size: 1rem;
        color: #FFE4B5;
        margin-top: 0.5rem;
    }

    /* Section headers */
    .section-header {
        font-size: 1.3rem;
        font-weight: 700;
        color: #8B4513;
        border-left: 4px solid #DC143C;
        padding-left: 0.75rem;
        margin-bottom: 1rem;
        font-family: 'Noto Sans Telugu', 'Poppins', sans-serif;
    }

    /* Status badges */
    .badge-confirmed  { background: #D4EDDA; color: #155724; padding: 3px 12px; border-radius: 20px; font-size: 0.78rem; font-weight: 600; }
    .badge-pending    { background: #FFF3CD; color: #856404; padding: 3px 12px; border-radius: 20px; font-size: 0.78rem; font-weight: 600; }
    .badge-completed  { background: #D1ECF1; color: #0C5460; padding: 3px 12px; border-radius: 20px; font-size: 0.78rem; font-weight: 600; }
    .badge-cancelled  { background: #F8D7DA; color: #721C24; padding: 3px 12px; border-radius: 20px; font-size: 0.78rem; font-weight: 600; }

    /* Booking card */
    .booking-card {
        background: white;
        border-radius: 12px;
        padding: 1rem 1.25rem;
        border: 1px solid #F0E6D8;
        margin-bottom: 0.75rem;
        box-shadow: 0 2px 8px rgba(139,69,19,0.06);
    }

    /* Divider */
    .divider {
        border: none;
        border-top: 2px dashed #F0E6D8;
        margin: 1.5rem 0;
    }

    /* Primary button override */
    .stButton > button {
        background: linear-gradient(135deg, #8B4513, #A0522D) !important;
        color: #FFD700 !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        transition: all 0.2s !important;
        font-family: 'Poppins', sans-serif !important;
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #A0522D, #8B4513) !important;
        box-shadow: 0 4px 12px rgba(139,69,19,0.35) !important;
        transform: translateY(-1px) !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #FFF8F0 0%, #FEFCF8 100%) !important;
        border-right: 2px solid #F0E6D8 !important;
    }

    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stSlider label {
        color: #8B4513 !important;
        font-weight: 600 !important;
    }

    /* Input fields */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        border: 1.5px solid #E8D5C4 !important;
        border-radius: 10px !important;
        background: #FEFCF8 !important;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #8B4513 !important;
        box-shadow: 0 0 0 2px rgba(139,69,19,0.15) !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background: #FFF8F0 !important;
        border-radius: 10px !important;
        padding: 4px !important;
    }

    .stTabs [data-baseweb="tab"] {
        color: #8B4513 !important;
        font-weight: 500 !important;
    }

    .stTabs [aria-selected="true"] {
        background: #8B4513 !important;
        color: #FFD700 !important;
        border-radius: 8px !important;
    }

    /* Metrics */
    [data-testid="metric-container"] {
        background: white;
        border-radius: 12px;
        padding: 0.75rem 1rem;
        border: 1px solid #F0E6D8;
        box-shadow: 0 2px 8px rgba(139,69,19,0.06);
    }

    [data-testid="metric-container"] [data-testid="stMetricLabel"] {
        color: #6B4C3B !important;
    }

    [data-testid="metric-container"] [data-testid="stMetricValue"] {
        color: #8B4513 !important;
    }

    /* Footer */
    .footer {
        background: linear-gradient(135deg, #2C1810, #3D2316);
        color: #FFE4B5;
        padding: 1.5rem;
        border-radius: 20px 20px 0 0;
        margin-top: 2rem;
        text-align: center;
    }

    .footer-title {
        color: #FFD700;
        font-size: 1.1rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }

    /* Hide default streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """


def render_header(subtitle=""):
    import streamlit as st
    st.markdown(f"""
    <div class="main-header">
        <p class="app-title">🥁 Telangana Daruvu</p>
        <p class="app-tagline">మట్టి పాట నుండి Mobile దాకా {' | ' + subtitle if subtitle else ''}</p>
    </div>
    """, unsafe_allow_html=True)


def render_artist_card_html(artist, show_book_btn=False):
    stars = "⭐" * int(artist["rating"]) + ("½" if artist["rating"] % 1 >= 0.5 else "")
    return f"""
    <div class="artist-card">
        <div class="artist-name">{artist['name']}</div>
        <div class="artist-meta">
            📍 {artist['location']} &nbsp;|&nbsp; 👥 {artist['members']} members &nbsp;|&nbsp; 🎭 {artist['category_name']}
        </div>
        <div style="display:flex; align-items:center; gap:0.5rem; margin-bottom:0.5rem;">
            <span class="rating">{stars}</span>
            <span style="font-size:0.8rem;color:#6B4C3B;">{artist['rating']} ({artist['reviews_count']} reviews)</span>
        </div>
        <span class="price-tag">₹{artist['price_per_event']:,}/event</span>
    </div>
    """


def render_footer():
    import streamlit as st
    st.markdown("""
    <div class="footer">
        <div class="footer-title">🥁 Telangana Daruvu</div>
        <p style="margin:0; font-size:0.85rem;">మట్టి పాట నుండి Mobile దాకా</p>
        <hr style="border-color:#5C3317; margin:0.75rem 0;">
        <div style="display:flex; justify-content:center; gap:2rem; flex-wrap:wrap; font-size:0.82rem;">
            <span>📞 1800-DARUVU</span>
            <span>📧 info@telangandaruvu.in</span>
            <span>🌐 www.telangandaruvu.in</span>
        </div>
        <p style="margin-top:0.75rem; font-size:0.75rem; color:#8B6347;">
            © 2025 Telangana Daruvu | Supporting Folk Artists of Telangana 🙏
        </p>
    </div>
    """, unsafe_allow_html=True)
