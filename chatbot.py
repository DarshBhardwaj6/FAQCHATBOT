import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from preprocess import preprocess_text


class SmartFAQBot:

    def __init__(self, excel_file):

        self.df = pd.read_excel(excel_file)

        self.df["Processed"] = self.df["Question"].apply(preprocess_text)

        self.vectorizer = TfidfVectorizer()

        self.question_vectors = self.vectorizer.fit_transform(
            self.df["Processed"]
        )

    def get_response(self, user_question):

        processed = preprocess_text(user_question)

        vector = self.vectorizer.transform([processed])

        similarities = cosine_similarity(
            vector,
            self.question_vectors
        )

        best_index = similarities.argmax()

        confidence = similarities[0][best_index]

        if confidence < 0.35:
            return (
                "❌ Sorry, I couldn't find a relevant answer.\n\n"
                "Please try asking your question differently.",
                confidence,
            )

        answer = self.df.iloc[best_index]["Answer"]

        return answer, confidence