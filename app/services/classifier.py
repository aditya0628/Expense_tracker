from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

# Clean, explicit list of descriptions and categories
descriptions = [
    "Truffles",
    "Bus ticket",
    "Movie night",
    "Grocery shopping",
    "Electricity bill",
    "Dinner at restaurant",
    "Monthly rent",
    "Gym membership",
    "Tea with friends"
]

categories = [
    "Food",
    "Transport",
    "Entertainment",
    "Food",
    "Utilities",
    "Food",
    "Housing",
    "Health",
    "Food"
]

def train_and_save_model():
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(descriptions)

    model = LogisticRegression()

    # Ensure categories is a list
    y = list(categories)

    model.fit(X, y)

    with open('classifier.pkl', 'wb') as f:
        pickle.dump((vectorizer, model), f)

def classify_expense(description):
    with open('classifier.pkl', 'rb') as f:
        vectorizer, model = pickle.load(f)

    X = vectorizer.transform([description])
    predicted_category = model.predict(X)[0]

    return predicted_category
