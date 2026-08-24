"""
test_whisper.py

Standalone sanity check for the local Whisper installation.

Purpose:
    Confirms that whisper, ffmpeg, and torch are all correctly installed
    and able to transcribe a short audio file, before any application
    code (transcriber.py) is written on Day 2.

Usage:
    python scripts/test_whisper.py path/to/audio_file.mp3

    If you don't have a sample audio file handy, record a 5-10 second
    voice memo on your phone and copy it over, or use any short mp3/wav
    you already have.
"""

import sys
import time
from pathlib import Path

import whisper

# Constants
DEFAULT_MODEL_SIZE = "base"
SUPPORTED_TEST_EXTENSIONS = (".mp3", ".wav", ".m4a", ".ogg", ".flac")


def verify_audio_file(audio_path: Path) -> None:
    """
    Verify that the given path exists and has a supported audio extension.

    Args:
        audio_path: Path to the audio file to check.

    Returns:
        None.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file extension is not a supported audio type.
    """
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    if audio_path.suffix.lower() not in SUPPORTED_TEST_EXTENSIONS:
        raise ValueError(
            f"Unsupported file extension '{audio_path.suffix}'. "
            f"Expected one of: {SUPPORTED_TEST_EXTENSIONS}"
        )


def run_transcription_test(audio_path: Path, model_size: str = DEFAULT_MODEL_SIZE) -> str:
    """
    Load a Whisper model and transcribe the given audio file, printing
    timing information so you can judge whether performance is acceptable
    on this machine.

    Args:
        audio_path: Path to the audio file to transcribe.
        model_size: Whisper model size to load (tiny, base, small, medium, large).

    Returns:
        The transcribed text.

    Raises:
        RuntimeError: If model loading or transcription fails for any reason.
    """
    try:
        print(f"Loading Whisper model '{model_size}' (this downloads on first run)...")
        load_start_time = time.time()
        model = whisper.load_model(model_size)
        load_duration_seconds = time.time() - load_start_time
        print(f"Model loaded in {load_duration_seconds:.1f}s")

        print(f"Transcribing '{audio_path.name}'...")
        transcription_start_time = time.time()
        result = model.transcribe(str(audio_path))
        transcription_duration_seconds = time.time() - transcription_start_time
        print(f"Transcription completed in {transcription_duration_seconds:.1f}s")

        return result["text"].strip()

    except Exception as error:
        raise RuntimeError(f"Whisper transcription failed: {error}") from error


def main() -> None:
    """
    Entry point: parse the command-line argument, validate the file,
    run the transcription test, and print the result.

    Args:
        None.

    Returns:
        None.
    """
    if len(sys.argv) != 2:
        print("Usage: python scripts/test_whisper.py path/to/audio_file.mp3")
        sys.exit(1)

    audio_path = Path(sys.argv[1])

    try:
        verify_audio_file(audio_path)
        transcribed_text = run_transcription_test(audio_path)

        print("\n--- TRANSCRIPT ---")
        print(transcribed_text)
        print("------------------")
        print("\nSuccess: Whisper is correctly installed and working.")

    except (FileNotFoundError, ValueError) as validation_error:
        print(f"Input error: {validation_error}")
        sys.exit(1)
    except RuntimeError as transcription_error:
        print(f"Transcription error: {transcription_error}")
        sys.exit(1)


if __name__ == "__main__":
    main()