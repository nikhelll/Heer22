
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
song_duration = 231

# Time each photo stays on screen
slide_duration = 7


# ---------------------------------------------------------
# PHOTO SLIDESHOW
# ---------------------------------------------------------

slides = [
    (1, "STEM Ball with Siddhi and Anvi ❤️"),
    (2, "From being with your old friends..."),

    (3, "Meeting Daniel and me!"),
    (4, "...to meeting some new ones."),

    (5, "The fun nights out..."),
    (6, "The fun nights out..."),
    (7, "The fun nights out..."),
    (8, "The fun nights out..."),

    (9, "Chun Cafe, Amsterdam 🇳🇱"),
    (10, "Iceland – Part 1 🇮🇸"),
    (11, "Iceland – Part 2 🇮🇸"),

    (11, "And most importantly, the moments with your family!"),
    (12, "And most importantly, the moments with your family!"),
    (13, "And most importantly, the moments with your family!"),
    (14, "And most importantly, the moments with your family!"),
    (15, "And most importantly, the moments with your family!"),
    (16, "And most importantly, the moments with your family!"),
    (17, "Graduation day! 🎓"),
    (18, "And most importantly, the moments with your family!"),
    (19, "And most importantly, the moments with your family!"),
    (20, "And most importantly, the moments with your family!"),
]


# ---------------------------------------------------------
# CUSTOM STYLING
# ---------------------------------------------------------

st.markdown(
    """
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600;700&display=swap');

    .stApp {
        background: linear-gradient(135deg, #fff5f5, #ffe4ec);
        color: #49343c;
    }

    h1, h2, h3 {
        font-family: 'Playfair Display', serif !important;
        color: #87465f !important;
    }

    .main-title {
        font-family: 'Playfair Display', serif;
        font-size: 46px;
        font-weight: 600;
        text-align: center;
        color: #87465f;
        margin-top: 20px;
        margin-bottom: 10px;
    }

    .subtitle {
        font-family: 'Playfair Display', serif;
        font-size: 21px;
        text-align: center;
        color: #a56c80;
        margin-bottom: 30px;
    }

    .photo-container {
        position: relative;
        width: 100%;
        margin: 20px auto;
        border-radius: 18px;
        overflow: hidden;
        box-shadow: 0 8px 25px rgba(100, 50, 70, 0.2);
    }

    .photo-container img {
        width: 100%;
        display: block;
        border-radius: 18px;
    }

    .photo-overlay {
        position: absolute;
        bottom: 0;
        left: 0;
        width: 100%;
        padding: 45px 15px 25px 15px;
        box-sizing: border-box;
        background: linear-gradient(
            transparent,
            rgba(0, 0, 0, 0.75)
        );
        color: white;
        text-align: center;
        font-family: 'Playfair Display', serif;
        font-size: 25px;
        font-weight: 500;
    }

    .final-message {
        font-family: 'Playfair Display', serif;
        text-align: center;
        font-size: 20px;
        line-height: 1.8;
        color: #694354;
        padding: 20px 10px;
    }

    .countdown {
        text-align: center;
        font-family: 'Playfair Display', serif;
        font-size: 25px;
        color: #87465f;
        padding: 20px;
    }

    div.stButton > button {
        background-color: #c77d98;
        color: white;
        border: none;
        border-radius: 25px;
        padding: 12px 30px;
        font-family: 'Playfair Display', serif;
        font-size: 18px;
    }

    div.stButton > button:hover {
        background-color: #a85f7b;
        color: white;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------

def get_photo(photo_number):

    """Load a photo from the repository root."""

    photo_path = os.path.join(
        photo_dir,
        f"{photo_number}.jpeg"
    )

    if not os.path.exists(photo_path):
        return None

    return Image.open(photo_path)


def image_to_base64(image):

    """Convert a PIL image to base64."""

    buffer = BytesIO()
    image.save(buffer, format="JPEG")

    return base64.b64encode(
        buffer.getvalue()
    ).decode()


# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------

st.markdown(
    '<div class="main-title">Happy 22nd Birthday, Heer! ❤️</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">A little celebration of your year...</div>',
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# BIRTHDAY COUNTDOWN
# ---------------------------------------------------------

now = datetime.now()

if now < birthday:

    remaining = birthday - now

    days = remaining.days
    hours = remaining.seconds // 3600
    minutes = (remaining.seconds % 3600) // 60
    seconds = remaining.seconds % 60

    st.markdown(
        f"""
        <div class="countdown">
            Your birthday is almost here! 🎂<br><br>
            {days} days · {hours} hours ·
            {minutes} minutes · {seconds} seconds
        </div>
        """,
        unsafe_allow_html=True
    )

    st_autorefresh(
        interval=1000,
        limit=None,
        key="birthday_countdown"
    )

    st.stop()


# ---------------------------------------------------------
# BIRTHDAY INTRODUCTION
# ---------------------------------------------------------

st.markdown(
    """
    <div class="final-message">
        You've done a lot this year! ❤️<br><br>

        From being with your old friends...<br>
        to meeting new ones...<br>
        the fun nights out...<br>
        and the places you travelled to...<br><br>

        And most importantly,<br>
        the moments with your family!
    </div>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# CHECK ASSETS
# ---------------------------------------------------------

missing_photos = []

for photo_number in range(1, 21):

    photo_path = os.path.join(
        photo_dir,
        f"{photo_number}.jpeg"
    )

    if not os.path.exists(photo_path):
        missing_photos.append(photo_number)


if missing_photos:

    st.error(
        f"These photos could not be found: {missing_photos}. "
        "Please check that the photos are in the repository "
        "and named 1.jpeg through 20.jpeg."
    )

    st.stop()


if not os.path.exists(song_path):

    st.error(
        "The birthday song could not be found. "
        "Please check the MP3 filename in your repository."
    )

    st.stop()


# ---------------------------------------------------------
# START THE CELEBRATION
# ---------------------------------------------------------

if "started" not in st.session_state:
    st.session_state.started = False

if "start_time" not in st.session_state:
    st.session_state.start_time = None


if not st.session_state.started:

    st.markdown(
        """
        <div class="final-message">
            So, before anything else...<br>
            press play and enjoy! 🎶
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(
        "Start your birthday surprise ❤️",
        use_container_width=True
    ):

        st.session_state.started = True
        st.session_state.start_time = datetime.now()

        st.rerun()

    st.stop()


# ---------------------------------------------------------
# SLIDESHOW TIMING
# ---------------------------------------------------------

st_autorefresh(
    interval=1000,
    limit=None,
    key="birthday_slideshow_refresh"
)

elapsed = (
    datetime.now() - st.session_state.start_time
).total_seconds()

# Calculate the current photo
current_slide = int(elapsed // slide_duration)

# Keep the slide index within the sequence
current_slide = min(current_slide, len(slides) - 1)


# ---------------------------------------------------------
# MUSIC PLAYER
# ---------------------------------------------------------

with open(song_path, "rb") as song_file:
    song_bytes = song_file.read()

st.audio(
    song_bytes,
    format="audio/mp3",
    start_time=int(elapsed)
)


# ---------------------------------------------------------
# DISPLAY CURRENT PHOTO
# ---------------------------------------------------------

photo_number, caption = slides[current_slide]

photo = get_photo(photo_number)

if photo is not None:

    encoded_image = image_to_base64(photo)

    st.markdown(
        f"""
        <div class="photo-container">
            <img src="data:image/jpeg;base64,{encoded_image}">
            <div class="photo-overlay">
                {caption}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ---------------------------------------------------------
# SLIDESHOW PROGRESS
# ---------------------------------------------------------

progress = min(
    elapsed / song_duration,
    1.0
)

st.progress(progress)

st.caption(
    f"Memory {current_slide + 1} of {len(slides)}"
)


# ---------------------------------------------------------
# FINAL BIRTHDAY MESSAGE
# ---------------------------------------------------------

if elapsed >= song_duration:

    st.markdown("---")

    st.markdown(
        """
        <div class="main-title">
            And here's to you, Heer! ❤️
        </div>

        <div class="final-message">

            This year has been nothing short of fully lived.

            <br><br>

            From old friendships to new beginnings,
            from spontaneous nights out to unforgettable
            adventures, and all the moments spent with
            the people closest to you.

            <br><br>

            I am personally very grateful to have made
            a new friend and to have shared some lovely
            memories along the way.

            <br><br>

            I hope 22 brings you even more adventures,
            happiness, laughter and unforgettable moments.

            <br><br>

            <strong>Happy 22nd Birthday, Heer! ❤️</strong>

            <br><br>

            With love,<br>
            Nikhil

        </div>
        """,
        unsafe_allow_html=True
    )

    st.balloons()
