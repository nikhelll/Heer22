
import streamlit as st
from datetime import datetime
import os
import base64
from PIL import Image
from io import BytesIO
from streamlit_autorefresh import st_autorefresh


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Happy 22nd Birthday, Heer ❤️",
    page_icon="🎂",
    layout="centered"
)


# ---------------------------------------------------------
# FILE PATHS
# ---------------------------------------------------------

# All photos and the song are in the repository root
photo_dir = "."
song_path = "Avicii - The Nights (Lyrics).mp3"

# Birthday date
birthday = datetime(2026, 12, 30, 0, 0, 0)

# Song duration in seconds
song_duration = 173

# Time each photo stays on screen
slide_duration = 7
