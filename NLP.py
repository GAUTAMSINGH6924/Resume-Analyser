import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


# Initialize once (important)
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()


def tokenize_text(text):
    return word_tokenize(text)


def remove_stopwords(tokens):
    return [word for word in tokens if word not in stop_words]


def lemmatize_tokens(tokens):
    return [lemmatizer.lemmatize(word) for word in tokens]


def process_text(text):
    tokens = tokenize_text(text)
    tokens = remove_stopwords(tokens)
    tokens = lemmatize_tokens(tokens)
    return tokens
