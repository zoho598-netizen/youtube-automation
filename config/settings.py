"""
YouTube Shorts Automation - Configuration
All settings in one place. Fill in your API keys.
"""

import os
from pathlib import Path

# Load .env file if python-dotenv is installed
try:
    from dotenv import load_dotenv
    _env_path = Path(__file__).resolve().parent.parent / ".env"
    if _env_path.exists():
        load_dotenv(_env_path)
except ImportError:
    pass  # python-dotenv is optional

# ============================================================
# PROJECT PATHS
# ============================================================
BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"
OUTPUT_DIR = BASE_DIR / "output"
TEMPLATES_DIR = BASE_DIR / "templates"
LOGS_DIR = BASE_DIR / "logs"

# Create dirs if missing
for d in [ASSETS_DIR, OUTPUT_DIR, TEMPLATES_DIR, LOGS_DIR]:
    d.mkdir(exist_ok=True)

# ============================================================
# FREE API KEYS (Get these for free)
# ============================================================

# Pexels - Free stock video/images
# Sign up: https://www.pexels.com/api/
PEXELS_API_KEY = os.getenv("PEXELS_API_KEY", "toN4xcxMJHBvrpGeXFIj41K3fmRRv6aMSMgTlnzl7gVRiSk75ffiJWqL")

# Pixabay - Free stock video/images (backup)
# Sign up: https://pixabay.com/api/docs/
PIXABAY_API_KEY = os.getenv("PIXABAY_API_KEY", "47824708-7e6eaa0754e951a01a405dac6")

# YouTube Data API - Free quota (10,000 units/day)
# Setup: https://console.cloud.google.com
# Enable: YouTube Data API v3
# Create: OAuth 2.0 Client ID (Desktop app)
# Download: client_secret.json → put in config/ folder
YOUTUBE_CLIENT_SECRET_FILE = str(BASE_DIR / "config" / "client_secret.json")
YOUTUBE_TOKEN_FILE = str(BASE_DIR / "config" / "youtube_token.json")

# ============================================================
# LOCAL AI (Ollama - 100% FREE)
# Install: https://ollama.com
# Then: ollama pull llama3.2:1b
# ============================================================
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2:1b"
OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"

# ============================================================
# LANGUAGE SETTINGS
# ============================================================
CONTENT_LANGUAGE = "english"  # "hindi" or "english"
# Hindi me scripts likhega, Hinglish style (Hindi + English mix)
# Jo Indian audience ko sabse zyada pasand aata hai

# ============================================================
# FREE VOICE (edge-tts - Microsoft Edge TTS, completely free)
# pip install edge-tts
# ============================================================
# # Voice settings
VOICE_NAME   = "en-US-ChristopherNeural" # Deep, dramatic voice for mystery
VOICE_RATE   = "-10%"             # Slightly faster, but still dramatic and mysterious
VOICE_PITCH  = "-10Hz"            # Very deep pitch
VOICE_VOLUME = "+20%"             # Loud, commanding presence
# "hi-IN-SwaraNeural"         - Hindi female
# "en-US-ChristopherNeural"   - English male dramatic
# "en-US-JennyNeural"         - English female
# "en-IN-PrabhatNeural"       - Indian English male
# "en-US-GuyNeural"           - Standard, clear male voice

# ============================================================
# VIDEO SETTINGS
# ============================================================
VIDEO_WIDTH = 1080
VIDEO_HEIGHT = 1920  # 9:16 vertical for Shorts
VIDEO_FPS = 30
VIDEO_MAX_DURATION = 59  # YouTube Shorts limit
VIDEO_TARGET_DURATION = 33 # Target length (longer = more watch time)
FONT_SIZE = 10  # Subtitle font size (smaller for Hindi = more readable)
FONT_COLOR = "white"
FONT_BORDER_COLOR = "black"
FONT_BORDER_WIDTH = 4
SUBTITLE_STYLE = "bold"  # bold subtitles for professional look
BACKGROUND_MUSIC_VOLUME = 0.25  # 25% volume for bg music (more present)

# ============================================================
# CONTENT NICHES (Hindi audience - India focused)
# ============================================================
NICHES = [
    {
        "name": "Dark Psychology Facts",
        "keywords": ["dark psychology", "manipulation tactics", "mind control", "psychological tricks", "human behavior"],
        "subreddits": ["r/psychology", "r/manipulation", "r/socialskills"]
    },
    {
        "name": "Narcissist & Toxic People",
        "keywords": ["narcissist signs", "toxic people", "gaslighting", "emotional abuse", "red flags"],
        "subreddits": ["r/NarcissisticAbuse", "r/raisedbynarcissists", "r/relationship_advice"]
    },
    {
        "name": "Body Language Secrets",
        "keywords": ["body language", "microexpressions", "lying signs", "hidden emotions", "nonverbal cues"],
        "subreddits": ["r/psychology", "r/socialskills", "r/bodyLanguage"]
    },
    {
        "name": "Persuasion & Influence",
        "keywords": ["persuasion techniques", "influence tactics", "Robert Cialdini", "social proof", "psychological influence"],
        "subreddits": ["r/psychology", "r/PsychologicalTricks", "r/marketing"]
    },
    {
        "name": "Cult & Brainwashing Tactics",
        "keywords": ["cult tactics", "brainwashing", "coercive control", "psychological warfare", "propaganda"],
        "subreddits": ["r/Cults", "r/psychology", "r/exjw"]
    },
    {
        "name": "Stoicism & Mental Strength",
        "keywords": ["stoicism", "mental toughness", "emotional control", "discipline mindset", "unbreakable mindset"],
        "subreddits": ["r/Stoicism", "r/selfimprovement", "r/discipline"]
    },
    {
        "name": "Power & Control Tactics",
        "keywords": ["48 laws of power", "Robert Greene", "power dynamics", "social dominance", "alpha mindset"],
        "subreddits": ["r/48lawsofpower", "r/psychology", "r/socialskills"]
    },
    {
        "name": "Cognitive Biases & Mind Tricks",
        "keywords": ["cognitive bias", "logical fallacies", "mental shortcuts", "confirmation bias", "psychology of decision making"],
        "subreddits": ["r/psychology", "r/cognitiveScience", "r/neuroscience"]
    },
    {
        "name": "Emotional Intelligence & Reading People",
        "keywords": ["emotional intelligence", "reading people", "empathy manipulation", "social awareness", "dark empathy"],
        "subreddits": ["r/emotionalintelligence", "r/psychology", "r/socialskills"]
    }
]

NICHE_VISUALS = {
    "Dark Psychology Facts": [
        "shadow person silhouette", "brain manipulation", 
        "chess strategy dark", "puppet strings control",
        "eye close up intense", "dark corridor alone"
    ],
    "Narcissist & Toxic People": [
        "mirror reflection person", "broken relationship",
        "person crying alone", "toxic smoke dark",
        "arguing couple silhouette", "shattered glass"
    ],
    "Body Language Secrets": [
        "person facial expression", "handshake close up",
        "eye contact intense", "body posture confident",
        "microexpression face", "crowd watching"
    ],
    "Persuasion & Influence": [
        "chess pieces strategy", "crowd manipulation",
        "speaker stage audience", "handshake deal",
        "mind map brain", "domino effect"
    ],
    "Cult & Brainwashing Tactics": [
        "dark hooded figures", "isolated person dark room",
        "crowd following leader", "chains breaking free",
        "shadowy silhouette group", "foggy abandoned place"
    ],
    "Stoicism & Mental Strength": [
        "person meditating dark", "warrior silhouette sunset",
        "mountain solo climber", "calm ocean storm",
        "fire burning intense", "person standing rain"
    ],
    "Power & Control Tactics": [
        "chess king piece", "businessman shadow power",
        "city skyline dark night", "handshake silhouette",
        "throne empty dark", "lion close up"
    ],
    "Cognitive Biases & Mind Tricks": [
        "optical illusion abstract", "brain neurons firing",
        "maze overhead view", "mirror distortion",
        "decision crossroads", "puzzle pieces dark"
    ],
    "Emotional Intelligence & Reading People": [
        "person deep thought", "emotional face close up",
        "two people talking intense", "heart brain balance",
        "empath silhouette", "crowd emotions"
    ],
}

# ============================================================
# SCHEDULING
# ============================================================
VIDEOS_PER_DAY = 2
SCHEDULE_INTERVAL_HOURS = 6  # Every 6 hours = 4 videos/day
UPLOAD_HOUR_START = 7  # Upload window start (AM)
UPLOAD_HOUR_END = 21  # Upload window end (PM)

# ============================================================
# LOGGING
# ============================================================
LOG_FILE = str(LOGS_DIR / "automation.log")
LOG_LEVEL = "INFO"