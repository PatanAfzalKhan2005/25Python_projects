def load_dictionary(file_path):

    words = set()

    with open(file_path) as f:
        for line in f:
            words.add(line.strip().lower())

    return words