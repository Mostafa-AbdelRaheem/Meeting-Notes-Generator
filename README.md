# Meeting Notes Generator

Transcribes meeting audio locally with Whisper, then uses Groq (LLaMA 3) to
generate a summary, action items, and a follow-up email draft — all in a
Gradio UI backed by a FastAPI server.

> Build progress: **Day 1 of 7** — project setup + Whisper verification.
> Backend and frontend code lands on Days 2–7.

## Project Structure

```
meeting-notes-generator/
│
├── backend/
│   ├── main.py           # FastAPI app and routes        (Day 4)
│   ├── transcriber.py    # Whisper transcription logic    (Day 2)
│   ├── llm.py            # All Groq/LLM functions          (Day 3)
│   ├── prompts.py        # LLM prompt constants            (Day 3)
│   └── models.py         # Pydantic models                 (Day 4)
│
├── frontend/
│   └── app.py            # Gradio UI                        (Day 5)
│
├── scripts/
│   └── test_whisper.py   # Standalone Whisper sanity check  (Day 1)
│
├── .env                  # API keys (you create this, never commit it)
├── .env.example          # Template showing which keys are needed
├── .gitignore
├── requirements.txt
└── README.md
```

## Day 1 Setup (Linux + conda)

### 1. Install ffmpeg (OS-level dependency, not pip-installable)

Whisper shells out to `ffmpeg` to decode audio. It is **not** included in
`requirements.txt` because it isn't a Python package.

```bash
sudo apt update && sudo apt install -y ffmpeg
ffmpeg -version   # confirm it installed
```

### 2. Create the conda environment

```bash
conda create -n meeting-notes python=3.10 -y
conda activate meeting-notes
```

### 3. Install Python dependencies

```bash
cd meeting-notes-generator
pip install -r requirements.txt
```

This pulls in PyTorch (~2GB) and the `openai-whisper` package. First install
may take a few minutes.

### 4. Configure your API key

```bash
cp .env.example .env
```

Open `.env` and paste in your Groq API key (get one free at
https://console.groq.com/keys if needed):

```
GROQ_API_KEY=gsk_your_actual_key_here
```

### 5. Verify Whisper works

Grab any short mp3/wav/m4a (a 5–10 second voice memo is plenty) and run:

```bash
python scripts/test_whisper.py path/to/your_audio_file.mp3
```

Expected output:

```
Loading Whisper model 'base' (this downloads on first run)...
Model loaded in X.Xs
Transcribing 'your_audio_file.mp3'...
Transcription completed in X.Xs

--- TRANSCRIPT ---
<your spoken words here>
------------------

Success: Whisper is correctly installed and working.
```

The **first** run will download the `base` model (~140MB) from OpenAI's
servers — this is a one-time cost, cached afterward at `~/.cache/whisper/`.

**If this step fails**, fix it before moving to Day 2 — the most common
causes are a missing `ffmpeg` install or a PyTorch/CUDA mismatch. Don't
proceed until `test_whisper.py` prints "Success."

## Roadmap

- [x] Day 1 — Project setup, environment, Whisper verification
- [ ] Day 2 — `transcriber.py`: full Whisper integration, async, cleanup
- [ ] Day 3 — `llm.py` + `prompts.py`: parallel Groq calls
- [ ] Day 4 — `models.py` + `main.py`: FastAPI backend
- [ ] Day 5 — `frontend/app.py`: Gradio UI
- [ ] Day 6 — Integration testing, edge cases
- [ ] Day 7 — Bonus: PDF export

## Demo

_Screenshot placeholder — added once the UI is built (Day 5)._