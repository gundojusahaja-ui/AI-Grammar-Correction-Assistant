# AI Grammar Correction Assistant

A beginner-friendly Python project that uses a Gemini large language model (LLM) and Retrieval-Augmented Generation (RAG) to correct English grammar.

## Features

- Grammar, spelling, punctuation, and sentence-structure corrections
- Simple explanations of important changes
- A more polished version when useful
- Semantic retrieval of relevant grammar rules
- Streamlit web interface

## Technologies

- Python
- Streamlit
- Google Gemini (`google-genai`)
- Sentence Transformers (`all-MiniLM-L6-v2`)
- NumPy and cosine similarity
- RAG

## Setup in VS Code (Windows PowerShell)

1. Extract this ZIP file.
2. Open the extracted `AI_Grammar_Correction_Assistant` folder in VS Code.
3. Open the terminal and create a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

4. Install the dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Copy `.env.example` to `.env` and add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_actual_api_key
   ```

   Get a key from https://aistudio.google.com/apikey. Keep `.env` private and do not upload it to GitHub.

6. Run the application:

   ```powershell
   streamlit run app.py
   ```

7. Open the local URL shown in the terminal, usually http://localhost:8501.

## How RAG works here

1. The project loads grammar rules from `grammar_rules.txt`.
2. Sentence Transformers converts each rule into an embedding.
3. The user's text is converted into an embedding.
4. Cosine similarity selects the three most relevant rules.
5. The selected rules and user's text are sent to Gemini.
6. Gemini returns the corrected text and explanations.

The first run downloads the Sentence Transformers embedding model, so it may take a few minutes and requires an internet connection. Gemini API access also requires an internet connection and may be subject to account limits or charges.

## Troubleshooting

- **API key not found:** Check that the file is named `.env` (not `.env.txt`) and that `GEMINI_API_KEY` is set.
- **PowerShell blocks activation:** Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate the environment again.
- **Model not available:** Change `gemini-2.5-flash` in `app.py` to a text-generation model currently available to your Gemini API key.
- **Package installation errors:** Upgrade pip with `python -m pip install --upgrade pip`, then retry the requirements installation.
