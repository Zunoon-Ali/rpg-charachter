full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):
    # Name validations
    if not isinstance(name, str):
        return "The character name should be a string"

    if len(name) > 10:
        return "The character name is too long"

    if " " in name:
        return "The character name should not contain spaces"

    # Stats validations
    if not all(isinstance(stat, int) for stat in [strength, intelligence, charisma]):
        return "All stats should be integers"

    if any(stat < 1 for stat in [strength, intelligence, charisma]):
        return "All stats should be no less than 1"

    if any(stat > 4 for stat in [strength, intelligence, charisma]):
        return "All stats should be no more than 4"

    if strength + intelligence + charisma != 7:
        return "The character should start with 7 points"

    # Build line
    def build_line(label, value):
        return f"{label} " + full_dot * value + empty_dot * (10 - value)

    # Final result
    result = (
        f"{name}\n"
        f"{build_line('STR', strength)}\n"
        f"{build_line('INT', intelligence)}\n"
        f"{build_line('CHA', charisma)}"
    )

    return result

print(create_character("ren", 4, 2, 1))
