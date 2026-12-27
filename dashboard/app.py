import streamlit as st
import cv2
import requests
import numpy as np
import tempfile
import time
import queue
import html
import threading
import os
import subprocess
import sys
from datetime import datetime

st.set_page_config(
    page_title="SmartBuildAI — Intelligent Safety & Evacuation Command Center",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------------------------------------------------------------------
# High-Tech SOC Command Center Aesthetics
# ---------------------------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

    /* Global Body & Canvas Theme */
    html, body, [class*="css"], .stApp {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
        background-color: #06090F !important;
        color: #F1F5F9 !important;
    }

    /* Hide the default white Streamlit header bar completely */
    header[data-testid="stHeader"],
    header.stAppHeader,
    .stAppHeader,
    [data-testid="stHeader"],
    [data-testid="stStatusWidget"] {
        display: none !important;
        height: 0px !important;
        margin: 0px !important;
        padding: 0px !important;
    }

    /* App Container Padding */
    .block-container {
        padding-top: 1.2rem !important;
        padding-bottom: 2.5rem !important;
        max-width: 96% !important;
    }

    /* Ambient Subtle Glow Mesh */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0; left: 0; right: 0; height: 350px;
        background: radial-gradient(circle at 50% -30%, rgba(14, 165, 233, 0.12), rgba(99, 102, 241, 0.04) 50%, transparent 80%);
        pointer-events: none;
        z-index: 0;
    }

    /* Main Command Header */
    .smartbuild-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 16px 24px;
        background: rgba(13, 19, 33, 0.85);
        backdrop-filter: blur(24px);
        -webkit-backdrop-filter: blur(24px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        margin-bottom: 20px;
        box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.7);
    }
    .brand-group {
        display: flex;
        align-items: center;
        gap: 16px;
    }
    .brand-logo {
        width: 44px;
        height: 44px;
        border-radius: 12px;
        background: linear-gradient(135deg, #0284C7 0%, #06B6D4 50%, #3B82F6 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 22px;
        box-shadow: 0 0 25px rgba(6, 182, 212, 0.45);
    }
    .brand-text h1 {
        font-size: 1.45rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.025em;
        margin: 0 !important;
        background: linear-gradient(135deg, #FFFFFF 30%, #94A3B8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .brand-subtitle {
        font-size: 0.8rem;
        color: #64748B;
        font-weight: 500;
        margin-top: 2px;
    }
    .header-telemetry {
        display: flex;
        flex-direction: column;
        align-items: flex-end;
        gap: 4px;
    }
    .system-active-pill {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 5px 14px;
        background: rgba(16, 185, 129, 0.12);
        border: 1px solid rgba(16, 185, 129, 0.35);
        border-radius: 30px;
        color: #34D399;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.05em;
        font-family: 'JetBrains Mono', monospace;
    }
    .system-clock {
        font-size: 0.8rem;
        color: #94A3B8;
        font-family: 'JetBrains Mono', monospace;
    }
    .pulse-dot-green {
        width: 8px;
        height: 8px;
        background-color: #10B981;
        border-radius: 50%;
        box-shadow: 0 0 10px #10B981;
        animation: pulse-green 2s infinite ease-in-out;
    }
    @keyframes pulse-green {
        0%, 100% { opacity: 1; transform: scale(1); box-shadow: 0 0 10px #10B981; }
        50% { opacity: 0.3; transform: scale(0.85); box-shadow: 0 0 2px #10B981; }
    }

    /* Section Headers */
    .section-title {
        font-size: 0.82rem;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        color: #94A3B8;
        font-weight: 800;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .section-sub {
        font-size: 1.05rem;
        font-weight: 700;
        color: #F8FAFC;
        margin-bottom: 12px;
    }

    /* Native Streamlit File Uploader Dark Glass Styling */
    [data-testid="stFileUploader"],
    [data-testid="stFileUploader"] > div {
        background: transparent !important;
        background-color: transparent !important;
    }
    [data-testid="stFileUploaderDropzone"],
    section[data-testid="stFileUploaderDropzone"],
    div[data-testid="stFileUploader"] section[role="presentation"],
    section.e3v525e0 {
        background: rgba(13, 19, 33, 0.9) !important;
        background-color: rgba(13, 19, 33, 0.9) !important;
        border: 1px dashed rgba(14, 165, 233, 0.4) !important;
        border-radius: 12px !important;
        padding: 10px 18px !important;
        min-height: 48px !important;
        transition: all 0.2s ease !important;
    }
    [data-testid="stFileUploaderDropzone"]:hover,
    section[data-testid="stFileUploaderDropzone"]:hover,
    div[data-testid="stFileUploader"] section:hover {
        border-color: #38BDF8 !important;
        background: rgba(14, 165, 233, 0.12) !important;
        background-color: rgba(14, 165, 233, 0.12) !important;
    }
    [data-testid="stFileUploaderDropzone"] button,
    [data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"] {
        background: linear-gradient(135deg, rgba(14, 165, 233, 0.25), rgba(2, 132, 199, 0.35)) !important;
        background-color: rgba(14, 165, 233, 0.25) !important;
        border: 1px solid rgba(56, 189, 248, 0.5) !important;
        color: #38BDF8 !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        font-size: 0.82rem !important;
        padding: 6px 16px !important;
        box-shadow: none !important;
    }
    [data-testid="stFileUploaderDropzone"] button:hover {
        background: rgba(14, 165, 233, 0.45) !important;
        background-color: rgba(14, 165, 233, 0.45) !important;
        border-color: #38BDF8 !important;
        color: #FFFFFF !important;
        box-shadow: 0 0 15px rgba(14, 165, 233, 0.4) !important;
    }
    [data-testid="stFileUploaderDropzoneInstructions"] span,
    [data-testid="stFileUploaderDropzoneInstructions"] div,
    [data-testid="stFileUploaderDropzoneInstructions"] p,
    [data-testid="stFileUploader"] span,
    [data-testid="stFileUploader"] p,
    [data-testid="stFileUploader"] small {
        color: #94A3B8 !important;
    }

    /* Native Selectbox Dark Styling */
    [data-testid="stSelectbox"],
    [data-testid="stSelectbox"] > div,
    [data-testid="stSelectbox"] div[data-baseweb="select"],
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div,
    div[data-baseweb="select"] > div {
        background: rgba(13, 19, 33, 0.9) !important;
        background-color: rgba(13, 19, 33, 0.9) !important;
        border: 1px solid rgba(255, 255, 255, 0.12) !important;
        border-radius: 10px !important;
        color: #F1F5F9 !important;
        min-height: 48px !important;
    }
    div[data-baseweb="select"] > div:hover {
        border-color: rgba(14, 165, 233, 0.5) !important;
    }
    [data-testid="stSelectbox"] input,
    input[data-testid="stSelectboxInput"],
    div[data-baseweb="select"] input {
        color: #F1F5F9 !important;
        background: transparent !important;
        background-color: transparent !important;
        -webkit-text-fill-color: #F1F5F9 !important;
    }
    [data-testid="stSelectbox"] svg,
    div[data-baseweb="select"] svg {
        fill: #94A3B8 !important;
        color: #94A3B8 !important;
    }
    div[data-baseweb="popover"],
    div[data-baseweb="menu"],
    ul[role="listbox"],
    div[data-testid="stSelectboxVirtualDropdown"] {
        background-color: #0D1321 !important;
        border: 1px solid rgba(255, 255, 255, 0.12) !important;
        border-radius: 10px !important;
        box-shadow: 0 12px 35px rgba(0, 0, 0, 0.85) !important;
    }
    li[role="option"],
    div[role="option"] {
        background-color: #0D1321 !important;
        color: #CBD5E1 !important;
    }
    li[role="option"]:hover,
    div[role="option"]:hover,
    li[aria-selected="true"],
    div[aria-selected="true"] {
        background-color: rgba(14, 165, 233, 0.2) !important;
        color: #38BDF8 !important;
    }

    /* Native Radio Group Dark Styling */
    div[data-testid="stRadio"] {
        background: rgba(13, 19, 33, 0.9) !important;
        background-color: rgba(13, 19, 33, 0.9) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
        padding: 6px 14px !important;
        min-height: 48px !important;
        display: flex !important;
        align-items: center !important;
    }
    div[data-testid="stRadio"] > div {
        gap: 16px !important;
    }
    div[data-testid="stRadio"] label,
    div[data-testid="stRadio"] span,
    div[data-testid="stRadio"] p {
        color: #E2E8F0 !important;
        font-size: 0.88rem !important;
        font-weight: 600 !important;
        cursor: pointer !important;
    }
    div[data-testid="stRadio"] label:hover {
        color: #38BDF8 !important;
    }
    div[data-testid="stRadio"] > div {
        gap: 16px !important;
    }
    div[data-testid="stRadio"] label {
        color: #CBD5E1 !important;
        font-size: 0.88rem !important;
        font-weight: 600 !important;
        cursor: pointer !important;
    }
    div[data-testid="stRadio"] label:hover {
        color: #38BDF8 !important;
    }

    /* Glass Panels */
    .glass-panel {
        background: rgba(13, 19, 33, 0.75);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 18px;
        margin-bottom: 18px;
        box-shadow: 0 12px 35px -10px rgba(0, 0, 0, 0.6);
    }

    /* Standby Evacuation Card */
    .route-standby-card {
        padding: 45px 20px;
        text-align: center;
        background: rgba(15, 23, 42, 0.45);
        border: 1px dashed rgba(255, 255, 255, 0.1);
        border-radius: 14px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }

    /* Video Overlay Status */
    .feed-container {
        position: relative;
        border-radius: 12px;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, 0.1);
        background: #000;
    }
    .feed-status-bar {
        padding: 10px 16px;
        background: rgba(15, 23, 42, 0.85);
        backdrop-filter: blur(12px);
        border-top: 1px solid rgba(255, 255, 255, 0.08);
        display: flex;
        align-items: center;
        justify-content: space-between;
        font-size: 0.85rem;
        font-weight: 700;
    }
    .feed-status-normal { color: #34D399; }
    .feed-status-hazard { color: #F87171; animation: pulse-crit 1.5s infinite; }
    @keyframes pulse-crit {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.6; }
    }

    /* Alert Cards */
    .alert-box-fire {
        background: linear-gradient(135deg, rgba(127, 29, 29, 0.45) 0%, rgba(69, 10, 10, 0.75) 100%);
        border: 1px solid #EF4444;
        border-radius: 12px;
        padding: 16px 20px;
        margin-bottom: 12px;
        box-shadow: 0 0 25px rgba(239, 68, 68, 0.3);
        animation: fire-pulse 2s infinite ease-in-out;
    }
    @keyframes fire-pulse {
        0%, 100% { border-color: rgba(239, 68, 68, 0.9); }
        50% { border-color: rgba(239, 68, 68, 0.35); }
    }
    .alert-box-weapon {
        background: linear-gradient(135deg, rgba(120, 53, 15, 0.45) 0%, rgba(67, 20, 7, 0.7) 100%);
        border: 1px solid #F59E0B;
        border-radius: 12px;
        padding: 16px 20px;
        margin-bottom: 12px;
        box-shadow: 0 0 20px rgba(245, 158, 11, 0.25);
    }
    .alert-box-suspicious {
        background: linear-gradient(135deg, rgba(78, 56, 12, 0.4) 0%, rgba(35, 25, 5, 0.6) 100%);
        border: 1px solid #D97706;
        border-radius: 12px;
        padding: 16px 20px;
        margin-bottom: 12px;
    }
    .alert-box-minor {
        display: none !important;
    }
    div[data-testid="stMarkdownContainer"] pre {
        display: none !important;
    }
    .alert-head-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 8px;
    }
    .alert-title-text {
        font-size: 0.95rem;
        font-weight: 700;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .ack-badge {
        font-size: 0.72rem;
        font-weight: 700;
        padding: 4px 12px;
        border-radius: 6px;
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.15);
        color: #F8FAFC;
    }

    /* Buttons Styling */
    .stButton > button {
        border-radius: 10px !important;
        font-weight: 700 !important;
        font-size: 0.88rem !important;
        letter-spacing: 0.02em !important;
        transition: all 0.25s ease !important;
        background: linear-gradient(135deg, #0284C7 0%, #0369A1 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(56, 189, 248, 0.4) !important;
        box-shadow: 0 4px 15px rgba(2, 132, 199, 0.3) !important;
    }
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(2, 132, 199, 0.5) !important;
    }

    /* Reset Button Container */
    .reset-btn-container .stButton > button {
        background: rgba(30, 41, 59, 0.7) !important;
        border: 1px solid rgba(14, 165, 233, 0.35) !important;
        color: #38BDF8 !important;
        box-shadow: none !important;
        padding: 6px 14px !important;
        font-size: 0.82rem !important;
        border-radius: 8px !important;
    }
    .reset-btn-container .stButton > button:hover {
        background: rgba(14, 165, 233, 0.22) !important;
        border-color: #38BDF8 !important;
        color: #FFFFFF !important;
        box-shadow: 0 0 12px rgba(14, 165, 233, 0.35) !important;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# TOP HEADER: SmartBuildAI Command Center
# ---------------------------------------------------------------------------
now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

st.markdown(f"""
<div class="smartbuild-header">
    <div class="brand-group">
        <div class="brand-logo">⚡</div>
        <div class="brand-text">
            <h1>SmartBuildAI Command Center</h1>
            <div class="brand-subtitle">AI-Powered Multi-Hazard Surveillance & Dynamic Evacuation Management</div>
        </div>
    </div>
    <div class="header-telemetry">
        <div class="system-active-pill">
            <span class="pulse-dot-green"></span>
            <span>SYSTEM ACTIVE • ALL ZONES</span>
        </div>
        <div class="system-clock">{now_str}</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# INGESTION CONTROLS BAR
# ---------------------------------------------------------------------------
col_ctrl1, col_ctrl2, col_ctrl3 = st.columns([1.2, 1.6, 1])

with col_ctrl1:
    st.markdown('<div class="section-title">Select Ingestion Stream</div>', unsafe_allow_html=True)
    input_mode = st.radio(
        "Stream Selection", 
        ["Preset: Fire Video (testing video.mp4)", "Preset: Weapon Video (testing video 2.mp4)", "Upload Video File", "Live Stream"], 
        index=0,
        label_visibility="collapsed"
    )

with col_ctrl2:
    st.markdown('<div class="section-title">Ingest Security Footage</div>', unsafe_allow_html=True)
    if input_mode == "Upload Video File":
        uploaded_video = st.file_uploader("Upload video footage", type=["mp4", "avi", "mov"], label_visibility="collapsed")
    elif input_mode == "Preset: Fire Video (testing video.mp4)":
        uploaded_video = None
        st.markdown('<div style="background: rgba(14, 165, 233, 0.12); border: 1px solid rgba(56, 189, 248, 0.35); border-radius: 10px; padding: 10px 14px; font-size: 0.84rem; color: #38BDF8;">📹 <strong>Loaded:</strong> <code>testing video.mp4</code> — Zone 102 Fire & Smoke Thermal Test</div>', unsafe_allow_html=True)
    elif input_mode == "Preset: Weapon Video (testing video 2.mp4)":
        uploaded_video = None
        st.markdown('<div style="background: rgba(245, 158, 11, 0.12); border: 1px solid rgba(245, 158, 11, 0.35); border-radius: 10px; padding: 10px 14px; font-size: 0.84rem; color: #FBBF24;">📹 <strong>Loaded:</strong> <code>testing video 2.mp4</code> — Server Room Intrusion & Handgun Detection</div>', unsafe_allow_html=True)
    else:
        uploaded_video = None
        st.caption("Live Camera Stream selected — click START in the webcam panel below.")

with col_ctrl3:
    st.markdown('<div class="section-title">Stream Management</div>', unsafe_allow_html=True)
    selected_cam = st.selectbox("Active Camera", ["Camera 1 • Zone 102 (Corridor A)", "Camera 2 • Lobby 1", "Camera 3 • Perimeter North"], label_visibility="collapsed")

# Backend URLs
BACKEND_URL = "http://127.0.0.1:8000"
ANALYZE_ENDPOINT = f"{BACKEND_URL}/analyze-frame"
ROUTE_ENDPOINT = f"{BACKEND_URL}/evacuation-route"
CAMERA_ZONE = "102"

# Session State
if 'pipeline_log' not in st.session_state:
    st.session_state.pipeline_log = []
if 'alerts' not in st.session_state:
    st.session_state.alerts = []
if 'notified_threat_types' not in st.session_state:
    st.session_state.notified_threat_types = set()

# ---------------------------------------------------------------------------
# MAIN WORKSPACE GRID
# ---------------------------------------------------------------------------
col_left, col_right = st.columns([1.25, 1])

# Shared state for live camera thread
if 'live_cam_running' not in st.session_state:
    st.session_state.live_cam_running = False
if 'live_frame_queue' not in st.session_state:
    st.session_state.live_frame_queue = queue.Queue(maxsize=2)
# Thread handle and stop signal persisted across reruns so they can always be reached
if 'cam_stop_event' not in st.session_state:
    st.session_state.cam_stop_event = None   # threading.Event or None
if 'cam_thread' not in st.session_state:
    st.session_state.cam_thread = None        # threading.Thread or None

def _camera_reader_thread(q: queue.Queue, stop_event: threading.Event):
    """Background thread: reads frames from OpenCV camera and pushes to queue."""
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # CAP_DSHOW avoids WDM conflicts on Windows
    if not cap.isOpened():
        cap = cv2.VideoCapture(0)  # fallback without backend hint
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    while not stop_event.is_set():
        ret, frame = cap.read()
        if ret:
            try:
                q.put_nowait(frame)
            except queue.Full:
                try:
                    q.get_nowait()
                    q.put_nowait(frame)
                except queue.Empty:
                    pass
        else:
            time.sleep(0.05)
    cap.release()

with col_left:
    st.markdown('<div class="section-title">Real-Time Surveillance</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Zone 102 (Corridor A)</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="feed-container">', unsafe_allow_html=True)
    if input_mode == "Live Stream":
        stframe = st.empty()
        col_cam_btn1, col_cam_btn2 = st.columns(2)
        with col_cam_btn1:
            start_cam = st.button("▶ Start Live Camera", use_container_width=True)
        with col_cam_btn2:
            stop_cam = st.button("⏹ Stop Camera", use_container_width=True)

        if start_cam:
            # Signal and join any existing thread before spawning a new one
            if st.session_state.cam_stop_event is not None:
                st.session_state.cam_stop_event.set()
            if st.session_state.cam_thread is not None and st.session_state.cam_thread.is_alive():
                st.session_state.cam_thread.join(timeout=2.0)
            st.session_state.cam_stop_event = None
            st.session_state.cam_thread = None
            # Reset queue and arm the running flag
            st.session_state.live_frame_queue = queue.Queue(maxsize=2)
            st.session_state.live_cam_running = True
        if stop_cam:
            if st.session_state.cam_stop_event is not None:
                st.session_state.cam_stop_event.set()
            st.session_state.live_cam_running = False
    else:
        stframe = st.empty()
        
    feed_status_placeholder = st.empty()
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Alert Feed Panel
    st.markdown('<div style="margin-top: 20px;"></div>', unsafe_allow_html=True)
    col_af_header, col_af_reset = st.columns([2.2, 1.2])
    with col_af_header:
        st.markdown('<div class="section-title">Threat & Response Alert Feed</div>', unsafe_allow_html=True)
        st.markdown('<div style="font-size: 0.8rem; color: #64748B; margin-bottom: 12px;">Real-time feed for high-priority active incidents.</div>', unsafe_allow_html=True)
    with col_af_reset:
        st.markdown('<div class="reset-btn-container">', unsafe_allow_html=True)
        if st.button("🔄 Reset / Clear Alerts", use_container_width=True):
            st.session_state.alerts = []
            st.session_state.pipeline_log = []
            st.session_state.notified_threat_types = set()
            try:
                requests.post(f"{BACKEND_URL}/reset", timeout=2)
            except Exception:
                pass
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    alerts_placeholder = st.empty()

with col_right:
    # Evacuation Route Section (Full height focus)
    st.markdown('<div class="section-title">Evacuation Routing</div>', unsafe_allow_html=True)
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    route_image_placeholder = st.empty()
    route_image_placeholder.markdown("""
    <div class="route-standby-card">
        <div style="font-size: 2rem; margin-bottom: 8px; opacity: 0.85;">🗺️</div>
        <div style="font-size: 0.92rem; font-weight: 700; color: #E2E8F0;">Dynamic Evacuation Graph Standby</div>
        <div style="font-size: 0.8rem; color: #64748B; margin-top: 6px; max-width: 320px; line-height: 1.4;">
            Real-time Dijkstra escape routing will automatically isolate the hazard node and render optimal path here upon incident verification.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style="font-size: 0.78rem; color: #64748B; margin-top: 10px;">
        💡 <em>Dynamic graph automatically isolates hazard origin room and computes the shortest obstacle-free escape path to safe exits.</em>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# RENDERING HELPERS
# ---------------------------------------------------------------------------
def render_feed_status(status="NORMAL", hazard="FIRE"):
    if status == "FULL_ALERT":
        html_s = f"""
        <div class="feed-status-bar">
            <span class="feed-status-hazard">🚨 {hazard.upper()} ORIGIN DETECTED — Thermal & Persistence Validated</span>
            <span class="system-active-pill" style="border-color: #EF4444; color: #F87171; background: rgba(239, 68, 68, 0.15);">CRITICAL ALERT</span>
        </div>
        """
    elif status == "WEAPON":
        html_s = """
        <div class="feed-status-bar" style="border-color: rgba(239, 68, 68, 0.4);">
            <span class="feed-status-hazard" style="color: #F87171;">🚨 LETHAL WEAPON DETECTED — Armed Threat Confirmed</span>
            <span class="system-active-pill" style="border-color: #EF4444; color: #F87171; background: rgba(239, 68, 68, 0.15);">HIGH THREAT</span>
        </div>
        """
    elif status == "SUSPICIOUS":
        html_s = """
        <div class="feed-status-bar" style="border-color: rgba(245, 158, 11, 0.4);">
            <span class="feed-status-hazard" style="color: #FBBF24;">⚠️ SUSPICIOUS ACTIVITY — Unauthorized Zone Presence</span>
            <span class="system-active-pill" style="border-color: #F59E0B; color: #FBBF24; background: rgba(245, 158, 11, 0.15);">SECURITY ALERT</span>
        </div>
        """
    else:
        html_s = """
        <div class="feed-status-bar">
            <span class="feed-status-normal">🟢 NORMAL MONITORING — Zone 102 Secured</span>
            <span class="system-active-pill">SURVEILLANCE ACTIVE</span>
        </div>
        """
    feed_status_placeholder.markdown(html_s, unsafe_allow_html=True)

def render_alerts(alerts):
    if not alerts:
        alerts_placeholder.markdown(
            '<div style="padding: 22px; text-align: center; color: #64748B; font-size: 0.88rem; '
            'background: rgba(15, 23, 42, 0.4); border-radius: 12px; border: 1px dashed rgba(255, 255, 255, 0.08);">'
            '🟢 All monitoring zones clear • No active security incidents'
            '</div>',
            unsafe_allow_html=True
        )
        return
        
    html_out = '<div>' + ''.join(reversed(alerts)) + '</div>'
    alerts_placeholder.markdown(html_out, unsafe_allow_html=True)

# Initial Renders
render_feed_status("NORMAL")
render_alerts(st.session_state.alerts)

# ---------------------------------------------------------------------------
# CORE FRAME PROCESSING PIPELINE
# ---------------------------------------------------------------------------
def process_frame_logic(frame, frame_num, timeline=None):
    fire_triggered = False
    _, buffer = cv2.imencode('.jpg', frame)
    current_time = timeline if timeline else time.strftime("%H:%M:%S")
    
    try:
        req_data = {"zone": CAMERA_ZONE}
        if timeline:
            req_data["timeline"] = timeline
        response = requests.post(ANALYZE_ENDPOINT, data=req_data, files={"file": ("frame.jpg", buffer.tobytes(), "image/jpeg")})
        
        if response.status_code == 200:
            result = response.json()
            tag = result.get("tag")
            conf = result.get("confidence", 0.0)
            
            if tag == "fire":
                hazard_label = result.get("hazard", "Fire").upper()
                render_feed_status("FULL_ALERT", hazard=hazard_label)
                
                if "fire" not in st.session_state.notified_threat_types:
                    st.session_state.notified_threat_types.add("fire")
                    alert_html = (
                        f'<div class="alert-box-fire">'
                        f'<div class="alert-head-row">'
                        f'<div class="alert-title-text" style="color: #FCA5A5;">⚠️ CRITICAL {hazard_label} HAZARD — Zone {CAMERA_ZONE}</div>'
                        f'<span class="ack-badge">Confirmed</span>'
                        f'</div>'
                        f'<div style="font-size: 0.82rem; color: #CBD5E1; line-height: 1.5;">'
                        f'<strong>Location:</strong> Room/Corridor {CAMERA_ZONE} &nbsp;|&nbsp; <strong>Timeline:</strong> {html.escape(current_time)}<br>'
                        f'<strong>Threat:</strong> {result.get("hazard", "Fire").capitalize()} Confirmed ({conf:.2f}) &nbsp;|&nbsp; <strong>Security Dispatch:</strong> Instant & Telegram Alert Sent 📲'
                        f'</div>'
                        f'</div>'
                    )
                    st.session_state.alerts.append(alert_html)
                
                route_resp = requests.post(ROUTE_ENDPOINT, data={"fire_origin_room": CAMERA_ZONE})
                if route_resp.status_code == 200:
                    route_image_placeholder.image(route_resp.content, caption="Recommended Safe Evacuation Route", use_container_width=True)
                else:
                    st.error("Failed to compute evacuation route.")
                    
                fire_triggered = True
                
            elif tag == "weapon_detected":
                render_feed_status("WEAPON")
                reason = result.get("reason", "Weapon identified")
                loc = result.get("location") or result.get("zone") or f"Zone {CAMERA_ZONE}"
                loc_display = loc if str(loc).lower().startswith("zone") else f"Zone {loc}"
                
                if "weapon" not in st.session_state.notified_threat_types:
                    st.session_state.notified_threat_types.add("weapon")
                    alert_html = (
                        f'<div class="alert-box-weapon">'
                        f'<div class="alert-head-row">'
                        f'<div class="alert-title-text" style="color: #FDE68A;">🚨 LETHAL THREAT: WEAPON DETECTED — {html.escape(loc_display)}</div>'
                        f'<span class="ack-badge">Acknowledge</span>'
                        f'</div>'
                        f'<div style="font-size: 0.82rem; color: #CBD5E1; line-height: 1.5;">'
                        f'<strong>Location:</strong> {html.escape(loc_display)} &nbsp;|&nbsp; <strong>Timeline:</strong> {html.escape(current_time)}<br>'
                        f'<strong>Details:</strong> {html.escape(reason)} &nbsp;|&nbsp; <strong>Action:</strong> Priority Security Dispatch (Telegram Alert Sent 📲)'
                        f'</div>'
                        f'</div>'
                    )
                    st.session_state.alerts.append(alert_html)

                # Simultaneous suspicious activity in same incident
                if result.get("has_suspicious") and "suspicious" not in st.session_state.notified_threat_types:
                    st.session_state.notified_threat_types.add("suspicious")
                    s_reason = result.get("suspicious_reason", "Zone infraction")
                    s_loc = result.get("suspicious_location") or "Zone A: server room"
                    s_loc_display = s_loc if str(s_loc).lower().startswith("zone") else f"Zone {s_loc}"
                    s_alert_html = (
                        f'<div class="alert-box-suspicious">'
                        f'<div class="alert-head-row">'
                        f'<div class="alert-title-text" style="color: #FEF08A;">⚠️ Suspicious Activity — {html.escape(s_loc_display)}</div>'
                        f'<span class="ack-badge">Acknowledge</span>'
                        f'</div>'
                        f'<div style="font-size: 0.82rem; color: #CBD5E1; line-height: 1.5;">'
                        f'<strong>Location:</strong> {html.escape(s_loc_display)} &nbsp;|&nbsp; <strong>Timeline:</strong> {html.escape(current_time)}<br>'
                        f'<strong>Infraction:</strong> {html.escape(s_reason)} &nbsp;|&nbsp; <strong>Action:</strong> Security Verification (Telegram Alert Sent 📲)'
                        f'</div>'
                        f'</div>'
                    )
                    st.session_state.alerts.append(s_alert_html)
                
            elif tag == "suspicious":
                if "weapon" not in st.session_state.notified_threat_types:
                    render_feed_status("SUSPICIOUS")
                reason = result.get("reason", "Zone infraction")
                loc = result.get("location")
                if not loc:
                    import re
                    m = re.search(r"in '([^']+)'", reason)
                    if m:
                        loc = m.group(1)
                    else:
                        loc = result.get("zone") or f"Zone {CAMERA_ZONE}"
                loc_display = loc if str(loc).lower().startswith("zone") else f"Zone {loc}"
                
                if "suspicious" not in st.session_state.notified_threat_types:
                    st.session_state.notified_threat_types.add("suspicious")
                    alert_html = (
                        f'<div class="alert-box-suspicious">'
                        f'<div class="alert-head-row">'
                        f'<div class="alert-title-text" style="color: #FEF08A;">⚠️ Suspicious Activity — {html.escape(loc_display)}</div>'
                        f'<span class="ack-badge">Acknowledge</span>'
                        f'</div>'
                        f'<div style="font-size: 0.82rem; color: #CBD5E1; line-height: 1.5;">'
                        f'<strong>Location:</strong> {html.escape(loc_display)} &nbsp;|&nbsp; <strong>Timeline:</strong> {html.escape(current_time)}<br>'
                        f'<strong>Infraction:</strong> {html.escape(reason)} &nbsp;|&nbsp; <strong>Action:</strong> Security Verification (Telegram Alert Sent 📲)'
                        f'</div>'
                        f'</div>'
                    )
                    st.session_state.alerts.append(alert_html)
                
            elif tag == "minor_fire":
                pass
                
            else:
                if "fire" in st.session_state.notified_threat_types:
                    render_feed_status("FULL_ALERT")
                elif "weapon" in st.session_state.notified_threat_types:
                    render_feed_status("WEAPON")
                elif "suspicious" in st.session_state.notified_threat_types:
                    render_feed_status("SUSPICIOUS")
                else:
                    render_feed_status("NORMAL")
                
    except Exception as e:
        st.warning(f"Backend connection note: {e}")
        
    return fire_triggered

# ---------------------------------------------------------------------------
# VIDEO STREAM PROCESSING (PRESETS & UPLOAD)
# ---------------------------------------------------------------------------
is_preset_fire = (input_mode == "Preset: Fire Video (testing video.mp4)")
is_preset_weapon = (input_mode == "Preset: Weapon Video (testing video 2.mp4)")
is_custom_upload = (input_mode == "Upload Video File" and uploaded_video is not None)

if is_preset_fire or is_preset_weapon or is_custom_upload:
    if st.button("▶ Start AI Surveillance Pipeline", use_container_width=True):
        if is_preset_fire:
            video_path = os.path.abspath("testing video.mp4")
        elif is_preset_weapon:
            video_path = os.path.abspath("testing video 2.mp4")
        else:
            tfile = tempfile.NamedTemporaryFile(delete=False)
            tfile.write(uploaded_video.read())
            video_path = tfile.name
        
        # Reset backend state — auto-start uvicorn if it is not already running
        backend_ready = False
        try:
            requests.get(BACKEND_URL, timeout=2)
            backend_ready = True
        except Exception:
            pass

        if not backend_ready:
            # Attempt to launch uvicorn as a background subprocess
            try:
                proc = subprocess.Popen(
                    [sys.executable, "-m", "uvicorn", "backend.main:app", "--port", "8000"],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    cwd=os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
                )
                st.info("Backend not running — auto-starting uvicorn... please wait.")
                # Retry up to 10 times (5 seconds total) waiting for the server to bind
                for _ in range(10):
                    time.sleep(0.5)
                    try:
                        requests.get(BACKEND_URL, timeout=1)
                        backend_ready = True
                        break
                    except Exception:
                        continue
            except Exception as launch_err:
                st.error(f"Could not auto-start backend: {launch_err}. "
                         "Run manually: `uvicorn backend.main:app --port 8000`")
                st.stop()

        if not backend_ready:
            st.error("Backend did not become responsive after 5 seconds. "
                     "Run manually: `uvicorn backend.main:app --port 8000`")
            st.stop()

        try:
            requests.post(f"{BACKEND_URL}/reset", timeout=2)
        except Exception:
            pass
            
        st.session_state.alerts = []
        st.session_state.pipeline_log = []
        st.session_state.notified_threat_types = set()
        
        cap = cv2.VideoCapture(video_path)
        fps = cap.get(cv2.CAP_PROP_FPS)
        if fps <= 0 or np.isnan(fps):
            fps = 24.0
        fire_triggered = False
        
        while cap.isOpened() and not fire_triggered:
            ret, frame = cap.read()
            if not ret:
                break
                
            frame_num = int(cap.get(cv2.CAP_PROP_POS_FRAMES))
            stframe.image(frame, channels="BGR", use_container_width=True)
            
            # Analyze every 3rd frame for responsive weapon & suspicious activity detection
            if frame_num % 3 == 0:
                elapsed_sec = frame_num / fps
                mins = int(elapsed_sec // 60)
                secs = int(elapsed_sec % 60)
                subsec = int((elapsed_sec % 1) * 10)
                timeline_str = f"{mins:02d}:{secs:02d}.{subsec}s (Frame {frame_num})"
                fire_triggered = process_frame_logic(frame, frame_num, timeline=timeline_str)
                render_alerts(st.session_state.alerts)
                
            time.sleep(0.01)
            
        cap.release()
        if not fire_triggered:
            st.info("Surveillance video playback complete. No sustained emergency detected.")

# ---------------------------------------------------------------------------
# LIVE STREAM PROCESSING (OpenCV-based — no WebRTC, no browser permissions)
# ---------------------------------------------------------------------------
if input_mode == "Live Stream" and st.session_state.live_cam_running:
    # --- Backend health-check + auto-start (same logic as video-upload path) ---
    backend_ready = False
    try:
        requests.get(BACKEND_URL, timeout=2)
        backend_ready = True
    except Exception:
        pass

    if not backend_ready:
        try:
            subprocess.Popen(
                [sys.executable, "-m", "uvicorn", "backend.main:app", "--port", "8000"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                cwd=os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
            )
            st.info("Backend not running — auto-starting uvicorn... please wait.")
            for _ in range(10):
                time.sleep(0.5)
                try:
                    requests.get(BACKEND_URL, timeout=1)
                    backend_ready = True
                    break
                except Exception:
                    continue
        except Exception as launch_err:
            st.error(f"Could not auto-start backend: {launch_err}")
            st.session_state.live_cam_running = False
            st.stop()

    if not backend_ready:
        st.error("Backend did not start. Run: `uvicorn backend.main:app --port 8000`")
        st.session_state.live_cam_running = False
        st.stop()

    st.session_state.alerts = []
    st.session_state.pipeline_log = []
    st.session_state.notified_threat_types = set()
    render_alerts(st.session_state.alerts)

    # Spawn camera reader thread — store both the event and the thread in session_state
    # so that any future Streamlit rerun can reach and stop them.
    stop_event = threading.Event()
    cam_thread = threading.Thread(
        target=_camera_reader_thread,
        args=(st.session_state.live_frame_queue, stop_event),
        daemon=True
    )
    cam_thread.start()
    st.session_state.cam_stop_event = stop_event
    st.session_state.cam_thread = cam_thread

    fire_confirmed = False   # Only True on FULL_ALERT fire — the only event that stops the stream
    frame_num = 0
    MAX_LIVE_FRAMES = 9000   # safety cap (~15 min @ ~10fps analysis)

    while not fire_confirmed and st.session_state.live_cam_running and frame_num < MAX_LIVE_FRAMES:
        try:
            frame = st.session_state.live_frame_queue.get(timeout=1.0)
        except queue.Empty:
            continue

        frame_num += 1
        stframe.image(frame, channels="BGR", use_container_width=True)

        # Analyse every 3rd frame — faster weapon/suspicious response than every 5th
        if frame_num % 3 == 0:
            timeline_str = f"Live {datetime.now().strftime('%H:%M:%S')}"
            fire_confirmed = process_frame_logic(frame, frame_num, timeline=timeline_str)
            render_alerts(st.session_state.alerts)

        time.sleep(0.033)  # ~30fps display cadence

    # Signal the thread and clear session_state handles
    stop_event.set()
    st.session_state.cam_stop_event = None
    st.session_state.cam_thread = None
    st.session_state.live_cam_running = False

    if fire_confirmed:
        st.warning("⚠️ Critical fire hazard confirmed. Evacuation routing active above.")
    else:
        st.info("Live camera stream ended. No sustained emergency detected.")

