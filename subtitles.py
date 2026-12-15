"""
Subtitle Line Breaking Using Dynamic Programming

The program compares:
1. A greedy approach, which puts as many words as possible on each line.
2. A bottom-up dynamic programming approach, which evaluates possible
   line breaks and chooses the arrangement with the lowest total penalty.
"""

import sys

LINE_WIDTH = 42
MAX_LINES_PER_SCREEN = 2

PUNCT_BONUS = 25
ONE_WORD_PENALTY = 150
OVERFLOW_PENALTY = 500

PUNCTUATION = ".,;:!?"


def line_penalty(words, start, end, length, width, is_last_line):
    """Calculate the formatting penalty for one subtitle line."""

    if length > width:
        return OVERFLOW_PENALTY

    penalty = 0

    if not is_last_line:
        slack = width - length
        penalty += slack ** 2

    if words[end - 1][-1] in PUNCTUATION:
        penalty = max(0, penalty - PUNCT_BONUS)

    if end - start == 1:
        penalty += ONE_WORD_PENALTY

    return penalty



def greedy_lines(words, width):
    """Create lines by adding words until the next word will not fit."""

    lines = []
    current_line = []
    current_length = 0

    for word in words:
        extra_length = len(word) if not current_line else len(word) + 1

        if current_line and current_length + extra_length > width:
            lines.append(" ".join(current_line))
            current_line = [word]
            current_length = len(word)
        else:
            current_line.append(word)
            current_length += extra_length

    if current_line:
        lines.append(" ".join(current_line))

    return lines



def break_lines(words, width):
    """Find the lowest-penalty way to divide words into subtitle lines."""

    if width <= 0:
        raise ValueError("Line width must be greater than zero.")

    n = len(words)

    if n == 0:
        return []

    best = [float("inf")] * (n + 1)

    choice = [None] * n

    best[n] = 0

    for i in range(n - 1, -1, -1):
        line_length = 0

        for j in range(i + 1, n + 1):
            word = words[j - 1]

            if j == i + 1:
                line_length = len(word)
            else:
                line_length += 1 + len(word)

            if line_length > width and j > i + 1:
                break

            penalty = line_penalty(
                words,
                i,
                j,
                line_length,
                width,
                is_last_line=(j == n)
            )

            total_penalty = penalty + best[j]

            if total_penalty < best[i]:
                best[i] = total_penalty
                choice[i] = j

    lines = []
    i = 0

    while i < n:
        j = choice[i]
        lines.append(" ".join(words[i:j]))
        i = j

    return lines



def group_into_screens(lines):
    """Group subtitle lines into screens with a maximum number of lines."""

    screens = []

    for i in range(0, len(lines), MAX_LINES_PER_SCREEN):
        screens.append(lines[i:i + MAX_LINES_PER_SCREEN])

    return screens



def display_screens(title, lines):
    print("\n" + title)

    screens = group_into_screens(lines)

    for number, screen in enumerate(screens, start=1):
        print(f"\nScreen {number}:")

        for line in screen:
            print(f"  {line}")


def main():
    if len(sys.argv) >= 3:
        try:
            width = int(sys.argv[-1])
        except ValueError:
            print("Please provide the line width as a whole number.")
            return

        text = " ".join(sys.argv[1:-1])
    else:
        width = LINE_WIDTH
        text = (
            "This is an example of dialogue that will be divided "
            "into subtitle lines using dynamic programming."
        )

    if width <= 0:
        print("Line width must be greater than zero.")
        return

    words = text.split()

    if not words:
        print("Please provide some dialogue to format.")
        return

    greedy_result = greedy_lines(words, width)
    dp_result = break_lines(words, width)

    display_screens("Greedy Algorithm Results:", greedy_result)
    display_screens("Dynamic Programming Results:", dp_result)


if __name__ == "__main__":
    main()
