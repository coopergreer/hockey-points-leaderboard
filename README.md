# Hockey Points Leaderboard

## Project Overview
The Hockey Points Leaderboard is an application developed using Python and Gradio that ranks hockey players based on their total points. Users can enter the names, goals and assists of up to 21 players. The application automatically calculates each player's total points and uses merge sort to rank them from highest to lowest. The application also displays the intermediate steps of merge sort to help users understand how the algorithm works.

## Problem Description
Manually calculating and ranking hockey players by their total points can be time-consuming, especially when dealing with an entire team's roster. This process can also lead to human errors when calculating points or ordering players. The Hockey Points Leaderboard solves this problem by automatically calculating points and sorting players using merge sort. This provides users with an accurate and organized leaderboard while reducing the amount of manual work required.

## Computational Thinking

### Decomposition
The Hockey Points Leaderboard breaks the overall problem into smaller, manageable tasks. Separate functions are used to validate user input, calculate player points, sort players and assign rankings. This makes the code easier to develop, understand, test and debug.

### Pattern Recognition
Every hockey player follows the same formula for calculating points, which is goals plus assists. The application uses a loop to repeat this calculation for each player. Merge sort also follows a repeated pattern of splitting lists into smaller halves and merging them back together in descending order.

### Abstraction
The application represents player information using nested lists containing each player's name, goals, assists and total points. Irrelevant information, such as age, position, games played and team records, is excluded. This simplifies the problem by focusing only on the information needed to create the points leaderboard.

### Algorithm Design
The application follows a systematic process that begins by collecting and validating user input. It then calculates each player's total points and uses merge sort to arrange players from highest to lowest points. Players with equal points maintain their original input order. Finally, the application assigns sequential rankings and displays both the completed leaderboard and the intermediate sorting steps.

## Algorithm Explanation

### Merge Sort
Merge sort is a recursive, divide-and-conquer sorting algorithm. It begins by dividing the list of hockey players into two smaller halves. This process continues recursively until each list contains only one player. The smaller lists are then merged together by comparing player point totals and placing players in descending order. When two players have equal points, the player from the left half is selected first, preserving their original input order.

### Time and Space Complexity
Merge sort has a time complexity of O(n log n) in the best, average and worst cases, where n represents the number of players. This is because the algorithm repeatedly divides the list into halves and performs merging operations at each level of recursion. The sorting algorithm itself has an auxiliary space complexity of O(n) because it creates temporary lists during the splitting and merging processes. However, the educational simulation requires an additional O(n log n) of storage to record the intermediate sorting steps, assuming player information has a bounded length.

## Flowchart

The following flowchart demonstrates the overall process of the Hockey Points Leaderboard, from receiving user input to displaying the final results.

```mermaid
flowchart TD
    A([Start]) --> B[Enter player statistics]
    B --> C[Validate input]
    C --> D{Is the input valid?}
    D -->|No| E[Display error message]
    E --> B
    D -->|Yes| F[Calculate total points]
    F --> G[Sort players using merge sort]
    G --> H[Assign sequential rankings]
    H --> I[Display leaderboard and sorting simulation]
    I --> J([End])
```

### Merge Sort Flowchart

The following flowchart demonstrates the recursive divide-and-conquer process used by merge sort.

```mermaid
flowchart TD
    A([Start merge sort]) --> B{One or fewer players?}
    B -->|Yes| C[Record base case]
    C --> D[Return players]
    B -->|No| E[Divide list into two halves]
    E --> F[Record splitting step]
    F --> G[Recursively sort left half]
    G --> H[Recursively sort right half]
    H --> I[Merge halves in descending points order]
    I --> J[Record merging step]
    J --> K[Return sorted players]
```

## User Instructions

1. Open the Hockey Points Leaderboard application.
2. Enter each player's name, goals and assists into the input table.
3. Add additional rows using the table's row controls if needed.
4. Enter between 1 and 21 players.
5. Ensure that goals and assists are non-negative whole numbers.
6. Leave any unused rows completely empty.
7. Click the Generate Leaderboard button.
8. Review the final leaderboard and the intermediate merge sort simulation.

Players with equal points retain their original input order.
If invalid information is entered, the application displays an
error message explaining the problem.

## Testing and Verification

The application was tested throughout development using both
terminal-based testing and graphical user interface testing.
Normal inputs, invalid inputs and boundary cases were tested
to verify the application's functionality.

| Test Case | Expected Result | Result |
| --- | --- | --- |
| Valid player statistics | Correct points and rankings | Pass |
| Unsorted player list | Players sorted in descending order | Pass |
| Equal point totals | Original input order preserved | Pass |
| Zero goals and assists | Statistics accepted | Pass |
| Empty unused rows | Empty rows ignored | Pass |
| Negative statistics | Validation error displayed | Pass |
| Decimal statistics | Validation error displayed | Pass |
| Non-numeric statistics | Validation error displayed | Pass |
| Missing player name | Validation error displayed | Pass |
| Missing goals or assists | Validation error displayed | Pass |
| Zero players | Validation error displayed | Pass |
| One player | Correct ranking and base case | Pass |
| 21 players | All players successfully ranked | Pass |
| 22 players | Player limit error displayed | Pass |
| Recovery after an error | Valid input processed successfully | Pass |
| Merge sort simulation | Correct splitting and merging steps | Pass |
| Live Render application | Successful leaderboard generation | Pass |

The application completed 24 recorded test runs successfully
throughout development.

### Testing Limitations

The validation check for an incorrect number of columns was
implemented but was not independently tested. The application
was primarily tested through Safari on macOS.

## Installation and Local Execution

Python and Gradio are required to run the application locally.

Clone the GitHub repository:

```bash
git clone https://github.com/coopergreer/hockey-points-leaderboard.git
cd hockey-points-leaderboard
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open http://127.0.0.1:7860 in a web browser.

## Project Links

- [GitHub Repository](https://github.com/coopergreer/hockey-points-leaderboard)
- [Live Application](https://hockey-points-leaderboard.onrender.com)

The application is hosted using Render's free hosting service.
It may take additional time to load after a period of inactivity.

## AI Acknowledgment

ChatGPT was used throughout the development of this project
in accordance with the permitted Level 4 AI assistance.
AI assistance included project planning, algorithm explanations,
coding guidance, debugging, code review, documentation feedback,
test case suggestions and deployment instructions.

ChatGPT also generated selected code suggestions, the Mermaid
flowcharts and portions of the README documentation.

I made the project's design decisions, implemented and reviewed
the application, conducted testing and completed the GitHub and
Render deployment. I reviewed the AI-assisted material to ensure
that it accurately represented the application's functionality.
