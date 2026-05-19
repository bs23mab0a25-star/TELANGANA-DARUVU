# pages/4_My_Bookings.py

import streamlit as st
from datetime import datetime, date
from utils import get_base_css, render_header, render_footer

st.set_page_config(
    page_title="My Bookings | Telangana Daruvu",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(get_base_css(), unsafe_allow_html=True)

# ── Session State ─────────────────────────────────────────────────────────────
if "bookings" not in st.session_state:
    from data import SAMPLE_BOOKINGS
    st.session_state.bookings = SAMPLE_BOOKINGS.copy()

render_header("My Bookings")

# ── Back ──────────────────────────────────────────────────────────────────────
if st.button("🏠 Back to Home"):
    st.switch_page("Home.py")

st.markdown('<div class="section-header">📋 My Bookings</div>', unsafe_allow_html=True)

bookings = st.session_state.bookings

STATUS_BADGE = {
    "confirmed": '<span class="badge-confirmed">✅ Confirmed</span>',
    "pending":   '<span class="badge-pending">⏳ Pending</span>',
    "completed": '<span class="badge-completed">✔️ Completed</span>',
    "cancelled": '<span class="badge-cancelled">❌ Cancelled</span>',
}

STATUS_EMOJI = {
    "confirmed": "✅",
    "pending":   "⏳",
    "completed": "✔️",
    "cancelled": "❌",
}

today_str = date.today().strftime("%Y-%m-%d")

def classify(bk):
    if bk["status"] == "cancelled":
        return "cancelled"
    if bk["status"] == "completed":
        return "completed"
    if bk["date"] < today_str and bk["status"] != "confirmed":
        return "completed"
    return "upcoming"

upcoming   = [b for b in bookings if classify(b) == "upcoming"]
completed  = [b for b in bookings if classify(b) == "completed"]
cancelled  = [b for b in bookings if classify(b) == "cancelled"]

# ── Summary Metrics ────────────────────────────────────────────────────────────
m1, m2, m3, m4 = st.columns(4)
with m1: st.metric("📋 Total Bookings", len(bookings))
with m2: st.metric("✅ Upcoming", len(upcoming))
with m3: st.metric("✔️ Completed", len(completed))
with m4: st.metric("❌ Cancelled", len(cancelled))

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Tabs ───────────────────────────────────────────────────────────────────────
tab_up, tab_comp, tab_canc = st.tabs([
    f"✅ Upcoming ({len(upcoming)})",
    f"✔️ Completed ({len(completed)})",
    f"❌ Cancelled ({len(cancelled)})",
])

def render_booking_card(bk, tab_type):
    badge = STATUS_BADGE.get(bk["status"], "")
    emoji = STATUS_EMOJI.get(bk["status"], "📋")

    st.markdown(f"""
    <div class="booking-card">
        <div style="display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap; gap:0.5rem;">
            <div style="flex:1;">
                <div style="display:flex; align-items:center; gap:0.75rem; margin-bottom:0.5rem;">
                    <span style="font-size:1.8rem;">{emoji}</span>
                    <div>
                        <div style="font-weight:700; color:#8B4513; font-size:1rem;">{bk['artist_name']}</div>
                        <div style="font-size:0.8rem; color:#6B4C3B;">🎭 {bk['category']}</div>
                    </div>
                </div>
                <div style="display:flex; flex-wrap:wrap; gap:1rem; font-size:0.82rem; color:#5C3D2E;">
                    <span>🆔 {bk['id']}</span>
                    <span>📅 {bk['date']} at {bk.get('time','N/A')}</span>
                    <span>🎪 {bk['event_type']}</span>
                    <span>📍 {bk['location']}</span>
                    <span>👥 {bk.get('members','N/A')} members</span>
                </div>
            </div>
            <div style="text-align:right;">
                <div style="font-size:1.2rem; font-weight:700; color:#8B4513; margin-bottom:0.25rem;">
                    ₹{bk['amount']:,}
                </div>
                {badge}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    act1, act2, act3 = st.columns([1, 1, 2])
    if tab_type == "upcoming":
        with act1:
            if st.button(f"📞 Contact", key=f"contact_{bk['id']}", use_container_width=True):
                st.toast("📞 Connecting you to the artist...", icon="📞")
        with act2:
            if st.button(f"❌ Cancel", key=f"cancel_{bk['id']}", use_container_width=True):
                for i, b in enumerate(st.session_state.bookings):
                    if b["id"] == bk["id"]:
                        st.session_state.bookings[i]["status"] = "cancelled"
                        break
                st.toast(f"Booking {bk['id']} cancelled.", icon="❌")
                st.rerun()
    elif tab_type == "completed":
        with act1:
            if st.button(f"⭐ Review", key=f"review_{bk['id']}", use_container_width=True):
                st.toast("⭐ Review feature coming soon!", icon="⭐")
        with act2:
            if st.button(f"🔄 Rebook", key=f"rebook_{bk['id']}", use_container_width=True):
                from data import get_artist_by_id
                artist = get_artist_by_id(bk["artist_id"])
                if artist:
                    st.session_state.booking_artist = artist
                    st.switch_page("pages/3_Booking.py")
    st.markdown("<div style='margin-bottom:0.25rem;'></div>", unsafe_allow_html=True)

# Upcoming tab
with tab_up:
    if not upcoming:
        st.markdown("""
        <div style="text-align:center; padding:3rem; color:#9B7B6B;">
            <div style="font-size:3rem; margin-bottom:1rem;">📅</div>
            <div style="font-size:1.1rem; font-weight:600; color:#8B4513;">No upcoming bookings</div>
            <div style="font-size:0.9rem; margin-top:0.5rem;">Book an artist to celebrate your next event!</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🎭 Browse Artists", use_container_width=True, key="browse_up"):
            st.switch_page("pages/1_Artists.py")
    else:
        for bk in sorted(upcoming, key=lambda x: x["date"]):
            render_booking_card(bk, "upcoming")

# Completed tab
with tab_comp:
    if not completed:
        st.markdown("""
        <div style="text-align:center; padding:3rem; color:#9B7B6B;">
            <div style="font-size:3rem; margin-bottom:1rem;">✔️</div>
            <div style="font-size:1.1rem; font-weight:600; color:#8B4513;">No completed bookings yet</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        for bk in sorted(completed, key=lambda x: x["date"], reverse=True):
            render_booking_card(bk, "completed")

# Cancelled tab
with tab_canc:
    if not cancelled:
        st.markdown("""
        <div style="text-align:center; padding:3rem; color:#9B7B6B;">
            <div style="font-size:3rem; margin-bottom:1rem;">🎊</div>
            <div style="font-size:1.1rem; font-weight:600; color:#8B4513;">No cancelled bookings!</div>
            <div style="font-size:0.9rem; margin-top:0.5rem;">Great! All your plans are on track.</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        for bk in sorted(cancelled, key=lambda x: x["date"], reverse=True):
            render_booking_card(bk, "cancelled")

st.markdown("<hr class='divider'>", unsafe_allow_html=True)
if st.button("🎭 Book Another Artist", use_container_width=True):
    st.switch_page("pages/1_Artists.py")

render_footer()
