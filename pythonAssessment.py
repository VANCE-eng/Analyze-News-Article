
import re
from collections import Counter


def count_specific_word(text, search_word):
    """
    Count occurrences of a specified substring.
    The search is case-insensitive.
    """

    if not search_word.strip():
        return 0

    text = text.lower()
    search_word = search_word.lower()

    count = 0
    position = 0

    while True:
        position = text.find(search_word, position)

        if position == -1:
            break

        count += 1
        position += len(search_word)

    return count


def identify_most_common_word(text):
    """
    Identify and return the most frequently used word.
    """

    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    if not words:
        return None

    word_counts = Counter(words)

    return word_counts.most_common(1)[0][0]


def calculate_average_word_length(text):
    """
    Calculate the average length of words.
    Punctuation and special characters are excluded.
    """

    words = re.findall(r"\b[a-zA-Z]+\b", text)

    if not words:
        return 0.0

    total_length = 0

    for word in words:
        total_length += len(word)

    average_length = total_length / len(words)

    return float(average_length)


def count_paragraphs(text):
    """
    Count paragraphs separated by blank lines.
    """

    if not text.strip():
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    return len(paragraphs)


def count_sentences(text):
    """
    Count sentences ending with periods,
    exclamation marks, or question marks.
    """

    if not text.strip():
        return 1

    sentences = re.findall(r"[.!?]+", text)

    return len(sentences)


def main():
    """
    Read the news article and display analysis results.
    """

    try:
        with open("news_article.txt", "r", encoding="utf-8") as file:
            article = file.read()

        print("\n======================================")
        print("       NEWS ARTICLE ANALYSIS")
        print("======================================")

        search_word = input("\nEnter a word to search for: ").strip()

        print("\n----------- ANALYSIS RESULTS -----------")

        if search_word:
            print(
                f"Occurrences of '{search_word}': "
                f"{count_specific_word(article, search_word)}"
            )
        else:
            print("No search word was entered.")
            print("Specific word count: 0")

        print(
            f"Most common word: "
            f"{identify_most_common_word(article)}"
        )

        print(
            f"Average word length: "
            f"{calculate_average_word_length(article):.2f}"
        )

        print(
            f"Number of paragraphs: "
            f"{count_paragraphs(article)}"
        )

        print(
            f"Number of sentences: "
            f"{count_sentences(article)}"
        )

        print("\n======================================")
        print("       ANALYSIS COMPLETED")
        print("======================================")

    except FileNotFoundError:
        print("Error: news_article.txt was not found.")
        print("Place the article in the same folder as this script.")

    except OSError as error:
        print(f"File reading error: {error}")


if __name__ == "__main__":
    main()
