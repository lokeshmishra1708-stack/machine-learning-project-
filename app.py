import streamlit as st
from backend.translator import Translator, load_glossary
import json


st.set_page_config(page_title="EduLingo - Multilingual Classroom", layout="wide")

st.title("EduLingo — Real-Time Multilingual Classroom Support")

with st.sidebar:
    st.header("Settings")
    mode = st.selectbox("Mode", ["demo", "hf"], index=0)
    src = st.selectbox("Source language", ["en", "es", "hi"], index=0)
    tgt = st.selectbox("Target language", ["es", "hi", "en"], index=0)
    glossary_file = st.file_uploader("Upload glossary (JSON)", type=["json"])

if glossary_file is not None:
    try:
        glossary = json.load(glossary_file)
        glossary = {k.lower(): v for k, v in glossary.items()}
    except Exception as e:
        st.error(f"Failed to read glossary: {e}")
        glossary = {}
else:
    # load sample if exists
    try:
        glossary = load_glossary("data/glossary.json")
    except Exception:
        glossary = {}

translator = Translator(mode=mode)

st.markdown("### Input")
text = st.text_area("Type or paste classroom text (teacher instructions, lecture notes)", height=200)

col1, col2 = st.columns(2)
with col1:
    st.markdown("#### Source")
    st.write(src)
with col2:
    st.markdown("#### Target")
    st.write(tgt)

if st.button("Translate"):
    try:
        out = translator.translate(text, src, tgt, glossary=glossary)
        st.markdown("### Translation")
        st.success(out)
    except Exception as e:
        st.error(f"Translation failed: {e}")

st.markdown("---")
st.markdown("#### Glossary (preview)")
st.write(glossary)

st.markdown("---")
st.markdown("#### Feedback")
fb = st.text_input("If translation is incorrect, provide correction here")
if st.button("Submit feedback"):
    if fb.strip():
        # append to a simple file for demo
        with open("data/feedback.txt", "a", encoding="utf-8") as f:
            f.write(f"SRC={src} TGT={tgt} INPUT={text} FEEDBACK={fb}\n")
        st.success("Thanks — feedback recorded.")
    else:
        st.info("No feedback entered.")
