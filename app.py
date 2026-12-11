import os
import gradio as gr


def validate_input(input_table):
    valid_rows = []

    for row in input_table:

        # Completely empty rows are ignored so optional blank rows
        # do not count as player entries or trigger validation errors.
        if all(cell is None or (isinstance(cell, str) and cell.strip() == "") for cell in row):
            continue

        # Ensure each non-empty row contains exactly three cells.
        if len(row) != 3:
            raise ValueError("Each player must have a name, goals, and assists.")
        
        if row[0] is None or row[0].strip() == "":
            raise ValueError("Player name cannot be blank.")

        # Goals and assists must be provided for every player.
        # Missing statistics would make it impossible to calculate points.
        if row[1] is None or row[1] == "" or row[2] is None or row[2] == "":
            raise ValueError("Goals and assists cannot be blank.")

        try:
            goals = float(row[1])
            assists = float(row[2])

        # Invalid statistics such as text are rejected because
        # hockey statistics must be numeric values.
        except (ValueError, TypeError):
            raise ValueError("Goals and assists must be numbers.")

        # We verify that the values are whole numbers before converting
        # them to integers so decimal values like 2.5 are not
        # accidentally changed to 2.
        if not goals.is_integer() or not assists.is_integer():
            raise ValueError("Goals and assists must be whole numbers.")

        if goals < 0 or assists < 0:
            raise ValueError("Goals and assists cannot be negative.")

        valid_rows.append([row[0].strip(), int(goals), int(assists)])

    # The player count is checked after processing all rows because
    # completely empty rows are ignored and should not be included
    # when determining the final number of valid players.
    if len(valid_rows) < 1 or len(valid_rows) > 21:
        raise ValueError("Number of players must be between 1 and 21.")

    return valid_rows


def calculate_points(valid_rows):
    for player in valid_rows:

        # In hockey, points are calculated by adding goals and assists.
        # The points value is appended to each player's list so it can be used for sorting later.
        points = player[1] + player[2]
        player.append(points)

    return valid_rows


def format_players(players):
    formatted_players = []

    for player in players:
        formatted_players.append(f"{player[0]} ({player[3]} pts)")

    return ", ".join(formatted_players)


def merge_sort(players, steps):
    # Base case: a list with one or fewer players is already sorted.
    if len(players) <= 1:
        steps.append(
            f"Base case: {format_players(players)}\n"
            f"No further splitting is needed."
        )
        return players

    # Divide the player list into two halves.
    midpoint = len(players) // 2

    left_half = players[:midpoint]
    right_half = players[midpoint:]

    # Record the splitting step for the simulation.
    steps.append(
        f"Split: {format_players(players)}\n"
        f"Left half: {format_players(left_half)}\n"
        f"Right half: {format_players(right_half)}"
    )

    # Recursively sort both halves.
    left_half = merge_sort(left_half, steps)
    right_half = merge_sort(right_half, steps)

    merged_players = []
    left_index = 0
    right_index = 0

    # Compare players by points and place the higher-scoring player first.
    # Using >= preserves the original input order when points are tied.
    while left_index < len(left_half) and right_index < len(right_half):
        if left_half[left_index][3] >= right_half[right_index][3]:
            merged_players.append(left_half[left_index])
            left_index += 1
        else:
            merged_players.append(right_half[right_index])
            right_index += 1

    # Add any remaining players after one half has been exhausted.
    while left_index < len(left_half):
        merged_players.append(left_half[left_index])
        left_index += 1

    while right_index < len(right_half):
        merged_players.append(right_half[right_index])
        right_index += 1

    # Record the merging step for the simulation.
    steps.append(
        f"Merge:\n"
        f"Left half: {format_players(left_half)}\n"
        f"Right half: {format_players(right_half)}\n"
        f"Merged result: {format_players(merged_players)}"
    )

    return merged_players


def assign_rankings(sorted_players):
    leaderboard = []
    rank = 1

    # Assign each player a sequential rank based on their position in the sorted list.
    for player in sorted_players:
        ranked_player = [rank] + player
        leaderboard.append(ranked_player)
        rank += 1

    return leaderboard


def generate_leaderboard(input_table):
    # Connect the individual functions to validate, calculate, sort and rank players.
    validated_players = validate_input(input_table)

    players_with_points = calculate_points(validated_players)

    # Create a new list to prevent sorting steps from previous runs being included.
    steps = []

    sorted_players = merge_sort(players_with_points, steps)

    leaderboard = assign_rankings(sorted_players)

    return leaderboard, steps


def process_input(input_table):
    try:
        leaderboard, steps = generate_leaderboard(input_table)

        steps_text = "\n\n".join(steps)

        return leaderboard, steps_text

    except ValueError as error:
        raise gr.Error(str(error))
    

with gr.Blocks() as demo:
    gr.Markdown("# Hockey Points Leaderboard")

    gr.Markdown(
        "This application calculates hockey players' total points "
        "and ranks them from highest to lowest using merge sort. "
        "It also demonstrates the intermediate steps of the sorting algorithm."
    )

    gr.Markdown(
        "### Instructions\n"
        "Enter between 1 and 21 players, including each player's name, "
        "goals and assists. Goals and assists must be non-negative whole "
        "numbers. Leave any unused rows completely empty."
    )

    input_table = gr.Dataframe(
        headers=["Player Name", "Goals", "Assists"],
        datatype=["str", "str", "str"],
        type="array",
        interactive=True,
        label="Enter Player Statistics",
        row_count=3,
        column_count=3,
        value=[
            ["", "", ""],
            ["", "", ""],
            ["", "", ""]
        ]
    )


    generate_button = gr.Button(
        "Generate Leaderboard",
        variant="primary"
    )


    leaderboard_output = gr.Dataframe(
        headers=["Rank", "Player Name", "Goals", "Assists", "Points"],
        datatype=["number", "str", "number", "number", "number"],
        interactive=False,
        label="Final Leaderboard",
        column_count=5,
        value=[]
    )


    steps_output = gr.Textbox(
        label="Merge Sort Simulation",
        lines=15,
        interactive=False
    )


    generate_button.click(
        fn=process_input,
        inputs=input_table,
        outputs=[leaderboard_output, steps_output]
    )


demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
