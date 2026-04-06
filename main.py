import nltk
import re
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

text = """Hello! My name is Kieu, I am 21 years old. I love learning AI & NLP.
Contact me at kieu123@gmail.com. I enjoy coding, reading books, and traveling.
Skills: Python, data-analysis, teamwork. Life motto: "Work hard & stay kind!" #FutureDev2026"""

print("Input:", text)

tokens = word_tokenize(text)
print("Tokens:", tokens)

lower = [w.lower() for w in tokens]
print("Lower:", lower)

stop_words = set(stopwords.words('english'))
filtered = [w for w in lower if w not in stop_words]
print("No stopwords:", filtered)

no_punct = [w for w in filtered if w not in string.punctuation]
print("No punctuation:", no_punct)

stemmer = PorterStemmer()
stemmed = [stemmer.stem(w) for w in no_punct]
print("Stem:", stemmed)

lemmatizer = WordNetLemmatizer()
lemma = [lemmatizer.lemmatize(w) for w in no_punct]
print("Lemma:", lemma)

normalized = " ".join(lemma)
print("Normalized:", normalized)

name = re.findall(r"My name is (\w+)", text)
age = re.findall(r"I am (\d+)", text)
email = re.findall(r'[\w\.-]+@[\w\.-]+', text)

print("Name:", name)
print("Age:", age)
print("Email:", email)