
import os
import re
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(
    page_title="AI Grammar Correction Assistant",
    page_icon="✍️",
    layout="centered"
)

st.title("✍️ AI Grammar Correction Assistant")
st.write("Improve your English writing using AI and RAG.")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("Gemini API key not found. Please configure your .env file.")
    st.stop()

client = genai.Client(api_key=API_KEY)


@st.cache_data
def load_grammar_rules():
    rules_path = os.path.join(
        os.path.dirname(__file__), "grammar_rules.txt"
    )

    with open(rules_path, "r", encoding="utf-8") as file:
        rules = [
            line.strip()
            for line in file
            if line.strip() and not line.lstrip().startswith("#")
        ]

    return rules


grammar_rules = load_grammar_rules()


def retrieve_rules(user_text, top_k=3):
    """Retrieve relevant grammar rules using keyword matching."""

    if not grammar_rules:
        return []

    words = set(re.findall(r"\b[a-zA-Z]+\b", user_text.lower()))

    scored_rules = []

    for rule in grammar_rules:
        rule_words = set(
            re.findall(r"\b[a-zA-Z]+\b", rule.lower())
        )

        common_words = words.intersection(rule_words)
        score = len(common_words)

        if score > 0:
            scored_rules.append((score, rule))

    scored_rules.sort(key=lambda item: item[0], reverse=True)

    results = [rule for score, rule in scored_rules[:top_k]]

    if not results:
        return grammar_rules[:top_k]

    return results


def correct_grammar(user_text):

    relevant_rules = retrieve_rules(user_text)

    rules_context = "\n".join(
        f"- {rule}" for rule in relevant_rules
    )

    prompt = f"""
You are an expert English grammar correction assistant.

Correct the user's grammar, spelling and punctuation.

Preserve the original meaning.

Use these grammar rules as reference:

{rules_context}

USER TEXT:
{user_text}

Respond using these headings:

### Corrected Text
Provide the corrected sentence.

### Explanation
Explain the corrections in simple English.

### Improved Version
Provide a more professional version if useful.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text or "No response received."


user_text = st.text_area(
    "Enter your sentence or paragraph:",
    height=180,
    placeholder="Example: She go to school yesterday."
)

if st.button("✨ Correct Grammar", type="primary",
             use_container_width=True):

    if not user_text.strip():
        st.warning("Please enter some text first.")

    else:
        try:
            with st.spinner("Checking your grammar..."):

                result = correct_grammar(user_text)

            st.success("Grammar correction completed!")

            st.subheader("Original Text")
            st.write(user_text)

            st.subheader("AI Correction")
            st.markdown(result)

            with st.expander("View Retrieved Grammar Rules (RAG)"):

                for rule in retrieve_rules(user_text):
                    st.write("- " + rule)

        except Exception as error:
            st.error(f"Something went wrong: {error}")

st.divider()

st.caption(
    "Python | Streamlit | Gemini AI | "
    "Retrieval-Augmented Generation (RAG)"
)
