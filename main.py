import re

def tokenize(text):
    text = text.lower()
    tokens = re.findall(r"\w+|[^\w\s]", text)
    return tokens


# Pengujian tokenizer
sentence = "Saya ingin belajar membuat AI!"

tokens = tokenize(sentence)

print("Kalimat:", sentence)
print("Tokens:", tokens)


from collections import defaultdict, Counter

# Dataset sederhana untuk latihan
dataset = [
    "saya suka belajar python",
    "saya suka belajar ai",
    "saya suka membuat chatbot",
    "saya ingin belajar python",
    "saya ingin membuat ai",
    "chatbot adalah program komputer",
    "ai membantu manusia belajar",
    "belajar python sangat menyenangkan",
    "membuat chatbot dengan ai",
    "saya suka membuat program komputer",
    "belajar ai sangat menarik",
    "program komputer membantu manusia",
]

# Menghitung frekuensi pasangan kata
bigram_counts = defaultdict(Counter)

for sentence in dataset:
    tokens = tokenize(sentence)

    for i in range(len(tokens) - 1):
        current_word = tokens[i]
        next_word = tokens[i + 1]

        bigram_counts[current_word][next_word] += 1

# Fungsi prediksi kata berikutnya
def predict_next_word(word):
    word = word.lower()

    if word not in bigram_counts:
        return "Saya belum mengenali kata tersebut."

    predictions = bigram_counts[word]

    return predictions.most_common(1)[0][0]


# Pengujian
print("Prediksi setelah 'saya':",
      predict_next_word("saya"))

print("Prediksi setelah 'belajar':",
      predict_next_word("belajar"))


print("\n=== MY FIRST AI CHATBOT ===")
print("Ketik 'exit' untuk keluar.\n")

while True:
    user_input = input("Kamu: ")

    if user_input.lower() == "exit":
        print("Bot: Sampai jumpa!")
        break

    tokens = tokenize(user_input)

    if not tokens:
        print("Bot: Silakan masukkan pesan.")
        continue

    last_word = tokens[-1]

    prediction = predict_next_word(last_word)

    print("Bot: Setelah kata tersebut, saya memprediksi:",
          prediction)