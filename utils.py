import pandas as pd


def load_questions(file):

    df = pd.read_excel(file)

    return df["Question"].tolist()


def confidence_percentage(score):

    return round(score * 100, 2)