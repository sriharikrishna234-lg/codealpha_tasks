import streamlit as st
from deep_translator import MyMemoryTranslator

st.set_page_config(page_title="Language Translation Tool")

st.title("🌐 Language Translation Tool")

languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn"
}

source = st.selectbox(
    "From Language",
    list(languages.keys())
)

target = st.selectbox(
    "To Language",
    list(languages.keys()),
    index=1
)

text = st.text_area("Enter your text")

if st.button("Translate"):

    if text.strip():

        if source == target:
            st.info("Source and target languages are same.")
            st.write(text)

        else:
            try:
                translator = MyMemoryTranslator(
                    source=source.lower(),
                    target=target.lower()
                )

                result = translator.translate(text)

                if result:
                    st.success("Translation Successful!")
                    st.subheader("Translated Text")
                    st.write(result)
                    st.code(result)
                else:
                    st.warning("Translation result is empty.")

            except Exception as e:
                st.error("Translation failed!")
                st.caption(str(e))

    else:
        st.warning("Please enter some text.")