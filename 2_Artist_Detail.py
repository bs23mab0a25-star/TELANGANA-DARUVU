# pages/2_Artist_Detail.py

import streamlit as st
import pandas as pd
from datetime import date, datetime
from data import get_artist_by_id, get_reviews_by_artist, ARTISTS
from utils import get_base_css, render_header, render_footer

st.set_page_config(
    page_title="Artist Detail | Telangana Daruvu",
    page_icon="🎭",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(get_base_css(), unsafe_allow_html=True)

# ── Session State ─────────────────────────────────────────────────────────────
if "bookings" not in st.session_state:
    from data import SAMPLE_BOOKINGS
    st.session_state.bookings = SAMPLE_BOOKINGS.copy()
if "booking_artist" not in st.session_state:
    st.session_state.booking_artist = None

render_header("Artist Profile")

# ── Resolve Artist ─────────────────────────────────────────────────────────────
artist_id = st.session_state.get("selected_artist_id")

if not artist_id:
    st.warning("⚠️ No artist selected. Please go back and select an artist.")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🏠 Go Home"):
            st.switch_page("Home.py")
    with col2:
        if st.button("🎭 Browse Artists"):
            st.switch_page("pages/1_Artists.py")
    st.stop()

artist = get_artist_by_id(artist_id)
if not artist:
    st.error("Artist not found.")
    if st.button("← Back to Artists"):
        st.switch_page("pages/1_Artists.py")
    st.stop()

reviews = get_reviews_by_artist(artist_id)

# ── Back Button ────────────────────────────────────────────────────────────────
if st.button("← Back to Artists"):
    st.switch_page("pages/1_Artists.py")

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Artist Header ─────────────────────────────────────────────────────────────
col_img, col_info = st.columns([1, 2])

with col_img:
    st.markdown("""
    <div style="background:linear-gradient(135deg,#8B4513,#DC143C);
                border-radius:20px; padding:2rem; text-align:center;
                box-shadow:0 4px 20px rgba(139,69,19,0.3);">
        <div style="font-size:5rem;">🥁</div>
        <div style="color:#FFD700; font-size:1.1rem; font-weight:700; margin-top:0.5rem;">
            Folk Artist
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="background:white; border-radius:12px; padding:1rem; margin-top:1rem;
                border:1px solid #F0E6D8; text-align:center;">
        <div style="font-size:0.85rem; color:#6B4C3B; margin-bottom:0.5rem;">📞 Contact</div>
        <div style="font-weight:600; color:#8B4513;">{artist['phone']}</div>
        <div style="font-size:0.8rem; color:#9B7B6B;">{artist['email']}</div>
    </div>
    """, unsafe_allow_html=True)

with col_info:
    stars = "⭐" * int(artist["rating"]) + ("✨" if artist["rating"] % 1 >= 0.5 else "")
    st.markdown(f"""
    <div style="background:white; border-radius:16px; padding:1.5rem; border:1px solid #F0E6D8;
                box-shadow:0 2px 12px rgba(139,69,19,0.08);">
        <div style="font-size:1.5rem; font-weight:700; color:#8B4513;">{artist['name']}</div>
        <div style="color:#6B4C3B; margin:0.4rem 0;">🎭 {artist['category_name']}</div>

        <div style="display:flex; flex-wrap:wrap; gap:0.75rem; margin:0.75rem 0;">
            <div style="background:#FFF3E0; border-radius:8px; padding:0.5rem 0.75rem; text-align:center;">
                <div style="font-size:0.75rem; color:#8B4513;">👥 Team Size</div>
                <div style="font-weight:700; color:#6B3410;">{artist['members']} members</div>
            </div>
            <div style="background:#FFF3E0; border-radius:8px; padding:0.5rem 0.75rem; text-align:center;">
                <div style="font-size:0.75rem; color:#8B4513;">🏅 Experience</div>
                <div style="font-weight:700; color:#6B3410;">{artist['experience_years']}+ years</div>
            </div>
            <div style="background:#FFF3E0; border-radius:8px; padding:0.5rem 0.75rem; text-align:center;">
                <div style="font-size:0.75rem; color:#8B4513;">⭐ Rating</div>
                <div style="font-weight:700; color:#6B3410;">{artist['rating']}/5.0</div>
            </div>
            <div style="background:#FFF3E0; border-radius:8px; padding:0.5rem 0.75rem; text-align:center;">
                <div style="font-size:0.75rem; color:#8B4513;">📍 Location</div>
                <div style="font-weight:700; color:#6B3410;">{artist['location']}</div>
            </div>
        </div>

        <div style="margin:0.5rem 0;">{stars} <span style="color:#6B4C3B; font-size:0.9rem;">{artist['rating']} ({artist['reviews_count']} reviews)</span></div>

        <div style="color:#5C3D2E; font-size:0.9rem; line-height:1.6; margin:0.75rem 0;">
            {artist['description']}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # CTA Buttons
    st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)
    cta1, cta2, cta3 = st.columns(3)
    with cta1:
        if st.button("🎯 Book This Artist", use_container_width=True):
            st.session_state.booking_artist = artist
            st.switch_page("pages/3_Booking.py")
    with cta2:
        if st.button(f"📞 Call Artist", use_container_width=True):
            st.toast(f"📞 Calling {artist['phone']}...", icon="📞")
    with cta3:
        if st.button("❤️ Save Artist", use_container_width=True):
            st.toast("❤️ Saved to favourites!", icon="❤️")

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Awards & Languages ────────────────────────────────────────────────────────
aw_col, lang_col = st.columns(2)
with aw_col:
    st.markdown('<div class="section-header">🏆 Awards & Recognition</div>', unsafe_allow_html=True)
    for award in artist.get("awards", []):
        st.markdown(f"""
        <div style="background:#FFF3E0; border-left:4px solid #FFD700;
                    border-radius:0 10px 10px 0; padding:0.5rem 0.75rem; margin-bottom:0.5rem;
                    color:#6B3410; font-size:0.85rem;">
            🏅 {award}
        </div>
        """, unsafe_allow_html=True)

with lang_col:
    st.markdown('<div class="section-header">🗣️ Languages</div>', unsafe_allow_html=True)
    for lang in artist.get("languages", []):
        st.markdown(f"""
        <span style="background:#8B4513; color:#FFD700; border-radius:20px;
                     padding:4px 14px; margin-right:6px; font-size:0.85rem; font-weight:600;">
            {lang}
        </span>
        """, unsafe_allow_html=True)

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Pricing Table ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">💰 Pricing Packages</div>', unsafe_allow_html=True)

pricing_data = {
    "Package": ["Per Event", "Half Day (4 hrs)", "Full Day (8 hrs)"],
    "Price (₹)": [
        f"₹{artist['price_per_event']:,}",
        f"₹{artist['price_half_day']:,}",
        f"₹{artist['price_full_day']:,}",
    ],
    "Members Included": [
        f"{artist['members']}",
        f"{artist['members']}",
        f"{artist['members']}",
    ],
    "Includes": [
        "Instruments + Costumes",
        "Instruments + Costumes + Travel",
        "Full Setup + Instruments + Costumes + Travel + Meals",
    ],
}
pricing_df = pd.DataFrame(pricing_data)
st.dataframe(pricing_df, use_container_width=True, hide_index=True)

st.markdown("""
<div style="background:#FFF3E0; border-radius:10px; padding:0.75rem; font-size:0.82rem; color:#6B4C3B;">
    ℹ️ GST @18% extra. Travel charges may apply beyond 50km. Contact artist for custom packages.
</div>
""", unsafe_allow_html=True)

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Availability Calendar ─────────────────────────────────────────────────────
st.markdown('<div class="section-header">📅 Check Availability</div>', unsafe_allow_html=True)

booked_dates = artist.get("booked_dates", [])
if booked_dates:
    st.markdown(f"""
    <div style="background:#FEF3F2; border:1px solid #F0C0C0; border-radius:10px;
                padding:0.75rem 1rem; margin-bottom:0.75rem; font-size:0.85rem; color:#8B1A1A;">
        🚫 Already booked on: {" | ".join(booked_dates)}
    </div>
    """, unsafe_allow_html=True)

selected_date = st.date_input(
    "Select your event date",
    min_value=date.today(),
    help="Greyed out dates are already booked",
)

if selected_date:
    selected_str = selected_date.strftime("%Y-%m-%d")
    if selected_str in booked_dates:
        st.error(f"❌ Artist is not available on {selected_date.strftime('%d %B %Y')}. Please choose another date.")
    else:
        st.success(f"✅ Artist is available on {selected_date.strftime('%d %B %Y')}!")
        if st.button("🎯 Proceed to Book This Date", use_container_width=True):
            st.session_state.booking_artist = artist
            st.session_state.booking_date = selected_str
            st.switch_page("pages/3_Booking.py")

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Gallery ────────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📸 Performance Gallery</div>', unsafe_allow_html=True)

gal_cols = st.columns(3)
gallery_emojis = ["🥁", "🎭", "💃", "🎵", "🪆", "📯"]
for idx, emoji in enumerate(gallery_emojis):
    with gal_cols[idx % 3]:
        st.markdown(f"""
        <div style="background:linear-gradient(135deg,#8B4513,#DC143C);
                    border-radius:12px; padding:3rem 1rem; text-align:center;
                    margin-bottom:0.75rem; font-size:3rem;">
            {emoji}
        </div>
        """, unsafe_allow_html=True)

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Reviews ────────────────────────────────────────────────────────────────────
st.markdown(f'<div class="section-header">💬 Customer Reviews ({len(reviews)})</div>', unsafe_allow_html=True)

if reviews:
    for review in reviews:
        rev_stars = "⭐" * review["rating"]
        with st.expander(f"{rev_stars} — {review['user']} | {review['date']}"):
            st.markdown(f"""
            <div style="background:#FFF8F0; border-left:4px solid #FFD700; border-radius:0 10px 10px 0;
                        padding:0.75rem 1rem; font-size:0.9rem; color:#5C3D2E; font-style:italic;">
                "{review['comment']}"
            </div>
            """, unsafe_allow_html=True)
else:
    st.info("No reviews yet. Be the first to book and review this artist! 🌟")

# ── Similar Artists ────────────────────────────────────────────────────────────
st.markdown("<hr class='divider'>", unsafe_allow_html=True)
st.markdown('<div class="section-header">🎭 Similar Artists You May Like</div>', unsafe_allow_html=True)

similar = [a for a in ARTISTS if a["category"] == artist["category"] and a["id"] != artist["id"]][:2]
if similar:
    sim_cols = st.columns(len(similar))
    for i, sim in enumerate(similar):
        with sim_cols[i]:
            st.markdown(f"""
            <div class="artist-card" style="text-align:center;">
                <div style="font-size:2.5rem;">🥁</div>
                <div class="artist-name">{sim['name']}</div>
                <div class="artist-meta">📍 {sim['location']}</div>
                <span class="price-tag">₹{sim['price_per_event']:,}</span>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"View {sim['name'][:15]}...", key=f"sim_{sim['id']}", use_container_width=True):
                st.session_state.selected_artist_id = sim["id"]
                st.rerun()

render_footer()
