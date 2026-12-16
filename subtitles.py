import sys

# Default subtitle formatting settings
LINE_WIDTH = 42
MAX_LINES_PER_SCREEN = 2

# Penalty values used by the Dynamic Programming algorithm
PUNCT_BONUS = 25
ONE_WORD_PENALTY = 150
OVERFLOW_PENALTY = 500

PUNCTUATION = ".,;:!?"


# Calculates the penalty for placing a group of words on one line.
def line_penalty(words, start, end, length, width, is_last_line):

    if length > width:
        return OVERFLOW_PENALTY

    penalty = 0

    # Penalize unused space on lines other than the last line.
    if not is_last_line:
        slack = width - length
        penalty += slack ** 2

    # Give a bonus to lines ending with punctuation.
    if words[end - 1][-1] in PUNCTUATION:
        penalty = max(0, penalty - PUNCT_BONUS)

    # Discourage subtitle lines containing only one word.
    if end - start == 1:
        penalty += ONE_WORD_PENALTY

    return penalty



# Greedy approach: fills each line until the next word will not fit.
def greedy_lines(words, width):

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



# Dynamic Programming approach: finds the line arrangement
# with the lowest total penalty.
def break_lines(words, width):

    if width <= 0:
        raise ValueError("Line width must be greater than zero.")

    n = len(words)

    if n == 0:
        return []

    # Store minimum penalties and the best ending position for each line.
    best = [float("inf")] * (n + 1)
    choice = [None] * n

    # Base case: no remaining words have zero additional penalty.
    best[n] = 0

    # Work backward, testing possible ending positions for each line.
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

            # Combine the current line penalty with the best
            # result for the remaining words.
            penalty = line_penalty(
                words,
                i,
                j,
                line_length,
                width,
                is_last_line=(j == n)
            )

            total_penalty = penalty + best[j]

            # Save the arrangement if it produces a lower penalty.
            if total_penalty < best[i]:
                best[i] = total_penalty
                choice[i] = j

    # Reconstruct the optimal lines using the saved choices.
    lines = []
    i = 0

    while i < n:
        j = choice[i]
        lines.append(" ".join(words[i:j]))
        i = j

    return lines



# Groups completed subtitle lines into screens of up to two lines.
def group_into_screens(lines):

    screens = []

    for i in range(0, len(lines), MAX_LINES_PER_SCREEN):
        screens.append(lines[i:i + MAX_LINES_PER_SCREEN])

    return screens



# Prints the formatted subtitle screens.
def display_screens(title, lines):
    print("\n" + title)

    screens = group_into_screens(lines)

    for number, screen in enumerate(screens, start=1):
        print(f"\nScreen {number}:")

        for line in screen:
            print(f"  {line}")


# Handles input, runs both algorithms, and displays their results.
def main():
    if len(sys.argv) > 1:
        try:
            width = int(sys.argv[-1])
            text = " ".join(sys.argv[1:-1])
        except ValueError:
            width = LINE_WIDTH
            text = " ".join(sys.argv[1:])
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
