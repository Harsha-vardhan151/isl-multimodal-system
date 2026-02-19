def normalize_text(text: str):
    text = text.lower()
    words = text.split()

    remove_words = ["is", "am", "are", "the", "a", "an", "to"]
    words = [w for w in words if w not in remove_words]

    return " ".join(words)

def english_to_isl(text: str):
    normalized = normalize_text(text)

    words = normalized.split()

    # simple rule: move WH words to end
    wh_words = ["what", "where", "who", "why", "how"]
    wh = [w for w in words if w in wh_words]
    others = [w for w in words if w not in wh_words]

    isl_sentence = others + wh

    return " ".join(isl_sentence).upper()
