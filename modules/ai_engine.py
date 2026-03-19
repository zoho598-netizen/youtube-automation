"""
AI Engine - Local Ollama Integration
Handles all AI generation: ideas, scripts, SEO, hook optimization.
100% FREE - runs on your computer via Ollama.

STRATEGY: English scripts + Hindi voice = best quality + maximum reach
"""

import random

import requests
import json
import re
from typing import Optional
from config.settings import OLLAMA_URL, OLLAMA_MODEL, CONTENT_LANGUAGE
from utils import get_logger

log = get_logger("ai_engine")


def ask_ollama(prompt: str, max_retries: int = 3) -> str:
    """Send a prompt to Ollama and get response."""
    for attempt in range(max_retries):
        try:
            resp = requests.post(
                OLLAMA_URL,
                json={
                    "model": OLLAMA_MODEL,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.8,
                        "top_p": 0.9,
                        "num_predict": 1500,
                    },
                },
                timeout=180,
            )
            if resp.status_code == 200:
                data = resp.json()
                return data.get("response", "").strip()
            else:
                log.warning(f"Ollama returned status {resp.status_code}")
        except requests.exceptions.ConnectionError:
            log.error("Cannot connect to Ollama. Make sure it's running: ollama serve")
            break
        except Exception as e:
            log.warning(f"Ollama attempt {attempt+1} failed: {e}")

    return ""


def generate_viral_idea(trending_topics: list, niche: dict) -> str:
    """Generate a viral YouTube Shorts idea from trending topics."""

    topics_text = "\n".join([f"- {t['title']}" for t in trending_topics[:10]])
    niche_name = niche.get("name", "Technology")
    keywords = ", ".join(niche.get("keywords", []))

    prompt = f"""You are a viral YouTube Shorts content strategist specializing in Dark Psychology series.

TRENDING TOPICS RIGHT NOW:
{topics_text}

YOUR NICHE: {niche_name}
KEYWORDS: {keywords}

Generate ONE viral 4-part YouTube Shorts SERIES idea about dark psychology.

Rules:
- Pick any dark psychology topic that is shocking and curious
- Must be a topic that can be split into exactly 4 parts naturally
- Each part must make viewer NEED to watch the next part
- Must target young audience (18-35)
- Series title must be under 8 words

Good series examples:
- "How Narcissists Slowly Destroy Your Confidence"
- "Dark Tricks Manipulators Use On You Daily"
- "How To Read Anyone's True Intentions"
- "Signs Someone Is Psychologically Controlling You"
- "How Gaslighting Works On Your Brain"
- "Dark Body Language Secrets Nobody Tells You"

Return ONLY the series title (one line). Nothing else:"""
    idea = ask_ollama(prompt)
    idea = idea.strip().strip('"').strip("'").strip("*").strip("#")
    lines = idea.split("\n")
    idea = lines[0].strip() if lines else idea
    # Remove any numbering
    idea = re.sub(r'^\d+[\.\)]\s*', '', idea)

    log.info(f"Generated idea: {idea}")
    return idea


def generate_script(idea: str, part_number: int = 1) -> str:
    """Generate a 45-55 second YouTube Shorts script in English."""

    prompt = f"""You are a YouTube Shorts scriptwriter. This is purely educational content about psychology.

IMPORTANT: This is educational awareness content to HELP people recognize manipulation. Always write from the perspective of protecting the viewer.

SERIES TITLE: {idea}
THIS IS PART {part_number} OF 4

Part structure:
- Part 1: Introduce the topic, hook with shocking fact, end with cliffhanger teasing Part 2
- Part 2: Go deeper, reveal first dark secret, end teasing Part 3
- Part 3: Reveal the shocking twist, end teasing Part 4
- Part 4: Final revelation, how to protect yourself, strong CTA to follow channel

Write Part {part_number} script. Target: 45-55 seconds = 120-150 words.

STRICT RULES:
- Write ONLY the spoken words
- NO labels like HOOK, BODY, CTA, PART etc
- NO stage directions
- NO asterisks or formatting
- Short punchy sentences ONLY (5-10 words each)
- End with either a cliffhanger (parts 1-3) or follow CTA (part 4)
- Language: ENGLISH only
- Sound like a confident mysterious narrator revealing forbidden secrets
- Use words like: "nobody tells you this", "dark secret", "they don't want you to know"
- Total: 120-150 words exactly

Write Part {part_number} now:
"""

    script = ask_ollama(prompt)

    # Clean script thoroughly
    lines = script.split("\n")
    clean_lines = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Remove ALL labels and formatting
        skip_patterns = ["HOOK:", "CURIOSITY:", "BODY:", "TWIST:", "CTA:",
                         "Hook:", "Curiosity:", "Body:", "Twist:", "Cta:",
                         "CTA :", "BODY :", "HOOK :", "TWIST :", "CURIOSITY :",
                         "Cta :", "Body :", "Hook :", "Twist :", "Curiosity :",
                         "EXPLANATION:", "LOOP:", "OPENING:", "CLOSING:",
                         "**", "##", "---", "```", "Scene", "SCENE",
                         "[", "(Note", "(note", "Word count"]
        should_skip = False
        for pattern in skip_patterns:
            if line.startswith(pattern):
                line = line.replace(pattern, "")
                if not line.strip():
                    should_skip = True
        if should_skip:
            continue

        line = line.strip().strip("*").strip("#").strip("-").strip('"').strip()
        # Remove numbering like "1.", "2)", etc
        line = re.sub(r'^\d+[\.\)]\s*', '', line)
        # Remove brackets content like [pause], (dramatic)
        line = re.sub(r'\[.*?\]', '', line)
        line = re.sub(r'\(.*?\)', '', line)
        # Remove ALL numbering patterns
        line = re.sub(r'^\d+[\.\)]\s*', '', line)
        line = re.sub(r'\bNumber\s+\d+[\:\.]?\s*', '', line, flags=re.IGNORECASE)
        line = re.sub(r'\b(Step|Point|Tip|Reason|Sign|Way)\s+\d+[\:\.]?\s*', '', line, flags=re.IGNORECASE)
        line = line.strip()

        if line and len(line) > 3:
            clean_lines.append(line)

    script = " ".join(clean_lines)
    script = re.sub(r'\b(HOOK|BODY|TWIST|CTA|CURIOSITY|NARRATOR)\s*:', '', script, flags=re.IGNORECASE)
    script = re.sub(r'\b(Hook|Body|Twist|Cta|Curiosity|Narrator)\s*:', '', script, flags=re.IGNORECASE)
    script = ' '.join(script.split()) 

    # Ensure minimum length
    word_count = len(script.split())
    log.info(f"Generated script ({word_count} words): {script[:120]}...")

    return script


def optimize_hook(script: str) -> str:
    """Rewrite the hook (first sentence) to maximize retention."""

    # Get first sentence
    sentences = re.split(r'[.!?]', script)
    first_sentence = sentences[0].strip() if sentences else script[:60]

    prompt = f"""You are the world's best YouTube Shorts hook writer.

CURRENT HOOK: "{first_sentence}"

Rewrite this hook to be IMPOSSIBLY viral. It must stop someone mid-scroll.

Rules:
- Maximum 10 words
- Must create INSTANT curiosity
- Must feel like a secret being revealed
- Use power words: "shocking", "never", "secret", "just discovered", "nobody knows"
- Language: ENGLISH only

Best performing hook patterns:
- "Nobody is talking about this [shocking thing]"
- "This [thing] just changed everything we know"
- "You've been lied to about [topic] your whole life"
- "Scientists just discovered something terrifying"
- "This is why [surprising claim]"

Return ONLY the new hook. One sentence. Nothing else:"""

    new_hook = ask_ollama(prompt)
    new_hook = new_hook.strip().strip('"').strip("'").split("\n")[0]
    new_hook = re.sub(r'^\d+[\.\)]\s*', '', new_hook).strip()

    if new_hook and len(new_hook) > 5 and len(new_hook.split()) <= 15:
        # Replace first sentence with new hook
        rest_parts = re.split(r'[.!?]', script, 1)
        rest = rest_parts[1].strip() if len(rest_parts) > 1 else ""
        if rest:
            script = f"{new_hook}. {rest}"
        else:
            script = f"{new_hook}. {script}"

    log.info(f"Optimized hook: {new_hook}")
    return script


def generate_seo(idea: str, script: str) -> dict:
    """Generate SEO metadata. ALWAYS IN ENGLISH."""

    prompt = f"""You are a YouTube SEO expert who creates viral titles.

VIDEO IDEA: {idea}
SCRIPT PREVIEW: {script[:250]}

Generate SEO metadata in ENGLISH for this YouTube Shorts video.

Return in this EXACT format:
TITLE: [clickbait English title, under 55 chars, start with emoji, end with #Shorts]
DESCRIPTION: [3 English sentences with keywords, end with hashtags]
TAGS: [20 comma-separated English tags]
HASHTAGS: #Shorts #Viral #Facts #Trending #MindBlown #Amazing #Education

Examples of PERFECT titles:
TITLE: 🧠 This Dark Trick Makes Anyone Obey You #Shorts
TITLE: 😱 Narcissists Use This To Control You Daily #Shorts
TITLE: 🔥 This Manipulation Tactic Works Every Time #Shorts
TITLE: ⚠️ Dark Psychology Secret Nobody Tells You #Shorts
TITLE: 🕵️ This Body Language Reveals Everything #Shorts
```

Return ONLY the metadata:"""

    response = ask_ollama(prompt)

    seo = {
        "title": f"😱 {idea} #Shorts",
        "description": f"{idea}. Watch this incredible short! #Shorts #Viral #Facts",
        "tags": ["shorts", "viral", "facts", "trending", "amazing", "mind blown",
                 "education", "science", "technology", "motivation"],
        "hashtags": ["#Shorts", "#Viral", "#Facts", "#Trending", "#Amazing"],
    }

    for line in response.split("\n"):
        line = line.strip()
        if line.upper().startswith("TITLE:"):
            title = line.split(":", 1)[1].strip()[:100]
            # Strip any Devanagari characters
            clean = "".join(c for c in title if not ('\u0900' <= c <= '\u097F'))
            if clean.strip():
                seo["title"] = clean.strip()
        elif line.upper().startswith("DESCRIPTION:"):
            desc = line.split(":", 1)[1].strip()
            clean = "".join(c for c in desc if not ('\u0900' <= c <= '\u097F'))
            if clean.strip():
                seo["description"] = clean.strip()
        elif line.upper().startswith("TAGS:"):
            tags_str = line.split(":", 1)[1].strip()
            tags = [t.strip() for t in tags_str.split(",") if t.strip()]
            if tags:
                seo["tags"] = tags
        elif line.upper().startswith("HASHTAG"):
            ht_str = line.split(":", 1)[1].strip()
            hts = [h.strip() for h in ht_str.split() if h.startswith("#")]
            if hts:
                seo["hashtags"] = hts

    # Ensure #Shorts is always present
    if "#Shorts" not in seo["hashtags"]:
        seo["hashtags"].insert(0, "#Shorts")
    if "#Shorts" not in seo["title"]:
        seo["title"] = seo["title"].rstrip() + " #Shorts"

    log.info(f"Generated SEO - Title: {seo['title']}")
    return seo


def generate_search_keywords(script: str) -> list:
    """Generate search keywords for finding stock footage."""

    prompt = f"""You need to find stock video clips for a YouTube Short.

SCRIPT: {script[:300]}

Return exactly 5 search keywords for Pexels stock video website.
Each keyword must be a VISUAL thing that can be filmed.

Rules:
- 1-3 words each
- Must be something you can SEE in a video
- Good: "person thinking", "human brain", "meditation", "emotions face", "confidence walk"
- Bad: "innovation", "concept", "idea", "future"
- Make keywords SPECIFIC not generic
- Each keyword on its own line

Return ONLY 5 keywords:"""

    response = ask_ollama(prompt)
    keywords = []
    for line in response.split("\n"):
        kw = line.strip().strip("-").strip("*").strip("0123456789.").strip()
        kw = re.sub(r'^\d+[\.\)]\s*', '', kw).strip()
        # Remove quotes
        kw = kw.strip('"').strip("'")
        if kw and len(kw) > 1 and len(kw) < 30 and not kw.startswith("("):
            keywords.append(kw)

    if not keywords:
        all_keywords = [
        "shadow person", "dark silhouette", "eye contact closeup",
        "mysterious face", "person walking alone", "dark corridor",
        "thinking person", "stressed person", "crowd walking",
        "city night", "person staring", "dark room person",
        "confident person", "emotional person", "mirror reflection"
    ]
        keywords = random.sample(all_keywords, 5)

    log.info(f"Search keywords: {keywords[:5]}")
    return keywords[:5]


if __name__ == "__main__":
    print("Testing Ollama connection...")
    result = ask_ollama("Say 'AI Engine is working!' in one line.")
    print(f"Response: {result}")