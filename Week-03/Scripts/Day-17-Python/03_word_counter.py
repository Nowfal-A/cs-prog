# Count how many times each word appears in a sentence

def count_words(sentence):
    word_frequency = {}

    # Convert the sentence to lowercase and split it into words
    words = sentence.lower().split()

    # Count each word using a dictionary
    for word in words:
        if word in word_frequency:
            word_frequency[word] += 1
        else:
            word_frequency[word] = 1

    return word_frequency

# Get a sentence from the user
sentence = input("Enter a sentence: ")

if sentence.strip() == "":
    print("No words were entered.")
else:
    result = count_words(sentence)

    print("Word frequency:")
    for word, count in result.items():
        print(f"{word}: {count}")



