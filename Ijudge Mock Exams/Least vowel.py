"""Least vowel"""
def vowel():
    """Least vowel Script"""
    text = input().strip()
    words = text.split()

    vowels = "aeiouAEIOU"
    cleaned_words = []
    vowel_counts = []

    for w in words:
        cleaned = ""
        for ch in w:
            if ch.isalpha():
                cleaned += ch
        if cleaned:
            count = 0
            for ch in cleaned:
                if ch in vowels:
                    count += 1
            cleaned_words.append(cleaned)
            vowel_counts.append(count)

    min_vowel = min(vowel_counts)

    result = []
    for word, count in zip(cleaned_words, vowel_counts):
        if count == min_vowel:
            result.append(word)

    print(" ".join(result))

vowel()
