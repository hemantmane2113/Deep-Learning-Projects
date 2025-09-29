from PIL import Image, ImageDraw, ImageFont
import requests
from io import BytesIO

# -----------------------------
# Config
# -----------------------------
WIDTH, HEIGHT = 1200, 600
BACKGROUND_COLOR = (15, 15, 40)
TEXT_COLOR = (255, 255, 255)
ACCENT_COLOR = (0, 200, 255)
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"  # adjust as needed
AVATAR_URL = "https://avatars.githubusercontent.com/u/000000?v=4"  # replace with your GitHub avatar URL

# User info
name = "Hemant Mane"
title = "Research Fellow | Data Scientist | Ex-Civil Services Aspirant"
research = "Working on ISRO Chandrayaan-2 Lunar Data Analysis"
skills = "Python | SQL | PowerBI | ML | Deep Learning | GenAI | Automation"

# Badges (can add more)
badges_urls = [
    "https://img.shields.io/badge/Python-Badge-blue?style=flat-square&logo=python&logoColor=white",
    "https://img.shields.io/badge/SQL-Badge-blue?style=flat-square&logo=mysql&logoColor=white",
    "https://img.shields.io/badge/TensorFlow-Badge-orange?style=flat-square&logo=tensorflow&logoColor=white",
    "https://img.shields.io/badge/PyTorch-Badge-red?style=flat-square&logo=pytorch&logoColor=white",
    "https://img.shields.io/badge/HuggingFace-Badge-yellow?style=flat-square&logo=huggingface&logoColor=black",
]

# Social links
social_links = [
    ("LinkedIn", "https://linkedin.com/in/yourprofile"),
    ("GitHub", "https://github.com/yourprofile"),
]

# -----------------------------
# Create base image
# -----------------------------
card = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND_COLOR)
draw = ImageDraw.Draw(card)

# -----------------------------
# Load fonts
# -----------------------------
font_large = ImageFont.truetype(FONT_PATH, 50)
font_medium = ImageFont.truetype(FONT_PATH, 30)
font_small = ImageFont.truetype(FONT_PATH, 24)

# -----------------------------
# Load avatar
# -----------------------------
try:
    response = requests.get(AVATAR_URL)
    avatar = Image.open(BytesIO(response.content)).convert("RGBA")
    avatar = avatar.resize((150, 150))
    card.paste(avatar, (50, 50), avatar)
except Exception as e:
    print("Could not load avatar:", e)

# -----------------------------
# Draw text
# -----------------------------
draw.text((220, 50), name, fill=ACCENT_COLOR, font=font_large)
draw.text((220, 120), title, fill=TEXT_COLOR, font=font_medium)
draw.text((220, 180), research, fill=TEXT_COLOR, font=font_small)
draw.text((220, 230), "Skills:", fill=ACCENT_COLOR, font=font_small)
draw.text((300, 230), skills, fill=TEXT_COLOR, font=font_small)

# -----------------------------
# Draw badges
# -----------------------------
x_offset, y_offset = 220, 280
for url in badges_urls:
    try:
        response = requests.get(url)
        badge = Image.open(BytesIO(response.content)).convert("RGBA")
        badge = badge.resize((180, 40))
        card.paste(badge, (x_offset, y_offset), badge)
        x_offset += 190
    except:
        continue

# -----------------------------
# Draw social links
# -----------------------------
x_offset, y_offset = 220, 340
draw.text((x_offset, y_offset), "Social:", fill=ACCENT_COLOR, font=font_small)
x_offset += 100
for name, url in social_links:
    draw.text((x_offset, y_offset), f"{name}: {url}", fill=TEXT_COLOR, font=font_small)
    y_offset += 30

# -----------------------------
# Save card
# -----------------------------
card.save("github_profile_card_full.png")
print("Profile card saved as github_profile_card_full.png")
