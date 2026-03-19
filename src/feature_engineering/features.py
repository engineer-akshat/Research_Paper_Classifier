import textstat


def word_count(text):
    return len(text.split())


def readability_score(text):
    return textstat.flesch_reading_ease(text)


def reference_count(text):
    return text.lower().count("reference")


def novelty_score(text):

    keywords = ["novel", "proposed", "framework", "method", "approach"]

    score = 0

    for word in keywords:
        score += text.lower().count(word)

    return score