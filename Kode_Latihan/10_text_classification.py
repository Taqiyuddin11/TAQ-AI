"""TF-IDF sentiment toy example; split precedes vocabulary fitting."""
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

texts = [
    "film ini sangat bagus", "aktingnya hebat dan menarik", "saya suka ceritanya",
    "film ini membosankan", "ceritanya buruk sekali", "saya tidak suka film ini",
    "pemerannya bagus", "alur ceritanya menarik", "saya kecewa dengan film ini",
    "filmnya sangat menghibur", "aktingnya buruk", "cerita membosankan",
]
labels = [1, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 0]
train_x, test_x, train_y, test_y = train_test_split(
    texts, labels, test_size=0.25, random_state=7, stratify=labels
)
model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), LogisticRegression())
model.fit(train_x, train_y)
print(classification_report(test_y, model.predict(test_x), zero_division=0))
