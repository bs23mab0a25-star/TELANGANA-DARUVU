# Home.py

import streamlit as st
from data import (
    CATEGORIES, get_top_artists, UPCOMING_EVENTS, LOCATIONS,
    SAMPLE_BOOKINGS
)
from utils import get_base_css, render_header, render_footer

st.set_page_config(
    page_title="Telangana Daruvu - Folk Artist Booking",
    page_icon="🥁",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(get_base_css(), unsafe_allow_html=True)

# ── Session State Init ──────────────────────────────────────────────────────
if "bookings" not in st.session_state:
    st.session_state.bookings = SAMPLE_BOOKINGS.copy()
if "selected_artist_id" not in st.session_state:
    st.session_state.selected_artist_id = None
if "booking_artist" not in st.session_state:
    st.session_state.booking_artist = None
if "selected_location" not in st.session_state:
    st.session_state.selected_location = "All Locations"

# ── Header ──────────────────────────────────────────────────────────────────
col_logo, col_loc = st.columns([3, 1])
with col_logo:
    render_header()
with col_loc:
    st.markdown("<div style='margin-top:1rem;'>", unsafe_allow_html=True)
    selected_loc = st.selectbox(
        "📍 Location",
        LOCATIONS,
        index=LOCATIONS.index(st.session_state.selected_location),
        label_visibility="collapsed",
    )
    st.session_state.selected_location = selected_loc
    st.markdown("</div>", unsafe_allow_html=True)

# ── Hero Banner ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
    <div class="hero-title">తెలంగాణ కళాకారులను Celebrate చేయండి! 🎊</div>
    <div class="hero-subtitle">Book authentic folk artists for your weddings, festivals & celebrations</div>
    <div style="margin-top:0.75rem; font-size:2rem;">🥁 💃 🎭 🎵 🪆 📯</div>
</div>
""", unsafe_allow_html=True)

# ── Search ───────────────────────────────────────────────────────────────────
search_col, btn_col = st.columns([5, 1])
with search_col:
    search_query = st.text_input(
        "🔍 Search artists",
        placeholder="Search 'Dappu', 'Perini', 'Oggu Katha'...",
        label_visibility="collapsed",
    )
with btn_col:
    search_btn = st.button("🔍 Search", use_container_width=True)

if search_query or search_btn:
    if search_query:
        from data import ARTISTS
        results = [a for a in ARTISTS if
                   search_query.lower() in a["name"].lower() or
                   search_query.lower() in a["category_name"].lower() or
                   search_query.lower() in a["location"].lower()]
        if results:
            st.markdown(f'<div class="section-header">🔍 Search Results for "{search_query}"</div>', unsafe_allow_html=True)
            for artist in results:
                c1, c2 = st.columns([3, 1])
                with c1:
                    stars = "⭐" * int(artist["rating"])
                    st.markdown(f"""
                    <div class="artist-card">
                        <div class="artist-name">{artist['name']}</div>
                        <div class="artist-meta">📍 {artist['location']} | 👥 {artist['members']} members | 🎭 {artist['category_name']}</div>
                        <div>{stars} {artist['rating']} ({artist['reviews_count']} reviews)</div>
                        <span class="price-tag">₹{artist['price_per_event']:,}/event</span>
                    </div>
                    """, unsafe_allow_html=True)
                with c2:
                    if st.button("View Details", key=f"search_view_{artist['id']}"):
                        st.session_state.selected_artist_id = artist["id"]
                        st.switch_page("pages/2_Artist_Detail.py")
        else:
            st.info(f"No artists found for '{search_query}'. Try 'Dappu', 'Perini' or a city name.")
        st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Categories ───────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🎭 Explore Categories</div>', unsafe_allow_html=True)

if "filter_category" not in st.session_state:
    st.session_state.filter_category = "All Categories"

cat_cols = st.columns(4)
for i, cat in enumerate(CATEGORIES):
    with cat_cols[i % 4]:
        st.markdown(f"""
        <div class="category-card">
            <span class="category-emoji">{cat['emoji']}</span>
            <div class="category-name">{cat['name']}</div>
            <div style="font-size:0.7rem; color:#9B7B6B; margin-top:3px;">{cat['desc']}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"Browse", key=f"cat_{cat['id']}", use_container_width=True):
            st.session_state.filter_category = cat["name"]
            st.switch_page("pages/1_Artists.py")

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Top Artists ──────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">⭐ Top Dappu Teams Near You</div>', unsafe_allow_html=True)

top_artists = get_top_artists(4)
art_cols = st.columns(4)
for i, artist in enumerate(top_artists):
    with art_cols[i]:
        stars = "⭐" * int(artist["rating"])
        st.markdown(f"""
        <div class="artist-card">
            <div style="text-align:center; font-size:2.5rem; margin-bottom:0.5rem;">🥁</div>
            <div class="artist-name" style="text-align:center;">{artist['name']}</div>
            <div class="artist-meta" style="text-align:center;">
                📍 {artist['location']}<br>
                👥 {artist['members']} members | 🎭 {artist['category_name']}
            </div>
            <div style="text-align:center; margin:0.4rem 0;">{stars} {artist['rating']}</div>
            <div style="text-align:center;">
                <span class="price-tag">₹{artist['price_per_event']:,}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        col_b1, col_b2 = st.columns(2)
        with col_b1:
            if st.button("📋 View", key=f"view_{artist['id']}", use_container_width=True):
                st.session_state.selected_artist_id = artist["id"]
                st.switch_page("pages/2_Artist_Detail.py")
        with col_b2:
            if st.button("🎯 Book", key=f"book_{artist['id']}", use_container_width=True):
                st.session_state.booking_artist = artist
                st.switch_page("pages/3_Booking.py")

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Upcoming Events ──────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📅 Upcoming Events & Festivals</div>', unsafe_allow_html=True)

ev_cols = st.columns(2)
for i, event in enumerate(UPCOMING_EVENTS):
    with ev_cols[i % 2]:
        st.info(f"{event['emoji']} **{event['name']}**  \n📅 {event['date']} | 📍 {event['location']}")

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Stats Banner ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🏆 Our Impact</div>', unsafe_allow_html=True)
m1, m2, m3, m4 = st.columns(4)
with m1: st.metric("🎭 Folk Artists", "500+", "+50 this month")
with m2: st.metric("🎊 Events Booked", "10,000+", "+200 this month")
with m3: st.metric("📍 Districts", "33", "All of Telangana")
with m4: st.metric("⭐ Avg Rating", "4.7", "+0.1")

# ── Navigation Tip ────────────────────────────────────────────────────────────
st.markdown("<hr class='divider'>", unsafe_allow_html=True)
ncol1, ncol2, ncol3 = st.columns(3)
with ncol1:
    if st.button("🎭 Browse All Artists", use_container_width=True):
        st.switch_page("pages/1_Artists.py")
with ncol2:
    if st.button("📋 My Bookings", use_container_width=True):
        st.switch_page("pages/4_My_Bookings.py")
with ncol3:
    if st.button("🎨 Artist Dashboard", use_container_width=True):
        st.switch_page("pages/5_Artist_Dashboard.py")

render_footer()
