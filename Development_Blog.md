Date: December 15, 2026

Establish the project structure and version control.

I created a project focused on subtitle line breaking using a bottom-up dynamic programming algorithm. The goal is to determine how dialogue can be divided into readable subtitle lines while minimizing formatting penalties.

I created the initial project files, including the Python implementation, reference document, and development blog. I also initialized a Git repository and connected it to GitHub to track implementation stages and changes throughout development.



Git will be used to maintain a history of project changes.

The implementation will be compared against a greedy line-breaking approach.

The program will consider spacing, punctuation, and line readability.


Date: December 15, 2026

Implement the greedy and bottom-up dynamic programming approaches.

I implemented two algorithms for dividing dialogue into subtitle lines. The greedy approach adds words until the next word would exceed the maximum line width. The dynamic programming approach evaluates possible line endings and selects the arrangement with the lowest total penalty.

The dynamic programming implementation uses two arrays. The best array stores the minimum penalty for the remaining words, while the choice array stores where each selected line should end.



I ran the program using its default example. Both algorithms executed successfully and produced subtitle screens without errors. For this example, both approaches produced the same line breaks.



The greedy approach makes decisions based on the current line.

The dynamic programming approach evaluates possible line arrangements.

Both algorithms successfully formatted the initial example.


Date: December 15, 2026

Compare the greedy and dynamic programming algorithms using different line widths and dialogue.

I tested the program using a longer dialogue example with a maximum line width of 20 characters. Both algorithms successfully formatted the dialogue, but their results were different.

The greedy algorithm placed as many words as possible on each line. The dynamic programming algorithm selected a different line arrangement because it evaluated the penalties of the current line and the remaining dialogue.


Both algorithms successfully processed the test input.

The greedy algorithm prioritized filling each line.

The dynamic programming algorithm sometimes left more space on a line to achieve a different overall arrangement.

This test demonstrated how the two approaches can produce different results for the same dialogue.


Date: December 15, 2026

Test the algorithms using different dialogue inputs and line widths.

I tested the program using several different inputs to evaluate how it handled normal dialogue, different line widths, empty input, invalid widths, and words that exceeded the maximum line width.

Testing Results:

Default dialogue: Both algorithms executed successfully and produced subtitle screens.

Custom dialogue with a width of 20: The algorithms produced different line breaks, demonstrating the difference between greedy and dynamic programming.

Empty input: The program correctly displayed a message requesting dialogue.

Invalid width of 0: The program correctly rejected the input.

Overlong word: The program successfully handled a word exceeding the maximum width without crashing.


The greedy algorithm prioritizes filling each line, while the dynamic programming algorithm evaluates possible line arrangements using a penalty function. The testing demonstrated that both approaches can produce valid results while making different formatting decisions.

GitHub link for Commit history: https://github.com/LucasXiong-Xiong/Subtitle-DP-Project


