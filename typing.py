import time
import random

sentences = [
    "Keep coding makes you better",
    "Practice Python every day",
    "Typing fast comes with repetition",
    "Programming is fun and useful",
    "Stay calm and keep learning"
]

print("=== Typing Tutor with Mistake Repetition ===")
print("Press Enter to start typing.")
print("Type 'stop' to finish.\n")
input("Press Enter to start...")

start_time = time.time()
typed_sentences = 0
wrong_words = 0
mistake_pool = []

while True:
    sentence_words = random.choice(sentences).split()
    if mistake_pool:
        sentence_words += random.sample(mistake_pool, min(len(mistake_pool), 2))
        random.shuffle(sentence_words)

    print("\nType this sentence:")
    print("  >", " ".join(sentence_words))

    user_input = input()
    if user_input.lower() == "stop":
        break

    typed_sentences += 1
    user_words = user_input.split()

    for w1, w2 in zip(user_words, sentence_words):
        if w1 != w2:
            wrong_words += 1
            if w2 not in mistake_pool:
                mistake_pool.append(w2)
        else:
            if w2 in mistake_pool:
                mistake_pool.remove(w2)

end_time = time.time()
total_time = end_time - start_time
total_words = typed_sentences * len(sentences[0].split())
accuracy = 100 - (wrong_words / max(1, total_words)) * 100
wpm = (total_words - wrong_words) / (total_time / 60)

print("\n=== Final Stats ===")
print(f"Total sentences typed: {typed_sentences}")
print(f"Total time: {total_time:.2f} s")
print(f"Total wrong words: {wrong_words}")
print(f"Accuracy: {accuracy:.2f}%")
print(f"Average WPM: {wpm:.2f}")