"""
╔══════════════════════════════════════════════════════════════╗
║  Voice Generator - Dark Psychology Cinematic Audio          ║
║  edge-tts + FFmpeg post-processing for deep dramatic tone   ║
║  100% FREE - No API key needed                              ║
╚══════════════════════════════════════════════════════════════╝
"""

import asyncio
import subprocess
import sys
import os
from pathlib import Path

import edge_tts

from config.settings import VOICE_NAME, VOICE_RATE, VOICE_PITCH, VOICE_VOLUME, OUTPUT_DIR
from utils import get_logger

log = get_logger("voice_gen")


# ── Step 1: Generate raw voice with edge-tts ──────────────────

async def _generate_async(script: str, output_path: str):
    """Generate raw voice with dark psychology tone settings."""
    communicate = edge_tts.Communicate(
        text=script,
        voice=VOICE_NAME,
        rate=VOICE_RATE,       # slower = more dramatic
        pitch=VOICE_PITCH,     # lower = darker
        volume=VOICE_VOLUME    # louder = confident
    )
    await communicate.save(output_path)


def apply_cinematic_audio(input_path: str, output_path: str) -> bool:
    """
    Apply a "deep mystery" cinematic audio processing.
    Very atmospheric, with a strong echo and deep tone.
    """
    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-i", input_path,
        "-af",
        # 1. Heavy bass boost for a powerful, deep voice
        "equalizer=f=80:width_type=o:width=2:g=3,"
        # 2. Mid-range scoop to remove muddiness
        "equalizer=f=500:width_type=o:width=2:g=-2,"
        # 3. Presence boost for clarity
        "equalizer=f=3000:width_type=o:width=2:g=2,"
        # 4. Hard compression to make every word impactful
        "acompressor=threshold=0.06:ratio=4:attack=5:release=50:makeup=2,"
        # 5. Subtle reverb for a sense of space
        "aecho=0.8:0.7:40:0.25,"
        # 6. Normalize volume to a loud, cinematic level
        "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", "44100",
        "-ac", "2",
        "-q:a", "2", # High quality
        output_path
    ]

    try:
        result = subprocess.run(
            ffmpeg_cmd,
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode == 0:
            log.info("Cinematic audio processing applied successfully")
            return True
        else:
            log.warning(f"FFmpeg audio processing failed: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        log.error("FFmpeg audio processing timed out")
        return False
    except Exception as e:
        log.error(f"FFmpeg audio processing error: {e}")
        return False

# ── Step 3: Main function (keeps all original functions too) ──

def generate_voice(script: str, output_filename: str = "voice.mp3") -> str:
    """
    Full pipeline:
    1. Generate raw voice with edge-tts
    2. Apply cinematic FFmpeg processing
    3. Return final processed audio path

    Falls back to raw voice if FFmpeg processing fails.
    """
    raw_path    = str(OUTPUT_DIR / f"raw_{output_filename}")
    final_path  = str(OUTPUT_DIR / output_filename)

    log.info(f"Generating voice with {VOICE_NAME}...")
    log.info(f"Script length: {len(script)} chars, {len(script.split())} words")

    try:
        # Step 1 — Generate raw voice
        asyncio.run(_generate_async(script, raw_path))

        if not Path(raw_path).exists():
            log.error("Raw voice file was not created")
            return ""

        log.info("Applying cinematic audio effects...")

        # Step 2 — Apply cinematic processing
        success = apply_cinematic_audio(raw_path, final_path)

        # Cleanup raw file
        if Path(raw_path).exists():
            os.remove(raw_path)

        if success and Path(final_path).exists():
            log.info(f"Cinematic voice ready: {final_path}")
        else:
            # FFmpeg failed — raw voice was already saved as final fallback
            log.warning("Cinematic processing failed — using raw voice as fallback")
            # Re-generate directly to final path as fallback
            asyncio.run(_generate_async(script, final_path))

        # Get duration
        duration = get_audio_duration(final_path)
        if duration:
            log.info(f"Audio duration: {duration:.1f} seconds")

        return final_path

    except ImportError:
        log.error("edge-tts not installed. Run: pip install edge-tts")
        return ""
    except Exception as e:
        log.error(f"Voice generation failed: {e}")
        return ""


# ── Utility functions (kept from original) ────────────────────

def get_audio_duration(filepath: str) -> float:
    """Get audio duration using ffprobe."""
    try:
        result = subprocess.run(
            [
                "ffprobe", "-v", "quiet",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                filepath
            ],
            capture_output=True, text=True, timeout=10
        )
        return float(result.stdout.strip())
    except Exception:
        return 0.0


def list_available_voices():
    """List all available edge-tts voices."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "edge_tts", "--list-voices"],
            capture_output=True, text=True, timeout=30
        )
        print(result.stdout)
    except Exception as e:
        print(f"Error listing voices: {e}")


# ── Test runner ───────────────────────────────────────────────

if __name__ == "__main__":
    test_text = "You are being manipulated right now. And the worst part... you have no idea."
    path = generate_voice(test_text, "test_voice.mp3")
    if path:
        print(f"Voice generated: {path}")
    else:
        print("Voice generation failed. Make sure edge-tts is installed.")