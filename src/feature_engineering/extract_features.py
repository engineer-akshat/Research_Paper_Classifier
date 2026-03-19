import re

def extract_features(text):
    words = text.split()
    word_count = len(words)

    # References (improved)
    references = text.lower().count("reference")

    # Readability (avg words per sentence)
    sentences = text.split('.')
    num_sentences = len(sentences) if len(sentences) > 0 else 1
    readability = word_count / num_sentences

    # Novelty (long words ratio)
    long_words = [w for w in words if len(w) > 6]
    novelty = len(long_words) / word_count if word_count > 0 else 0

    # NEW FEATURE (important)
    avg_word_length = sum(len(w) for w in words) / word_count if word_count > 0 else 0

    return {
        "word_count": word_count,
        "references": references,
        "readability": readability,
        "novelty": novelty,
        "avg_word_length": avg_word_length
    }