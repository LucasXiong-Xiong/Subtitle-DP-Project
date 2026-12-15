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