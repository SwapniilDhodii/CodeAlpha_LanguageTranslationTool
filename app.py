import html

from deep_translator import MyMemoryTranslator
from deep_translator.exceptions import (
    BaseError,
    RequestError,
    TooManyRequests,
)
from requests.exceptions import RequestException
import streamlit as st
import streamlit.components.v1 as components


MAX_INPUT_CHARACTERS = 5000
MAX_TRANSLATION_CHARACTERS = 499

LANGUAGES = {
    "Arabic": "ar-SA",
    "Bengali": "bn-IN",
    "Chinese (Simplified)": "zh-CN",
    "Dutch": "nl-NL",
    "English": "en-GB",
    "French": "fr-FR",
    "German": "de-DE",
    "Hindi": "hi-IN",
    "Indonesian": "id-ID",
    "Italian": "it-IT",
    "Japanese": "ja-JP",
    "Korean": "ko-KR",
    "Polish": "pl-PL",
    "Portuguese": "pt-PT",
    "Russian": "ru-RU",
    "Spanish": "es-ES",
    "Thai": "th-TH",
    "Turkish": "tr-TR",
    "Ukrainian": "uk-UA",
    "Urdu": "ur-PK",
    "Vietnamese": "vi-VN",
}


def clear_translation() -> None:
    st.session_state["input_text"] = ""
    st.session_state["translated_text"] = ""


def show_copy_button(translated_text: str) -> None:
    safe_text = html.escape(translated_text, quote=True)
    components.html(
        f"""
        <textarea id="translation-text" hidden>{safe_text}</textarea>
        <button id="copy-button" type="button">Copy Translation</button>
        <span id="copy-status" role="status" aria-live="polite"></span>
        <style>
            body {{
                margin: 0;
                font-family: Arial, sans-serif;
            }}
            #copy-button {{
                width: 100%;
                min-height: 42px;
                border: 1px solid #d5d9f2;
                border-radius: 10px;
                background: #f5f4ff;
                color: #5146a5;
                font-size: 14px;
                font-weight: 600;
                cursor: pointer;
            }}
            #copy-button:hover {{
                background: #ebe9ff;
            }}
            #copy-status {{
                display: block;
                padding-top: 3px;
                color: #26734d;
                font-size: 12px;
                text-align: center;
            }}
        </style>
        <script>
            const copyButton = document.getElementById("copy-button");
            const translatedText = document.getElementById("translation-text").value;
            const copyStatus = document.getElementById("copy-status");

            copyButton.addEventListener("click", async () => {{
                try {{
                    await navigator.clipboard.writeText(translatedText);
                    copyStatus.textContent = "Copied!";
                }} catch (error) {{
                    const fallback = document.createElement("textarea");
                    fallback.value = translatedText;
                    fallback.style.position = "fixed";
                    fallback.style.opacity = "0";
                    document.body.appendChild(fallback);
                    fallback.select();
                    const copied = document.execCommand("copy");
                    fallback.remove();
                    copyStatus.textContent = copied
                        ? "Copied!"
                        : "Copy was blocked by the browser. Select and copy the text above.";
                }}
            }});
        </script>
        """,
        height=72,
    )


st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌐",
    layout="centered",
)

st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(145deg, #f7f9ff 0%, #f5f3ff 100%);
        }
        .block-container {
            max-width: 900px;
            padding-top: 2.5rem;
            padding-bottom: 3rem;
        }
        .eyebrow {
            color: #6254c7;
            font-size: 0.8rem;
            font-weight: 700;
            letter-spacing: 0.12em;
        }
        h1 {
            color: #20264a;
            letter-spacing: -0.04em;
        }
        [data-testid="stTextArea"] textarea {
            border-radius: 12px;
        }
        div.stButton > button[kind="primary"] {
            border: 0;
            border-radius: 10px;
            background: linear-gradient(100deg, #4f6df5, #7956d8);
            color: white;
            font-weight: 650;
            min-height: 42px;
        }
        div.stButton > button[kind="primary"]:hover {
            border: 0;
            filter: brightness(1.05);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="eyebrow">Codealpha.Project</div>', unsafe_allow_html=True)
st.title("Language Translation Tool")
st.write("Translate a message into another language in just a few clicks.")

source_column, target_column = st.columns(2)
with source_column:
    source_language = st.selectbox(
        "Translate from",
        ["Auto-detect", *LANGUAGES.keys()],
        index=0,
    )
with target_column:
    target_language = st.selectbox(
        "Translate to",
        list(LANGUAGES.keys()),
        index=list(LANGUAGES).index("Spanish"),
    )

st.text_area(
    "Text to translate",
    key="input_text",
    height=180,
    max_chars=MAX_INPUT_CHARACTERS,
    placeholder="Type or paste your text here...",
    help=f"Up to {MAX_INPUT_CHARACTERS:,} characters.",
)

translate_column, copy_column, clear_column = st.columns([2, 2, 1])
with translate_column:
    translate_clicked = st.button(
        "Translate",
        type="primary",
        use_container_width=True,
    )

if translate_clicked:
    text_to_translate = st.session_state["input_text"].strip()
    st.session_state["translated_text"] = ""

    if not text_to_translate:
        st.warning("Enter some text before you translate.")
    elif len(text_to_translate) > MAX_INPUT_CHARACTERS:
        st.error(f"Please keep your text under {MAX_INPUT_CHARACTERS:,} characters.")
    elif len(text_to_translate) > MAX_TRANSLATION_CHARACTERS:
        st.error(
            "MyMemory can translate up to 499 characters at a time. "
            "Please shorten your text and try again."
        )
    else:
        source_code = (
            "auto" if source_language == "Auto-detect" else LANGUAGES[source_language]
        )
        target_code = LANGUAGES[target_language]

        try:
            with st.spinner("Translating your text..."):
                translated_text = MyMemoryTranslator(
                    source=source_code,
                    target=target_code,
                ).translate(text_to_translate)
            if not translated_text:
                st.error(
                    "MyMemory did not return a translation. Please check the text "
                    "and try again later."
                )
            else:
                st.session_state["translated_text"] = translated_text
        except TooManyRequests:
            st.error(
                "MyMemory is temporarily limiting requests. Please wait a few "
                "minutes before trying again."
            )
        except RequestException:
            st.error(
                "Could not connect to MyMemory. Check your internet connection "
                "and try again."
            )
        except (RequestError, BaseError) as error:
            st.error(f"MyMemory could not translate this text: {error}")

with copy_column:
    if st.session_state.get("translated_text"):
        show_copy_button(st.session_state["translated_text"])
    else:
        st.button(
            "Copy Translation",
            disabled=True,
            use_container_width=True,
            help="Translate some text first.",
        )
with clear_column:
    st.button(
        "Clear",
        on_click=clear_translation,
        use_container_width=True,
    )

if st.session_state.get("translated_text"):
    st.divider()
    st.subheader("Your translation")
    st.text_area(
        "Translated text",
        value=st.session_state["translated_text"],
        height=180,
        disabled=True,
        label_visibility="collapsed",
    )
    st.caption(f"{source_language}  →  {target_language}")

st.caption("Translations are provided by MyMemory through Deep Translator.")
