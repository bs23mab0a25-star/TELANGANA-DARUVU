# pages/5_Artist_Dashboard.py

import streamlit as st
import pandas as pd
from datetime import datetime, date
from utils import get_base_css, render_header, render_footer
from data import ARTISTS

st.set_page_config(
    page_title="Artist Dashboard | Telangana Daruvu",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(get_base_css(), unsafe_allow_html=True)

# ── Session State ─────────────────────────────────────────────────────────────
if "bookings" not in st.session_state:
    from data import SAMPLE_BOOKINGS
    st.session_state.bookings = SAMPLE_BOOKINGS.copy()
if "dashboard_artist_id" not in st.session_state:
    st.session_state.dashboard_artist_id = 1
if "request_statuses" not in st.session_state:
    st.session_state.request_statuses = {}

render_header("Artist Dashboard")

# ── Artist Selector ────────────────────────────────────────────────────────────
if st.button("🏠 Back to Home"):
    st.switch_page("Home.py")

artist_names = {a["id"]: a["name"] for a in ARTISTS}
selected_id = st.selectbox(
    "👤 Viewing dashboard for:",
    options=list(artist_names.keys()),
    format_func=lambda x: f"🥁 {artist_names[x]}",
    index=list(artist_names.keys()).index(st.session_state.dashboard_artist_id),
)
st.session_state.dashboard_artist_id = selected_id

artist = next((a for a in ARTISTS if a["id"] == selected_id), ARTISTS[0])
all_bookings = st.session_state.bookings
artist_bookings = [b for b in all_bookings if b.get("artist_id") == selected_id]

today_str = date.today().strftime("%Y-%m-%d")
upcoming_bks = [b for b in artist_bookings if b["date"] >= today_str and b["status"] != "cancelled"]
completed_bks = [b for b in artist_bookings if b["status"] == "completed" or (b["date"] < today_str and b["status"] == "confirmed")]
total_earnings = sum(b["amount"] for b in completed_bks)
pending_requests = [b for b in artist_bookings if b["status"] == "pending"]

# ── Header Card ────────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="background:linear-gradient(135deg,#8B4513,#DC143C);
            border-radius:16px; padding:1.5rem 2rem; margin-bottom:1.5rem;
            display:flex; align-items:center; gap:1.5rem;
            box-shadow:0 4px 20px rgba(139,69,19,0.3);">
    <div style="font-size:4rem;">🥁</div>
    <div>
        <div style="font-size:1.4rem; font-weight:700; color:#FFD700;">{artist['name']}</div>
        <div style="color:#FFE4B5; font-size:0.9rem;">
            🎭 {artist['category_name']} | 📍 {artist['location']} | 👥 {artist['members']} members
        </div>
        <div style="color:#FFE4B5; font-size:0.85rem; margin-top:0.25rem;">
            ⭐ {artist['rating']}/5.0 | 🏅 {artist['experience_years']}+ years experience
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Stats Row ─────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📊 Dashboard Overview</div>', unsafe_allow_html=True)

m1, m2, m3, m4, m5 = st.columns(5)
with m1: st.metric("💰 Total Earnings", f"₹{total_earnings:,}", f"+₹{min(total_earnings, 2000):,} this week")
with m2: st.metric("📋 Total Bookings", len(artist_bookings), f"+{len(upcoming_bks)} upcoming")
with m3: st.metric("⭐ Rating", f"{artist['rating']}/5.0", "+0.1 this month")
with m4: st.metric("⏳ Pending Requests", len(pending_requests), "Needs action")
with m5: st.metric("✅ Completed Events", len(completed_bks), "This year")

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Pending Booking Requests ───────────────────────────────────────────────────
st.markdown(f'<div class="section-header">⏳ Pending Booking Requests ({len(pending_requests)})</div>', unsafe_allow_html=True)

if not pending_requests:
    st.success("✅ No pending requests! You're all caught up.")
else:
    for bk in pending_requests:
        req_status = st.session_state.request_statuses.get(bk["id"], "pending")
        if req_status != "pending":
            continue

        st.markdown(f"""
        <div class="booking-card" style="border-left:4px solid #FFD700;">
            <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:0.5rem;">
                <div>
                    <div style="font-weight:700; color:#8B4513; font-size:1rem;">🎪 {bk['event_type']}</div>
                    <div style="font-size:0.82rem; color:#5C3D2E; margin-top:0.3rem;">
                        🆔 {bk['id']} | 📅 {bk['date']} at {bk.get('time','N/A')} | 📍 {bk['location']}
                    </div>
                    <div style="font-size:0.82rem; color:#5C3D2E;">
                        ⏱️ {bk.get('duration','Full Day')} | 💰 ₹{bk['amount']:,}
                    </div>
                </div>
                <div>
                    <span class="badge-pending">⏳ New Request</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        acc_col, rej_col, _ = st.columns([1, 1, 3])
        with acc_col:
            if st.button(f"✅ Accept", key=f"accept_{bk['id']}", use_container_width=True):
                for i, b in enumerate(st.session_state.bookings):
                    if b["id"] == bk["id"]:
                        st.session_state.bookings[i]["status"] = "confirmed"
                        break
                st.session_state.request_statuses[bk["id"]] = "accepted"
                st.toast(f"✅ Booking {bk['id']} accepted!", icon="✅")
                st.rerun()
        with rej_col:
            if st.button(f"❌ Reject", key=f"reject_{bk['id']}", use_container_width=True):
                for i, b in enumerate(st.session_state.bookings):
                    if b["id"] == bk["id"]:
                        st.session_state.bookings[i]["status"] = "cancelled"
                        break
                st.session_state.request_statuses[bk["id"]] = "rejected"
                st.toast(f"❌ Booking {bk['id']} rejected.", icon="❌")
                st.rerun()

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Confirmed Upcoming Events ────────────────────────────────────────────────
st.markdown(f'<div class="section-header">📅 Upcoming Events ({len(upcoming_bks)})</div>', unsafe_allow_html=True)

if not upcoming_bks:
    st.info("📅 No upcoming confirmed events. Accept pending requests to see them here.")
else:
    upcols = st.columns(min(len(upcoming_bks), 3))
    for i, bk in enumerate(sorted(upcoming_bks, key=lambda x: x["date"])[:3]):
        with upcols[i]:
            days_left = (datetime.strptime(bk["date"], "%Y-%m-%d").date() - date.today()).days
            st.markdown(f"""
            <div style="background:white; border-radius:12px; padding:1rem;
                        border:2px solid #FFD700; text-align:center;
                        box-shadow:0 2px 8px rgba(139,69,19,0.1);">
                <div style="font-size:2rem;">🎪</div>
                <div style="font-weight:700; color:#8B4513; font-size:0.95rem;">{bk['event_type']}</div>
                <div style="font-size:0.8rem; color:#6B4C3B; margin:0.3rem 0;">{bk['date']}</div>
                <div style="font-size:0.8rem; color:#6B4C3B;">📍 {bk['location']}</div>
                <div style="margin-top:0.5rem;">
                    <span style="background:#FFF3E0; color:#8B4513; border-radius:20px;
                                 padding:3px 10px; font-size:0.78rem; font-weight:600;">
                        {days_left} days away
                    </span>
                </div>
                <div style="font-weight:700; color:#DC143C; margin-top:0.4rem;">₹{bk['amount']:,}</div>
            </div>
            """, unsafe_allow_html=True)

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── All Bookings Table ─────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📊 All Bookings History</div>', unsafe_allow_html=True)

if artist_bookings:
    df_data = []
    for b in sorted(artist_bookings, key=lambda x: x["date"], reverse=True):
        df_data.append({
            "Booking ID": b["id"],
            "Event Type": b["event_type"],
            "Date": b["date"],
            "Location": b["location"],
            "Amount (₹)": b["amount"],
            "Status": b["status"].title(),
        })
    df = pd.DataFrame(df_data)
    st.dataframe(df, use_container_width=True, hide_index=True)
else:
    st.info("No bookings recorded for this artist yet.")

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Earnings Chart ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">💰 Earnings Overview</div>', unsafe_allow_html=True)

if completed_bks:
    earnings_data = {}
    for b in completed_bks:
        month = b["date"][:7]
        earnings_data[month] = earnings_data.get(month, 0) + b["amount"]

    if earnings_data:
        import pandas as pd
        earn_df = pd.DataFrame(list(earnings_data.items()), columns=["Month", "Earnings (₹)"])
        earn_df = earn_df.sort_values("Month")
        st.bar_chart(earn_df.set_index("Month"))
else:
    st.info("💰 Complete events to see earnings chart.")

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Profile Actions ────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">⚙️ Profile Settings</div>', unsafe_allow_html=True)
pa1, pa2, pa3 = st.columns(3)
with pa1:
    if st.button("✏️ Edit Profile", use_container_width=True):
        st.toast("✏️ Profile editor coming soon!", icon="✏️")
with pa2:
    if st.button("📸 Upload Photos", use_container_width=True):
        st.toast("📸 Photo upload coming soon!", icon="📸")
with pa3:
    if st.button("💰 Withdraw Earnings", use_container_width=True):
        st.toast("💰 Withdrawal feature coming soon!", icon="💰")

st.markdown(f"""
<div style="background:#FFF3E0; border-radius:12px; padding:1rem; margin-top:1rem;
            border:1px solid #F0E6D8;">
    <div style="font-size:0.9rem; font-weight:600; color:#8B4513; margin-bottom:0.5rem;">
        🌟 Profile Completion
    </div>
    <div style="background:#F0E6D8; border-radius:4px; height:8px;">
        <div style="background:linear-gradient(90deg,#8B4513,#FFD700);
                    height:8px; border-radius:4px; width:75%;"></div>
    </div>
    <div style="font-size:0.8rem; color:#6B4C3B; margin-top:0.4rem;">
        75% complete — Add performance videos to reach 100% and get more bookings!
    </div>
</div>
""", unsafe_allow_html=True)

render_footer()
