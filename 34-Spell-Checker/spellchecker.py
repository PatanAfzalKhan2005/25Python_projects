import string

alphabet = string.ascii_lowercase

def edits1(word):

    splits = [(word[:i], word[i:]) for i in range(len(word)+1)]

    deletes = [L + R[1:] for L,R in splits if R]

    inserts = [L + c + R for L,R in splits for c in alphabet]

    replaces = [L + c + R[1:] for L,R in splits if R for c in alphabet]

    return set(deletes + inserts + replaces)


def known(words, dictionary):
    return set(w for w in words if w in dictionary)


def suggest(word, dictionary):

    if word in dictionary:
        return [word]

    candidates = known(edits1(word), dictionary)

    if candidates:
        return list(candidates)[:5]

    return ["No suggestion"]