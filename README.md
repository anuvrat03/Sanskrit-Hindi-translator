# Sanskrit Shloka Analyzer

A simple GitHub + Python + OpenRouter workflow to convert Sanskrit shlokas or hymns into IAST transliteration, generate a Hindi translation, and look up a best-effort source citation.

## Repository Files

- `shloka_analyzer.py` — Reads the Sanskrit text from `SHLOKA_TEXT`, generates IAST transliteration using `indic-transliteration`, and queries OpenRouter for the Hindi meaning and source citation.
- `requirements.txt` — Lists the required Python packages (`indic-transliteration` and `requests`).
- `.github/workflows/analyze.yml` — GitHub Actions workflow that runs the script on demand (`workflow_dispatch`).

## Setup on GitHub

1. Add your OpenRouter API key under **Settings → Secrets and variables → Actions → New repository secret** with the name `OPENROUTER_API_KEY`.
   - Never paste or commit API keys directly into code files.
2. Ensure `requirements.txt`, `shloka_analyzer.py`, and `.github/workflows/analyze.yml` are committed to the repository.

## How to Run and Check Results

1. Open **shloka_analyzer.py**, tap **Edit**, update the Sanskrit text inside `SHLOKA_TEXT = """ ... """`, and commit changes.
2. Open the **Actions** tab → select **Analyze Sanskrit Shlokas** → tap **Run workflow**.
3. Open the completed run → select **analyze** → expand **Run shloka script** to view the original text, IAST transliteration, Hindi translation, and source citation.

## Citation Note

AI-generated chapter (*adhyaya*) and verse numbers are best-effort leads. Verse numbering and readings can vary across manuscripts, editions, and Puranas, so verify exact citations against a primary edition or reference text.
