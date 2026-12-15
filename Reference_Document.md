Subtitle Line Breaking Using Dynamic Programming

1. Problem Description

The goal of this project is to divide a block of dialogue into readable subtitle lines. The program attempts to keep each line within a specified character width while avoiding awkward formatting.

Two algorithms are implemented and compared: a greedy approach and a bottom-up dynamic programming approach.

2. Greedy Approach

The greedy algorithm adds words to the current line until adding another word would exceed the maximum line width. It then starts a new line.

This approach is simple and processes each word once. However, it only considers the current line and does not evaluate whether a different line break could produce a better overall arrangement.

Time Complexity: (O(n)), where (n) is the number of words.

3. Dynamic Programming Approach

The dynamic programming algorithm evaluates possible ways to divide the remaining words into subtitle lines and selects the arrangement with the lowest total penalty.

Let (B(i)) represent the minimum penalty for formatting the words starting at position (i).

The recurrence is:

B(i)=\min_{j>i}\left(P(i,j)+B(j)\right)

Where:

(P(i,j)) is the penalty for placing words (i) through (j-1) on one line.

(B(j)) is the minimum penalty for formatting the remaining words.

The base case is (B(n)=0), because no words remain.

The algorithm works backward from the final word. It stores the minimum penalties instead of repeatedly solving the same smaller problems.

4. Data Structures

The implementation uses two arrays:

best: Stores the minimum penalty for formatting the remaining words from each position.

choice: Stores the ending position of the selected line so the final subtitle lines can be reconstructed.

These arrays allow the program to calculate the best arrangement first and then rebuild the subtitle lines.

5. Penalty Function

The penalty function evaluates the quality of each possible subtitle line using several formatting factors:

Unused space: Non-final lines receive a penalty based on the square of their remaining space.

Punctuation: Lines ending in punctuation receive a small penalty reduction.

Single-word lines: A penalty is added when a line contains only one word.

Overflow: A line containing a word longer than the allowed width receives an overflow penalty.

The algorithm allows an individual word to exceed the maximum width rather than getting stuck or crashing.

6. Complexity Analysis

Let (n) represent the number of words.

Dynamic Programming:

Time Complexity: (O(n^2)). For each starting word, the algorithm considers possible ending positions.

Auxiliary Space Complexity: (O(n)). The best and choice arrays store information for each word position.

Greedy:

Time Complexity: (O(n)). Each word is processed once.

Auxiliary Space Complexity: (O(n)) for the generated subtitle lines.

7. Limitations

The dynamic programming algorithm optimizes individual line breaks. Afterward, the program groups the resulting lines into subtitle screens, with a maximum of two lines per screen. Screen grouping is not included in the optimization itself.

Additionally, words longer than the specified line width are allowed as individual lines and receive an overflow penalty.

8. Conclusion

This project demonstrates how bottom-up dynamic programming can solve a text-formatting problem by evaluating multiple possible line breaks. Compared with the greedy approach, dynamic programming considers the effect of each decision on the remaining dialogue, allowing it to find an arrangement with a lower total penalty.


