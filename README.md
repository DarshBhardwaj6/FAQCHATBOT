# SmartFAQ AI Chatbot

## 📌 Project Overview

SmartFAQ AI Chatbot is an intelligent FAQ chatbot developed using Python, Streamlit, Scikit-Learn and NLTK. It answers user queries by finding the most relevant FAQ using Natural Language Processing (NLP) techniques.

## Features

- NLP based text preprocessing
- TF-IDF Vectorization
- Cosine Similarity Matching
- Interactive Streamlit Interface
- Confidence Score
- FAQ Dataset in Excel
- Download Chat History

## Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-Learn
- NLTK
- CSS

## Project Structure

```
FAQCHATBOT/
│
├── app.py
├── chatbot.py
├── preprocess.py
├── utils.py
├── faq_data.xlsx
├── requirements.txt
├── download_nltk.py
├── styles/
│   └── style.css
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
python download_nltk.py
streamlit run app.py
```

## Author

Darsh Bhardwaj