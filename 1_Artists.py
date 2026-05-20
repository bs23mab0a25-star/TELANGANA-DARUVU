# pages/1_Artists.py

import streamlit as st
from data import ARTISTS, CATEGORIES, LOCATIONS
from utils import get_base_css, render_header, render_footer

st.set_page_config(
    page_title="Artists | Telangana Daruvu",
    page_icon="🎭",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(get_base_css(), unsafe_allow_html=True)

# ── Session State ─────────────────────────────────────────────────────────────
if "bookings" not in st.session_state:
    from data import SAMPLE_BOOKINGS
    st.session_state.bookings = SAMPLE_BOOKINGS.copy()
if "selected_artist_id" not in st.session_state:
    st.session_state.selected_artist_id = None
if "booking_artist" not in st.session_state:
    st.session_state.booking_artist = None
if "filter_category" not in st.session_state:
    st.session_state.filter_category = "All Categories"

# Read pre-selected category from Home page click, then reset it
incoming_category = st.session_state.filter_category
if incoming_category != "All Categories":
    st.session_state.filter_category = "All Categories"

render_header("Browse Artists")

# ── Sidebar Filters ───────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:1rem 0 0.5rem;">
        <span style="font-size:2rem;">🎭</span>
        <h3 style="color:#8B4513; margin:0;">Filter Artists</h3>
    </div>
    """, unsafe_allow_html=True)

    cat_options = ["All Categories"] + [c["name"] for c in CATEGORIES]
    default_cat_idx = cat_options.index(incoming_category) if incoming_category in cat_options else 0
    sel_category = st.selectbox("🎭 Category", cat_options, index=default_cat_idx)

    sel_location = st.selectbox("📍 Location", LOCATIONS)

    price_min, price_max = st.slider(
        "💰 Price Range (₹/event)",
        min_value=0, max_value=20000,
        value=(0, 15000), step=500,
    )

    rating_min = st.slider(
        "⭐ Minimum Rating",
        min_value=1.0, max_value=5.0,
        value=3.5, step=0.1,
    )

    min_exp = st.slider(
        "📅 Min Experience (years)",
        min_value=0, max_value=40,
        value=0, step=1,
    )

    st.markdown("---")
    sort_by = st.radio(
        "🔃 Sort By",
        ["Rating (High→Low)", "Price (Low→High)", "Price (High→Low)", "Experience"],
    )

    st.markdown("---")
    if st.button("🔄 Reset Filters", use_container_width=True):
        st.rerun()

    st.markdown("""
    <div style="background:#FFF3E0; border-radius:10px; padding:0.75rem; margin-top:1rem; font-size:0.8rem; color:#8B4513;">
        💡 <b>Tip:</b> Use sliders to narrow your search and find the perfect artist for your event!
    </div>
    """, unsafe_allow_html=True)

# ── Filter Logic ──────────────────────────────────────────────────────────────
filtered = ARTISTS.copy()

if sel_category != "All Categories":
    filtered = [a for a in filtered if a["category_name"] == sel_category]

if sel_location != "All Locations":
    filtered = [a for a in filtered if a["location"] == sel_location]

filtered = [a for a in filtered if price_min <= a["price_per_event"] <= price_max]
filtered = [a for a in filtered if a["rating"] >= rating_min]
filtered = [a for a in filtered if a["experience_years"] >= min_exp]

if sort_by == "Rating (High→Low)":
    filtered.sort(key=lambda x: x["rating"], reverse=True)
elif sort_by == "Price (Low→High)":
    filtered.sort(key=lambda x: x["price_per_event"])
elif sort_by == "Price (High→Low)":
    filtered.sort(key=lambda x: x["price_per_event"], reverse=True)
elif sort_by == "Experience":
    filtered.sort(key=lambda x: x["experience_years"], reverse=True)

# ── Category Quick Filters ────────────────────────────────────────────────────
st.markdown('<div class="section-header">🎭 All Folk Artists</div>', unsafe_allow_html=True)

qf_cols = st.columns(len(CATEGORIES) + 1)
with qf_cols[0]:
    if st.button("All", use_container_width=True):
        st.rerun()
for i, cat in enumerate(CATEGORIES):
    with qf_cols[i + 1]:
        st.button(f"{cat['emoji']} {cat['name'][:6]}", key=f"qf_{cat['id']}", use_container_width=True)

st.markdown(f"""
<div style="color:#6B4C3B; font-size:0.85rem; margin-bottom:1rem;">
    Showing <b>{len(filtered)}</b> artist{'s' if len(filtered)!=1 else ''} matching your filters
</div>
""", unsafe_allow_html=True)

# ── Artist Grid ───────────────────────────────────────────────────────────────
if not filtered:
    st.warning("🎭 No artists found with current filters. Try adjusting the filters.")
else:
    rows = [filtered[i:i+2] for i in range(0, len(filtered), 2)]
    for row in rows:
        cols = st.columns(2)
        for j, artist in enumerate(row):
            with cols[j]:
                stars = "⭐" * int(artist["rating"]) + ("✨" if artist["rating"] % 1 >= 0.5 else "")
                st.markdown(f"""
                <div class="artist-card">
                    <div style="display:flex; gap:1rem; align-items:flex-start;">
                        <div style="font-size:3rem; min-width:60px; text-align:center;">🥁</div>
                        <div style="flex:1;">
                            <div class="artist-name">{artist['name']}</div>
                            <div class="artist-meta">
                                📍 {artist['location']} | 🎭 {artist['category_name']}
                            </div>
                            <div class="artist-meta">
                                👥 {artist['members']} members | 🏅 {artist['experience_years']} yrs exp
                            </div>
                            <div style="margin:0.4rem 0;">
                                {stars} <span style="font-size:0.8rem;color:#6B4C3B;">{artist['rating']} ({artist['reviews_count']} reviews)</span>
                            </div>
                            <div style="display:flex; gap:0.5rem; align-items:center; flex-wrap:wrap;">
                                <span class="price-tag">₹{artist['price_per_event']:,}/event</span>
                                <span style="font-size:0.75rem; color:#9B7B6B;">Half day: ₹{artist['price_half_day']:,}</span>
                            </div>
                        </div>
                    </div>
                    <div style="margin-top:0.5rem; font-size:0.82rem; color:#6B4C3B; border-top:1px dashed #F0E6D8; padding-top:0.5rem;">
                        {artist['description'][:120]}...
                    </div>
                </div>
                """, unsafe_allow_html=True)

                b1, b2 = st.columns(2)
                with b1:
                    if st.button(f"👁 View Details", key=f"view_{artist['id']}", use_container_width=True):
                        st.session_state.selected_artist_id = artist["id"]
                        st.switch_page("pages/2_Artist_Detail.py")
                with b2:
                    if st.button(f"🎯 Book Now", key=f"book_{artist['id']}", use_container_width=True):
                        st.session_state.booking_artist = artist
                        st.switch_page("pages/3_Booking.py")

render_footer()
