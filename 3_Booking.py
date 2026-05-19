# pages/3_Booking.py

import streamlit as st
from datetime import date, datetime
import uuid
from data import EVENT_TYPES, TIME_SLOTS, DURATION_OPTIONS, ARTISTS
from utils import get_base_css, render_header, render_footer

st.set_page_config(
    page_title="Book Artist | Telangana Daruvu",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(get_base_css(), unsafe_allow_html=True)

# ── Session State ─────────────────────────────────────────────────────────────
if "bookings" not in st.session_state:
    from data import SAMPLE_BOOKINGS
    st.session_state.bookings = SAMPLE_BOOKINGS.copy()
if "booking_step" not in st.session_state:
    st.session_state.booking_step = 1
if "booking_data" not in st.session_state:
    st.session_state.booking_data = {}
if "booking_complete" not in st.session_state:
    st.session_state.booking_complete = False

render_header("Book Artist")

# ── Resolve Artist ────────────────────────────────────────────────────────────
artist = st.session_state.get("booking_artist")

if not artist:
    st.warning("⚠️ No artist selected. Please go back and select an artist to book.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🏠 Go Home"):
            st.switch_page("Home.py")
    with c2:
        if st.button("🎭 Browse Artists"):
            st.switch_page("pages/1_Artists.py")
    st.stop()

# ── Back ──────────────────────────────────────────────────────────────────────
if st.button("← Back"):
    st.session_state.booking_step = 1
    st.session_state.booking_data = {}
    st.session_state.booking_complete = False
    st.switch_page("pages/2_Artist_Detail.py")

# ── Booking Complete State ─────────────────────────────────────────────────────
if st.session_state.booking_complete:
    bk = st.session_state.booking_data
    st.markdown("""
    <div style="background:linear-gradient(135deg,#2E7D32,#43A047);
                border-radius:20px; padding:2.5rem; text-align:center;
                box-shadow:0 4px 20px rgba(46,125,50,0.3); margin-bottom:1.5rem;">
        <div style="font-size:4rem;">🎊</div>
        <div style="color:#FFD700; font-size:1.6rem; font-weight:700; margin:0.5rem 0;">
            Booking Confirmed!
        </div>
        <div style="color:#E8F5E9; font-size:1rem;">
            Your folk artist has been successfully booked. Get ready to celebrate!
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1: st.metric("🎫 Booking ID", bk.get("id", "N/A"))
    with c2: st.metric("📅 Event Date", bk.get("date", "N/A"))
    with c3: st.metric("💰 Total Amount", f"₹{bk.get('amount', 0):,}")

    st.markdown(f"""
    <div class="booking-card">
        <div style="font-size:1.1rem; font-weight:700; color:#8B4513; margin-bottom:0.75rem;">
            📋 Booking Summary
        </div>
        <table style="width:100%; font-size:0.9rem;">
            <tr><td style="color:#6B4C3B; padding:4px 0;">🎭 Artist</td><td style="font-weight:600; color:#2C1810;">{artist['name']}</td></tr>
            <tr><td style="color:#6B4C3B; padding:4px 0;">🎪 Event Type</td><td style="color:#2C1810;">{bk.get('event_type','')}</td></tr>
            <tr><td style="color:#6B4C3B; padding:4px 0;">📅 Date & Time</td><td style="color:#2C1810;">{bk.get('date','')} at {bk.get('time','')}</td></tr>
            <tr><td style="color:#6B4C3B; padding:4px 0;">📍 Venue</td><td style="color:#2C1810;">{bk.get('address','')[:60]}</td></tr>
            <tr><td style="color:#6B4C3B; padding:4px 0;">⏱️ Duration</td><td style="color:#2C1810;">{bk.get('duration','')}</td></tr>
        </table>
    </div>
    """, unsafe_allow_html=True)

    st.info("📱 A confirmation SMS has been sent to your registered mobile number. The artist will contact you within 2 hours.")

    bc1, bc2 = st.columns(2)
    with bc1:
        if st.button("📋 View My Bookings", use_container_width=True):
            st.session_state.booking_complete = False
            st.session_state.booking_step = 1
            st.switch_page("pages/4_My_Bookings.py")
    with bc2:
        if st.button("🏠 Back to Home", use_container_width=True):
            st.session_state.booking_complete = False
            st.session_state.booking_step = 1
            st.switch_page("Home.py")
    render_footer()
    st.stop()

# ── Step Progress Bar ─────────────────────────────────────────────────────────
step = st.session_state.booking_step
steps_labels = ["1️⃣ Date & Time", "2️⃣ Event Details", "3️⃣ Confirm & Pay"]
progress_pct = (step - 1) / 2

st.markdown(f"""
<div style="background:white; border-radius:12px; padding:1rem 1.25rem;
            border:1px solid #F0E6D8; margin-bottom:1.25rem;">
    <div style="display:flex; justify-content:space-between; margin-bottom:0.5rem;">
        {"".join(
            f'<span style="font-size:0.82rem; font-weight:{700 if i+1==step else 400}; color:{"#8B4513" if i+1<=step else "#9B7B6B"};">{lbl}</span>'
            for i, lbl in enumerate(steps_labels)
        )}
    </div>
    <div style="height:6px; background:#F0E6D8; border-radius:3px;">
        <div style="height:6px; background:linear-gradient(90deg,#8B4513,#DC143C);
                    border-radius:3px; width:{int(progress_pct*100)}%;
                    transition:width 0.3s;"></div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Artist Mini Card ──────────────────────────────────────────────────────────
st.markdown(f"""
<div style="background:white; border-radius:12px; padding:0.75rem 1rem;
            border:1px solid #F0E6D8; margin-bottom:1.25rem; display:flex;
            align-items:center; gap:1rem;">
    <div style="font-size:2.5rem;">🥁</div>
    <div>
        <div style="font-weight:700; color:#8B4513;">{artist['name']}</div>
        <div style="font-size:0.82rem; color:#6B4C3B;">
            🎭 {artist['category_name']} | 📍 {artist['location']} | 👥 {artist['members']} members
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# STEP 1: Date & Time
# ══════════════════════════════════════════════════════════════════════════════
if step == 1:
    st.markdown('<div class="section-header">📅 Step 1: Select Date & Time</div>', unsafe_allow_html=True)

    with st.form("step1_form"):
        col_date, col_time = st.columns(2)
        with col_date:
            preset_date = st.session_state.get("booking_date")
            default_date = datetime.strptime(preset_date, "%Y-%m-%d").date() if preset_date else date.today()
            event_date = st.date_input("📅 Event Date", value=default_date, min_value=date.today())

        with col_time:
            event_time = st.selectbox("🕐 Start Time", TIME_SLOTS, index=4)

        duration = st.radio(
            "⏱️ Duration",
            list(DURATION_OPTIONS.keys()),
            horizontal=True,
        )

        booked_dates = artist.get("booked_dates", [])
        date_str = event_date.strftime("%Y-%m-%d") if event_date else ""
        if date_str in booked_dates:
            st.error(f"❌ {artist['name']} is not available on {event_date.strftime('%d %B %Y')}.")

        submitted1 = st.form_submit_button("Next → Event Details", use_container_width=True)
        if submitted1:
            if date_str in booked_dates:
                st.error("Please select a different date.")
            else:
                st.session_state.booking_data.update({
                    "date": date_str,
                    "time": event_time,
                    "duration": duration,
                    "duration_key": DURATION_OPTIONS[duration],
                })
                st.session_state.booking_step = 2
                st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# STEP 2: Event Details
# ══════════════════════════════════════════════════════════════════════════════
elif step == 2:
    st.markdown('<div class="section-header">🎪 Step 2: Event Details</div>', unsafe_allow_html=True)

    with st.form("step2_form"):
        event_type = st.selectbox("🎪 Event Type", EVENT_TYPES)
        event_name = st.text_input("🎉 Event Name (optional)", placeholder="e.g. Ravi & Priya Wedding")

        col_city, col_pin = st.columns([3, 1])
        with col_city:
            city = st.text_input("🏙️ City", placeholder="e.g. Warangal")
        with col_pin:
            pincode = st.text_input("📮 Pincode", placeholder="506001")

        address = st.text_area(
            "📍 Full Venue Address",
            placeholder="Enter complete venue address including landmark...",
            height=100,
        )

        special_req = st.text_area(
            "📝 Special Requirements (optional)",
            placeholder="e.g. Need 2 extra members, specific songs, stage setup requirements...",
            height=80,
        )

        col_back, col_next = st.columns([1, 3])
        with col_back:
            back2 = st.form_submit_button("← Back")
        with col_next:
            submitted2 = st.form_submit_button("Next → Review & Confirm", use_container_width=True)

        if back2:
            st.session_state.booking_step = 1
            st.rerun()
        if submitted2:
            if not city or not address:
                st.error("Please enter city and venue address.")
            else:
                st.session_state.booking_data.update({
                    "event_type": event_type,
                    "event_name": event_name,
                    "city": city,
                    "pincode": pincode,
                    "address": f"{address}, {city} - {pincode}",
                    "special_req": special_req,
                    "location": city,
                })
                st.session_state.booking_step = 3
                st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# STEP 3: Review & Confirm
# ══════════════════════════════════════════════════════════════════════════════
elif step == 3:
    bk = st.session_state.booking_data
    dur_key = bk.get("duration_key", "per_event")
    price_map = {
        "per_event": artist["price_per_event"],
        "half_day": artist["price_half_day"],
        "full_day": artist["price_full_day"],
    }
    base_price = price_map.get(dur_key, artist["price_per_event"])
    gst = int(base_price * 0.18)
    platform_fee = 99
    total = base_price + gst + platform_fee

    st.markdown('<div class="section-header">✅ Step 3: Review & Confirm</div>', unsafe_allow_html=True)

    # Summary
    st.markdown(f"""
    <div class="booking-card">
        <div style="font-size:1rem; font-weight:700; color:#8B4513; margin-bottom:0.75rem;">📋 Booking Summary</div>
        <table style="width:100%; font-size:0.88rem; border-collapse:collapse;">
            <tr style="border-bottom:1px dashed #F0E6D8;">
                <td style="color:#6B4C3B; padding:6px 0;">🎭 Artist</td>
                <td style="font-weight:600; color:#2C1810; text-align:right;">{artist['name']}</td>
            </tr>
            <tr style="border-bottom:1px dashed #F0E6D8;">
                <td style="color:#6B4C3B; padding:6px 0;">📅 Date</td>
                <td style="color:#2C1810; text-align:right;">{bk.get('date','')} at {bk.get('time','')}</td>
            </tr>
            <tr style="border-bottom:1px dashed #F0E6D8;">
                <td style="color:#6B4C3B; padding:6px 0;">⏱️ Duration</td>
                <td style="color:#2C1810; text-align:right;">{bk.get('duration','')}</td>
            </tr>
            <tr style="border-bottom:1px dashed #F0E6D8;">
                <td style="color:#6B4C3B; padding:6px 0;">🎪 Event</td>
                <td style="color:#2C1810; text-align:right;">{bk.get('event_type','')} {('— ' + bk.get('event_name','')) if bk.get('event_name') else ''}</td>
            </tr>
            <tr>
                <td style="color:#6B4C3B; padding:6px 0;">📍 Venue</td>
                <td style="color:#2C1810; text-align:right; font-size:0.82rem;">{bk.get('address','')[:60]}...</td>
            </tr>
        </table>
    </div>
    """, unsafe_allow_html=True)

    # Price breakup
    st.markdown('<div class="section-header">💰 Price Breakup</div>', unsafe_allow_html=True)
    pm1, pm2, pm3 = st.columns(3)
    with pm1: st.metric("Base Price", f"₹{base_price:,}", f"{bk.get('duration','')}")
    with pm2: st.metric("GST (18%)", f"₹{gst:,}", "Government tax")
    with pm3: st.metric("Platform Fee", f"₹{platform_fee:,}", "One-time fee")

    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#8B4513,#A0522D); color:white;
                border-radius:12px; padding:1rem 1.5rem; text-align:center; margin:1rem 0;
                box-shadow:0 4px 12px rgba(139,69,19,0.3);">
        <div style="font-size:0.9rem; color:#FFE4B5;">Total Amount Payable</div>
        <div style="font-size:2rem; font-weight:700; color:#FFD700;">₹{total:,}</div>
        <div style="font-size:0.78rem; color:#FFE4B5; margin-top:0.25rem;">
            Includes GST + Platform fee | Secure Payment
        </div>
    </div>
    """, unsafe_allow_html=True)

    # T&C
    tc = st.checkbox("✅ I agree to the Terms & Conditions and Cancellation Policy")
    st.markdown("""
    <div style="background:#FFF8F0; border-radius:8px; padding:0.75rem; font-size:0.78rem; color:#8B4513; margin-bottom:1rem;">
        📌 <b>Cancellation Policy:</b> Free cancellation up to 48 hours before the event.
        50% refund for cancellation 24-48 hrs before. No refund within 24 hours.
    </div>
    """, unsafe_allow_html=True)

    col_b, col_p = st.columns([1, 3])
    with col_b:
        if st.button("← Back"):
            st.session_state.booking_step = 2
            st.rerun()
    with col_p:
        if st.button("💳 Confirm & Pay ₹{:,}".format(total), use_container_width=True, disabled=not tc):
            if tc:
                booking_id = "BK" + str(uuid.uuid4())[:6].upper()
                final_booking = {
                    "id": booking_id,
                    "artist_id": artist["id"],
                    "artist_name": artist["name"],
                    "category": artist["category_name"],
                    "event_type": bk.get("event_type", ""),
                    "date": bk.get("date", ""),
                    "time": bk.get("time", ""),
                    "location": bk.get("city", ""),
                    "address": bk.get("address", ""),
                    "duration": bk.get("duration", ""),
                    "amount": total,
                    "status": "confirmed",
                    "members": artist["members"],
                }
                st.session_state.bookings.append(final_booking)
                st.session_state.booking_data.update(final_booking)
                st.session_state.booking_complete = True
                st.toast("🎊 Booking Confirmed!", icon="🎊")
                st.rerun()

render_footer()
