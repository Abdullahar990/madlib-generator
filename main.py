from pathlib import Path

target_start = "<"
target_end = ">"


def find_words(story):
    words = {}  # a dict keeps the order of the story
    start_of_word = -1

    for i, char in enumerate(story):
        if char == target_start:
            start_of_word = i

        if char == target_end and start_of_word != -1:
            word = story[start_of_word:i + 1]
            words[word] = None
            start_of_word = -1

    return list(words)


def fill(story, answers):
    for word, answer in answers.items():
        story = story.replace(word, answer)
    return story


def main():
    story = Path(__file__).with_name("story.txt").read_text()

    answers = {}

    for word in find_words(story):
        answer = input("Enter the word for " + word + ": ")
        answers[word] = answer

    print(fill(story, answers))


if __name__ == "__main__":
    main()
