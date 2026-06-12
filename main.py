import sys
import os
from pathlib import Path
from deepgram import DeepgramClient
from dotenv import load_dotenv

load_dotenv()
DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")


def transcribe(wav_path: str) -> None:
    input_path = Path(wav_path)
    if not input_path.exists():
        print(f"Error: file not found: {wav_path}", file=sys.stderr)
        sys.exit(1)

    output_path = input_path.with_suffix(".txt")

    client = DeepgramClient(api_key=DEEPGRAM_API_KEY)

    audio_bytes = input_path.read_bytes()

    print(f"Transcribing {input_path.name} ...")
    response = client.listen.v1.media.transcribe_file(
        request=audio_bytes,
        model="nova-3",
        language="fa",
        smart_format=True,
        punctuate=True,
        paragraphs=True,
    )

    paragraphs_obj = (
        response.results.channels[0]
        .alternatives[0]
        .paragraphs
    )
    # paragraphs_obj.transcript is the full formatted text when paragraphs=True
    transcript = paragraphs_obj.transcript if paragraphs_obj else (
        response.results.channels[0].alternatives[0].transcript
    )

    output_path.write_text(transcript, encoding="utf-8")
    print(f"Transcription saved to {output_path}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <audio.wav>", file=sys.stderr)
        sys.exit(1)
    transcribe(sys.argv[1])
