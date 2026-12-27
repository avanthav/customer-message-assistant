# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A Streamlit app for a Sri Lankan finance company. It sends a Sinhala or English customer message to the Gemini API, which returns a category, an urgency and a drafted reply in the same language. It is deployed on Streamlit Community Cloud. All sample messages are made up.

## Commands

Setup (Windows): `python -m venv venv`, `venv\Scripts\activate`, `pip install -r requirements.txt`, then create `.env` containing `GEMINI_API_KEY=...`.

```
streamlit run app.py      # web app
python ai_analyser.py     # analyse one hardcoded message (quickest check of a prompt change)
python run_eval.py        # full eval; overwrites results.csv
python test_gemini.py     # API key/connection check
python analyse.py         # print stats about customer_messages.csv
```

Run everything from the repo root, because CSV paths are relative. There is no linter or test suite: `test_gemini.py` is a plain script that makes a live API call when imported, so don't run `pytest` here.

`run_eval.py` sleeps 13s after every message and 20s after each failed attempt to stay within the Gemini free tier, so it takes at least 4 minutes for the 20 sample messages. Run it in the background and keep the sleeps.

## Architecture

`analyse_message()` in `ai_analyser.py` is the core. It holds the prompt, and both `app.py` (live analysis) and `run_eval.py` (batch) call it. It does no validation or retrying: it returns the parsed JSON and lets errors propagate. `run_eval.py` adds retries, while `app.py` just shows the error.

The data flow behind the dashboard is offline:

`customer_messages.csv` (labelled input) → `run_eval.py` → `results.csv` (committed) → dashboard in `app.py`

- The dashboard never calls the AI. Prompt or model changes don't show up there until `run_eval.py` is rerun and `results.csv` is committed.
- Messages that fail all retries are left out of `results.csv`, so accuracy covers only the messages that succeeded. Check the row count against `customer_messages.csv` before quoting a figure. The README's accuracy figure is written by hand.

## Things to keep in sync

- **Categories:** `CATEGORIES` in `ai_analyser.py`, the `expected_category` labels in `customer_messages.csv`, and the README table.
- **JSON keys** (`category`, `urgency`, `reply`): the prompt, `app.py` and `run_eval.py`.
- **Model name:** hardcoded in both `ai_analyser.py` and `test_gemini.py`.

The prompt has a security guardrail: replies must never ask customers for passwords, PINs, NIC numbers or account numbers, and urgent issues go to the hotline or a branch. Preserve it when editing the prompt. The eval measures category accuracy only, so check the replies by hand.

`results.csv` is written as `utf-8-sig` so that Excel displays the Sinhala text correctly; keep that encoding.
