# grade_utils.py

## Validates input string format and grade values
def validate_input(input_str):
    grades = input_str.split("$")
    if len(grades) != 4:
        return False

    for g in grades:
        if g.strip().upper() not in ["A", "B+", "B", "C+", "C", "D", "F"]:
            return False
    return True


## Converts letter grade to numeric value (NO dictionaries)
def letter_to_number(letter):
    letter = letter.upper()

    if letter == "A":
        return 4.0
    elif letter == "B+":
        return 3.5
    elif letter == "B":
        return 3.0
    elif letter == "C+":
        return 2.5
    elif letter == "C":
        return 2.0
    elif letter == "D":
        return 1.0
    else:
        return 0.0


## Converts numeric grade to letter grade
def number_to_letter(num):
    if num >= 3.5:
        return "A"
    elif num >= 3.0:
        return "B"
    elif num >= 2.0:
        return "C"
    elif num >= 1.0:
        return "D"
    else:
        return "F"