def extract_features(text):
    features = {}

    if not text:
        return features

    # Basic features
    features['word_count'] = len(text.split())
    features['char_count'] = len(text)

    # Structural indicators
    features['has_abstract'] = int('abstract' in text)
    features['has_conclusion'] = int('conclusion' in text)
    features['has_methodology'] = int('method' in text or 'methodology' in text)

    # Quality signals
    features['citation_count'] = text.count('et al')
    features['question_marks'] = text.count('?')

    return features