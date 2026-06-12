# deepgram-transcriber

![Python](https://img.shields.io/badge/python-3.13%2B-blue?logo=python&logoColor=white)
![Deepgram SDK](https://img.shields.io/badge/deepgram--sdk-7.3.1%2B-black?logo=deepgram&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

A minimal CLI tool that transcribes `.wav` audio files to text using the [Deepgram](https://deepgram.com) Nova-3 model. Output is saved as a `.txt` file alongside the input audio.

---

## Features

- Transcribes local `.wav` files via Deepgram's pre-recorded audio API
- Outputs a `.txt` file next to the source audio file
- Smart formatting, punctuation, and paragraph detection enabled by default
- Language set to **Persian (`fa`)** — change via the `language` parameter in `main.py`

---

## Requirements

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) (recommended) or pip
- A [Deepgram API key](https://console.deepgram.com/)

---

## Setup

**1. Clone the repo**

```bash
git clone https://github.com/your-username/deepgram-transcriber.git
cd deepgram-transcriber
```

**2. Install dependencies**

```bash
uv sync
```

Or with pip:

```bash
pip install deepgram-sdk python-dotenv
```

**3. Configure your API key**

Create a `.env` file in the project root:

```env
DEEPGRAM_API_KEY=your_api_key_here
```

---

## Usage

```bash
uv run main.py path/to/audio.wav
```

Or with plain Python:

```bash
python main.py path/to/audio.wav
```

The transcription is saved to `path/to/audio.txt`.

**Example:**

```bash
uv run main.py recordings/interview.wav
# → Transcription saved to recordings/interview.txt
```

---

## Configuration

Options are set directly in `main.py` in the `transcribe_file()` call:

| Parameter | Default | Description |
|---|---|---|
| `model` | `nova-3` | Deepgram model to use |
| `language` | `fa` | BCP-47 language code (`en`, `fa`, etc.) |
| `smart_format` | `True` | Auto-formats numbers, dates, etc. |
| `punctuate` | `True` | Adds punctuation |
| `paragraphs` | `True` | Splits output into paragraphs |

---

## Project Structure

```
deepgram-transcriber/
├── main.py           # CLI entrypoint
├── pyproject.toml    # Project metadata and dependencies
├── .env              # API key (not committed)
└── .gitignore
```

---

## Notes

- Only `.wav` files are tested; other formats may work if Deepgram supports them.
- The `fa` language tag targets Modern Persian (Farsi). Swap to `en` for English or see the [Deepgram language docs](https://developers.deepgram.com/docs/language) for other codes.
- Large files are read entirely into memory before being sent to the API.
