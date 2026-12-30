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


# ---------------------------------------------------------
# PHOTO SLIDESHOW
# ---------------------------------------------------------


slides = [
    (1, "From being with your old friends... (STEM Ball with Siddhi and Anvi ❤️)"),
    (2, "And being out with them."),
    (3, "...to meeting some new ones. (Meeting Daniel and me!)"),
    (4, "...and spending time with them (Joint celebration)"),
    (5, "The fun nights out..."),
    (6, "Cool selfie!!!"),
    (7, "A moment for the dresses..."),
    ("7A", "Cool post-photo booth moment..."),
    ("7B", "Another wholesome moment :)"),
    (8, "Girls' dinner out"),
    (9, "...the warm places you travelled to (Chun Cafe, Amsterdam 🇳🇱)"),
    (10, "And the cold too!!! Brrr (Iceland - Part 1 🇮🇸)"),
    (11, "Aura farming on holiday (Iceland - Part 2 🇮🇸)"),
    (12, "And most importantly, the moments with your family (Soaking in the sun)"),
    (13, "Looking pretty in traditional!"),
    (14, "A moment for the ladies!"),
    (15, "Cute moment"),
    (16, "Graduation day love!"),
    (17, "Graduation part 2 (the smile says it all!)"),
    (18, "How cute is he!!!"),
    (19, "A moment for the blessings"),
    (20, "A final wholesome moment.")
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

elapsed = (
    datetime.now() - st.session_state.start_time
).total_seconds()

# 22 photos x 7 seconds = 154 seconds (2:34).
# Refresh during the slideshow, then stop refreshing for the final animation.
slideshow_duration = len(slides) * slide_duration

if elapsed < slideshow_duration:
    st_autorefresh(
        interval=1000,
        limit=None,
        key="birthday_slideshow_refresh"
    )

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

if elapsed < slideshow_duration:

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

    # Slideshow progress
    progress = min(
        elapsed / slideshow_duration,
        1.0
    )

    st.progress(progress)

    st.caption(
        f"Memory {current_slide + 1} of {len(slides)}"
    )


# ---------------------------------------------------------
# FINAL BIRTHDAY MESSAGE AND BALLOON ANIMATION
# ---------------------------------------------------------

# The final screen begins as soon as all 22 photos have appeared.
# 22 photos x 7 seconds = 154 seconds (2:34).
# The song lasts 173 seconds, leaving 19 seconds for this message.

if elapsed >= slideshow_duration:

    st.markdown(
        """
        <style>
        .birthday-ending {
            position: relative;
            min-height: 470px;
            width: 100%;
            overflow: hidden;
            border-radius: 22px;
            background:
                radial-gradient(
                    circle at 15% 15%,
                    rgba(255, 255, 255, 0.9),
                    transparent 28%
                ),
                radial-gradient(
                    circle at 85% 80%,
                    rgba(255, 255, 255, 0.65),
                    transparent 25%
                ),
                linear-gradient(
                    145deg,
                    #fff5f7 0%,
                    #f9dce7 55%,
                    #f3c8d8 100%
                );
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 8px 25px rgba(100, 50, 70, 0.15);
            font-family: 'Playfair Display', serif;
        }

        .birthday-ending .message {
            position: relative;
            z-index: 3;
            width: 100%;
            box-sizing: border-box;
            padding: 30px 24px;
            text-align: center;
            color: #75465a;
            font-size: 18px;
            line-height: 1.65;
            opacity: 0;
            animation: messageFadeIn 2s ease-out 0.5s forwards;
        }

        .birthday-ending .opening {
            color: #87465f;
            font-size: 25px;
            font-weight: 600;
            line-height: 1.3;
            margin-bottom: 20px;
        }

        .birthday-ending .birthday-wish {
            color: #87465f;
            font-size: 28px;
            font-weight: 700;
            line-height: 1.35;
            margin-top: 20px;
        }

        .birthday-ending .signature {
            font-size: 19px;
            font-style: italic;
            margin-top: 8px;
        }

        .floating-balloon {
            position: absolute;
            z-index: 1;
            left: 50%;
            bottom: -130px;
            font-family: sans-serif;
            font-size: 88px;
            line-height: 1;
            transform: translateX(-50%);
            animation: balloonFloat 19s ease-in-out forwards;
            filter: drop-shadow(
                0 8px 8px rgba(120, 60, 85, 0.16)
            );
            pointer-events: none;
        }

        @keyframes balloonFloat {
            0% {
                bottom: -130px;
                transform: translateX(-50%) rotate(-8deg);
            }
            25% {
                transform: translateX(calc(-50% + 15px)) rotate(7deg);
            }
            50% {
                transform: translateX(calc(-50% - 12px)) rotate(-6deg);
            }
            75% {
                transform: translateX(calc(-50% + 10px)) rotate(5deg);
            }
            100% {
                bottom: 115%;
                transform: translateX(-50%) rotate(-4deg);
            }
        }

        @keyframes messageFadeIn {
            to {
                opacity: 1;
            }
        }

        @media (max-width: 600px) {
            .birthday-ending {
                min-height: 510px;
            }

            .birthday-ending .message {
                padding: 24px 16px;
                font-size: 16px;
                line-height: 1.55;
            }

            .birthday-ending .opening {
                font-size: 22px;
            }

            .birthday-ending .birthday-wish {
                font-size: 24px;
            }
        }
        </style>

        <div class="birthday-ending">
            <div class="floating-balloon" aria-hidden="true">🎈</div>

            <div class="message">
                <div class="opening">
                    To the coolest person I've met this year ❤️
                </div>

                I'm so glad we're friends, and I'm grateful for
                the time we've spent together this year,
                both running and dining.

                <br><br>

                I will treasure this friendship for years.

                <div class="birthday-wish">
                    Happy birthday, twin!!
                </div>

                <div class="signature">
                    — Nikhil
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
