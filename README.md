# Week12 — Pet Text Analysis (Streamlit + spaCy + TextBlob)

This small project analyzes short pet-related text inputs to extract pet-domain keywords and estimate sentiment.  
It includes:

- A **Streamlit app** (`app/streamlit_app.py`) where users can paste text about their pet and get:
  - Tokenization, noun chunks, named entities
  - Pet-related keywords (nouns & proper nouns)
  - Sentiment (polarity & subjectivity) via TextBlob
  - Simple bar chart of top keywords

- A **Jupyter notebook** (`Week12_Text_Analysis.ipynb`) with basic exploration and notes (optional if you used a notebook).

## How to run locally (macOS / Linux / Windows)
1. Clone the repo:
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
   cd YOUR_REPO
