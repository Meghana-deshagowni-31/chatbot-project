import json
import random
import nltk
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')


lemmatizer = WordNetLemmatizer()

# Load intents
with open("intents.json") as file:
    data = json.load(file)

sentences = []
labels = []
responses = {}

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        sentences.append(pattern)
        labels.append(intent["tag"])
    responses[intent["tag"]] = intent["responses"]

# Text preprocessing
def preprocess(sentence):
    tokens = nltk.word_tokenize(sentence)
    tokens = [lemmatizer.lemmatize(word.lower()) for word in tokens]
    return " ".join(tokens)

sentences = [preprocess(sentence) for sentence in sentences]

# Train model
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(sentences)

model = LogisticRegression()
model.fit(X, labels)

# Chat function
def chatbot_response(user_input):
    user_input = preprocess(user_input)
    input_vector = vectorizer.transform([user_input])
    tag = model.predict(input_vector)[0]
    return random.choice(responses[tag])
