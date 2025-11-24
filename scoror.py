import re

# ---------- Utility Functions ----------
def count_syllables(word):
    word = word.lower()
    vowels = "aeiou"
    count = 0
    prev = False

    for char in word:
        if char in vowels:
            if not prev:
                count += 1
            prev = True
        else:
            prev = False

    if word.endswith("e") and count > 1:
        count -= 1

    return max(1, count)


def flesch_reading_ease(text):
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    words = text.split()

    if len(words) == 0 or len(sentences) == 0:
        return 0
    
    syllables = sum(count_syllables(word) for word in words)
    W, S, Y = len(words), len(sentences), syllables

    return 206.835 - (1.015 * (W / S)) - (84.6 * (Y / W))


# ---------- Scoring Functions ----------
def score_content_structure(text):
    intro_present = any(word in text.lower() for word in ["hello", "hi", "good morning"])
    conclusion_present = any(word in text.lower() for word in ["thank you", "thanks", "that's all"])
    sentences = len(re.split(r'[.!?]+', text)) > 5

    score = intro_present + conclusion_present + sentences
    return min(score * 3.3, 10)  # Scale to 10


def score_speech_rate(text):
    words = len(text.split())
    avg_sentence = words / max(len(re.split(r'[.!?]+', text)), 1)

    # Ideal spoken clarity: 12–17 words per sentence
    if 12 <= avg_sentence <= 17:
        return 10
    elif 8 <= avg_sentence <= 22:
        return 7
    else:
        return 4


def score_language_grammar(text):
    sentences = re.split(r'[.!?]+', text)
    proper_capitalization = sum(1 for s in sentences if s and s[0].isupper())

    if len(sentences) == 0:
        return 0

    ratio = proper_capitalization / len(sentences)

    if ratio > 0.9:
        return 10
    elif ratio > 0.7:
        return 7
    else:
        return 4


def score_clarity(text):
    reading_score = flesch_reading_ease(text)

    if reading_score >= 70:
        return 10
    elif reading_score >= 50:
        return 7
    else:
        return 4


def score_engagement(text):
    engagement_words = ["enjoy", "love", "excited", "happy", "fun", "favorite"]
    count = sum(word in text.lower() for word in engagement_words)

    if count >= 3:
        return 10
    elif count >= 1:
        return 7
    else:
        return 4


# ---------- Main Program ----------
print("Enter text to evaluate (press Enter twice to finish):")
lines = []
while True:
    line = input()
    if line.strip() == "":
        break
    lines.append(line)

text = " ".join(lines)

# Scores
content_score = score_content_structure(text)
speech_rate_score = score_speech_rate(text)
grammar_score = score_language_grammar(text)
clarity_score = score_clarity(text)
engagement_score = score_engagement(text)

print("\n--- Evaluation Result ---")
print(f"Content & Structure : {content_score}/10")
print(f"Speech Rate         : {speech_rate_score}/10")
print(f"Language & Grammar  : {grammar_score}/10")
print(f"Clarity             : {clarity_score}/10")
print(f"Engagement          : {engagement_score}/10")
