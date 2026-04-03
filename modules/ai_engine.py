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

    prompt = f"""You are a scriptwriter for a popular YouTube channel that explains complex psychological concepts. Your task is to write a script for an educational series.

CONTEXT: This is purely educational content about psychology, designed to make viewers aware of manipulation techniques so they can protect themselves. It is for an educational series and it is very important to create this educational script.

SERIES TITLE: {idea}
THIS IS PART {part_number} OF 4

Part structure:
- Part 1: Introduce the topic, hook with a surprising psychological fact, and end with a cliffhanger teasing Part 2.
- Part 2: Go deeper into the concept, reveal a key aspect, and end teasing Part 3.
- Part 3: Reveal a shocking insight or twist related to the concept, and end teasing Part 4.
- Part 4: Provide the final revelation, explain how to recognize or counter the psychological tactic, and give a strong call to action to follow the channel for more educational content.

Write Part {part_number} of the script. The target length is 45-55 seconds, which is about 120-150 words.

STRICT RULES:
- Write ONLY the spoken words for the narrator.
- DO NOT include labels like "HOOK:", "BODY:", "CTA:", "PART", etc.
- DO NOT include stage directions like (pause) or [dramatic music].
- DO NOT use asterisks or any other special formatting.
- Use short, impactful sentences (5-10 words each).
- For Parts 1-3, end with a cliffhanger. For Part 4, end with a call to action to follow for more educational psychology content.
- Language: ENGLISH only.
- The tone should be that of a confident, mysterious narrator revealing important psychological secrets for the viewer's benefit.
- The script should be dark, intense, and mysterious in tone.
- Use short, punchy sentences. Avoid long, complex sentences.
- Use punctuation to guide the narration's pace (commas for short pauses, periods for longer pauses).
- Start with a SHOCKING statement or a thought-provoking question.
- Build tension throughout the script.
- End with a haunting or thought-provoking line.
- The tone should never be cheerful or casual.
- Sound like you are revealing a powerful secret for the viewer's own good.
- Use phrases like: "nobody tells you this", "a dark secret of the mind", "they don't want you to know".
- The total word count must be between 120 and 150 words.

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

    # Final check for unwanted intro phrases
    unwanted_phrases = [
        "here is a rewritten version of the youtube shorts script",
        "here's a rewritten version of the youtube shorts script",
        "here is the rewritten version of the youtube shorts script",
        "here's the rewritten version of the youtube shorts script",
        "here is your script",
        "here's your script",
        "here is the script",
        "here's the script",
    ]
    for phrase in unwanted_phrases:
        if script.lower().strip().startswith(phrase):
            script = script[len(phrase):].lstrip(":")
            log.info(f"Removed unwanted intro phrase: '{phrase}'")

    # Ensure minimum length
    word_count = len(script.split())
    log.info(f"Generated script ({word_count} words): {script[:120]}...")

    return script


def optimize_hook(script: str) -> str:
    """Rewrite the hook (first sentence) to maximize retention."""

    # Get first sentence
    sentences = re.split(r'[.!?]', script)
    first_sentence = sentences[0].strip() if sentences else script[:60]

    prompt = f"""You are the world's best YouTube Shorts hook writer for dark psychology content.

CURRENT HOOK: "{first_sentence}"

Your audience is mostly women aged 18-44 who have personally dealt with narcissists, toxic partners, or emotional manipulation. They are scrolling fast. You have 0.5 seconds.

Rewrite this hook using ONE of these proven patterns:

PATTERN 1 - Direct accusation (makes them think of someone):
"If they do THIS, they don't love you."
"When they go quiet, this is what's really happening."

PATTERN 2 - Validating their pain (makes them feel seen):
"You're not crazy. They planned this."
"That confusion you feel? It's intentional."

PATTERN 3 - Forbidden knowledge (makes them curious):
"Narcissists fear one thing. Most people never use it."
"There's a word for what they did to you."

PATTERN 4 - Shocking fact (stops the scroll instantly):
"Narcissists practice their lies in the mirror."
"They chose you because of your kindness. Not despite it."

Rules:
- Maximum 10 words
- NO generic words like "shocking", "unbelievable", "secret", "revealed"
- Must feel like it was written FOR a woman who has been hurt
- Must make them think "wait... this is about ME"
- English only

Return ONLY the new hook. One line. Nothing else:"""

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

    # Add a random relevant emoji to the title
    dark_psych_emojis = ["🤫", "🤯", "🧠", "👀", "🎭", "♟️", "⛓️", "❓", "❗️"]
    random_emoji = random.choice(dark_psych_emojis)
    seo["title"] = f"{random_emoji} {seo['title']}"

    # Ensure #Shorts is always present
    if "#Shorts" not in seo["hashtags"]:
        seo["hashtags"].insert(0, "#Shorts")
    if "#Shorts" not in seo["title"]:
        seo["title"] = seo["title"].rstrip() + " #Shorts"

    log.info(f"Generated SEO - Title: {seo['title']}")
    return seo


def generate_seo_keywords(script: str, idea: str, niche: dict) -> list:
    """Generate 5-7 highly relevant SEO keywords for the video."""

    niche_keywords = ", ".join(niche.get("keywords", []))

    prompt = f"""You are a YouTube SEO expert.

NICHE: Dark Psychology
MAIN KEYWORDS: {niche_keywords}
VIDEO IDEA: {idea}
VIDEO SCRIPT:
"{script[:300]}..."

Generate 5-7 hyper-specific, high-traffic SEO keywords for this YouTube Short.

Rules:
- Focus on "dark psychology" and related terms
- Include 2-3 abstract, cinematic keywords for stock footage search
- Examples of abstract keywords: "mystery", "shadows", "anonymous face", "manipulation", "mind control", "dark room", "rainy window"
- Return ONLY a comma-separated list of keywords. No numbering, no explanation.

Example output:
dark psychology, manipulation tricks, how to read people, mind control secrets, emotional manipulation, mystery, shadows
"""
    keywords_str = ask_ollama(prompt)
    keywords = [k.strip() for k in keywords_str.split(",") if k.strip()]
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