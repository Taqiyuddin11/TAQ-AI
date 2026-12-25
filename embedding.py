import re
import numpy as np

# 1. Dataset latihan
corpus = [
    "python adalah bahasa pemrograman",
    "java adalah bahasa pemrograman",
    "python digunakan untuk membuat aplikasi",
    "java digunakan untuk membuat aplikasi",
    "programmer menulis kode menggunakan python",
    "programmer menulis kode menggunakan java",
    "machine learning adalah bagian dari ai",
    "deep learning adalah bagian dari ai",
    "ai digunakan untuk membuat chatbot",
    "chatbot dapat memahami bahasa manusia",
    "ai membantu manusia menyelesaikan masalah",
    "python populer untuk machine learning",
    "machine learning mempelajari data",
    "deep learning menggunakan neural network",
    "neural network merupakan model ai",
    "kucing adalah hewan",
    "anjing adalah hewan",
    "kucing dan anjing merupakan hewan peliharaan",
    "hewan membutuhkan makanan",
    "manusia membutuhkan makanan"
]


# 2. Tokenization
def tokenize(text):
    return re.findall(r"\b\w+\b", text.lower())


tokenized_corpus = [tokenize(sentence) for sentence in corpus]

# Membuat vocabulary
vocab = sorted(set(
    word
    for sentence in tokenized_corpus
    for word in sentence
))

word_to_id = {
    word: index
    for index, word in enumerate(vocab)
}

print("Jumlah vocabulary:", len(vocab))


# 3. Membuat co-occurrence matrix
vocab_size = len(vocab)
co_matrix = np.zeros((vocab_size, vocab_size))

window_size = 2

for sentence in tokenized_corpus:
    for i, word in enumerate(sentence):

        word_id = word_to_id[word]

        start = max(0, i - window_size)
        end = min(len(sentence), i + window_size + 1)

        for j in range(start, end):
            if i != j:
                context_word = sentence[j]
                context_id = word_to_id[context_word]

                co_matrix[word_id, context_id] += 1


# 4. Menghitung PPMI
total = np.sum(co_matrix)

word_counts = np.sum(co_matrix, axis=1)
context_counts = np.sum(co_matrix, axis=0)

ppmi = np.zeros_like(co_matrix)

for i in range(vocab_size):
    for j in range(vocab_size):

        if co_matrix[i, j] > 0:

            probability = co_matrix[i, j] / total

            p_word = word_counts[i] / total
            p_context = context_counts[j] / total

            pmi = np.log(
                probability / (p_word * p_context)
            )

            ppmi[i, j] = max(0, pmi)


# 5. Mengurangi dimensi dengan SVD
U, S, Vt = np.linalg.svd(ppmi, full_matrices=False)

embedding_size = min(8, vocab_size)

embeddings = (
    U[:, :embedding_size]
    * np.sqrt(S[:embedding_size])
)


# 6. Menghitung cosine similarity
def cosine_similarity(word1, word2):

    if word1 not in word_to_id or word2 not in word_to_id:
        return None

    v1 = embeddings[word_to_id[word1]]
    v2 = embeddings[word_to_id[word2]]

    denominator = np.linalg.norm(v1) * np.linalg.norm(v2)

    if denominator == 0:
        return 0.0

    return float(np.dot(v1, v2) / denominator)


# 7. Mencari kata paling mirip
def most_similar(target, top_n=5):

    if target not in word_to_id:
        print("Kata tidak ditemukan.")
        return

    target_vector = embeddings[word_to_id[target]]

    results = []

    for word in vocab:

        if word == target:
            continue

        vector = embeddings[word_to_id[word]]

        denominator = (
            np.linalg.norm(target_vector) *
            np.linalg.norm(vector)
        )

        if denominator == 0:
            similarity = 0
        else:
            similarity = np.dot(
                target_vector, vector
            ) / denominator

        results.append((word, similarity))

    results.sort(key=lambda x: x[1], reverse=True)

    for word, score in results[:top_n]:
        print(f"{word:15} Similarity: {score:.4f}")


# 8. Pengujian
print("\n=== WORD EMBEDDING ===")

target_word = "kucing"

print("Kata:", target_word)
print("Vector:", embeddings[word_to_id[target_word]])

print("\n=== KATA PALING MIRIP ===")
most_similar(target_word)

print("\n=== PERBANDINGAN KATA ===")
print(
    "python - java:",
    round(cosine_similarity("python", "java"), 4)
)

print(
    "python - kucing:",
    round(cosine_similarity("python", "kucing"), 4)
)