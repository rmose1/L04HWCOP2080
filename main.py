# main.py

from grade_utils import validate_input, letter_to_number, number_to_letter

## Main program logic
def main():

    user_input = input(
        "Enter 4 letter grades separated by $ (example: A$B+$C$A): "
    )

    while not validate_input(user_input):
        user_input = input(
            "Invalid input. Enter exactly 4 grades separated by $: "
        )

    grade_letters = [g.strip().upper() for g in user_input.split("$")]
    grade_numbers = []

    for g in grade_letters:
        grade_numbers.append(letter_to_number(g))

    # Drop lowest grade
    lowest_num = min(grade_numbers)
    grade_numbers.remove(lowest_num)

    # Calculate average of remaining 3
    avg = sum(grade_numbers) / len(grade_numbers)

    # Curve bonus logic
    curve = True
    for g in grade_numbers:
        if g >= 3.0:
            curve = False

    if curve:
        avg += 0.25

    final_letter = number_to_letter(avg)

    # ASCII OUTPUT (40 characters wide)
    print("-" * 40)
    print("|{:^38}|".format("GRADE REPORT SUMMARY"))
    print("-" * 40)
    print("| Grades Entered: {:<22}|".format(", ".join(grade_letters)))
    print("| Lowest Grade Dropped: {:<14}|".format(number_to_letter(lowest_num)))
    print("| Calculated Average: {:<17.2f}|".format(avg))
    print("| Final Letter Grade: {:<16}|".format(final_letter))
    print("-" * 40)


main()