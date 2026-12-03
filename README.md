# Codealpha.Project — Language Translation Tool

A lightweight web app that translates short text between languages. It is built
with Streamlit and uses Deep Translator's MyMemory service.

## Features

- Choose a source language or use automatic language detection.
- Choose a target language from the supported list.
- Translate text with MyMemory.
- Copy a translation or clear the current input and result.
- Receive helpful messages for empty input, text that is too long, connection
  problems, and temporary service limits.
- Use a responsive interface with a light background and blue-purple accents.

## Technologies

- Python
- Streamlit
- Deep Translator (`MyMemoryTranslator`)

## Requirements

- Python 3.11 or newer
- An internet connection

MyMemory accepts up to 499 characters per request in the Deep Translator
version used by this project. Translation is provided by an external service,
so availability and results may vary. Do not submit private or sensitive text.
This project does not require an API key.

## Installation

Open a terminal in the project folder.

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

If your school or organization blocks package installation, ask its IT
administrator for an approved way to install the dependencies. Do not disable
or bypass device security policies.

## Run the application

With the virtual environment activated, run:

```bash
streamlit run app.py
```

Open the local address printed in the terminal (usually
`http://localhost:8501`) in your browser.

## Screenshots

No screenshots are included yet. To add one, save a screenshot of the running
app as `screenshots/app.png`, then add this Markdown here:

```markdown
![Language Translation Tool](screenshots/app.png)
```
##Live Link
To access the live prototype:
https://codealpha-language-translation-tool-project.streamlit.app/
