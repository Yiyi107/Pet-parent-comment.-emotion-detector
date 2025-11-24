import streamlit as st
import spacy
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob

nlp = spacy.load("en_core_web_sm")
analyzer = SentimentIntensityAnalyzer()

def analyze_text_spacy(text):
    doc = nlp(text)
    nouns = [chunk.text for chunk in doc.noun_chunks]
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    return nouns, entities

def sentiment_vader(text):
    return analyzer.polarity_scores(text)

def sentiment_textblob(text):
    blob = TextBlob(text)
    return blob.sentiment.polarity, blob.sentiment.subjectivity

st.title("Pet Post Emotion & Entity Analyzer")
text = st.text_area("Paste a pet-related post (e.g., 'My dog...')", height=150)

if st.button("Analyze"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        nouns, entities = analyze_text_spacy(text)
        vader = sentiment_vader(text)
        tb_polarity, tb_subjectivity = sentiment_textblob(text)

        st.subheader("Sentiment (VADER)")
        st.write(vader)
        st.subheader("Sentiment (TextBlob)")
        st.write({"polarity": tb_polarity, "subjectivity": tb_subjectivity})

        st.subheader("Noun chunks (possible topics)")
        st.write(nouns)

        st.subheader("Named Entities")
        st.write(entities)

