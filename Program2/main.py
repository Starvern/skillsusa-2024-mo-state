from data import Message, available_fish, Fish, InputSignal
from utils import clear


# Checks if the weight is a float
def verify_weight(raw_weight: str):
    try:
        return float(raw_weight)
    except ValueError:
        return None


# Requests the user to enter a fish and validates input
# Returns a signal with the resultant fish to the main loop
def request_fish() -> (InputSignal, Fish | None):
    fish_raw: str = Message.FISH.request_input(str).split(", ")

    if fish_raw[0] == "":
        return InputSignal.REMOVE, None

    if fish_raw[0].lower() == "finish":
        return InputSignal.FINISH, None

    while len(fish_raw) != 2 or \
            len(fish_raw[0]) == 0 or\
            verify_weight(fish_raw[1]) is None or\
            fish_raw[0].lower() not in available_fish.keys():
        fish_raw = Message.FISH.request_input(str).split(", ")

    return InputSignal.ADD, Fish(fish_raw[0], verify_weight(fish_raw[1]))


# Prints the instructions set
def display_instructions(fish_caught):
    clear()
    print("Instructions:")
    print("Type in FINISH to stop entering fish")
    print("Press [ENTER] to remove the last fish")
    print('')
    print("Available Fish:")
    print("- Flathead @ 1.25x")
    print("- Blue @ 1.1x")
    print("- Channel @ 1.0x")
    print('')
    print("Fish Caught:")
    for fish in fish_caught:
        print(Message.FISH_BODY.value.format(fish=fish))
    print('')


# Compiles a list of all fish entered by the user
def compile_fish() -> list[Fish]:
    fish_caught = []

    display_instructions(fish_caught)
    fish_query = request_fish()
    while fish_query[0] is not InputSignal.FINISH:

        if fish_query[0] is InputSignal.ADD:
            fish = fish_query[1]
            fish_caught.append(fish)

        if fish_query[0] is InputSignal.REMOVE:
            fish_caught = fish_caught[:-1]
            clear()

        display_instructions(fish_caught)
        fish_query = request_fish()

    return fish_caught


# Prints all of the stats from the fishing team
def display_stats(name: str, total_fish: list[Fish]):
    clear()
    total_actual_weight: float = sum([f.weight for f in total_fish])
    total_adjusted_weight: float = sum([f.adjusted_weight for f in total_fish])

    print(Message.TEAM_NAME.value.format(name=name))
    print(Message.ACTUAL_WEIGHT.value.format(weight=total_actual_weight))
    print(Message.ADJUSTED_WEIGHT.value.format(weight=total_adjusted_weight))
    print(Message.FISH_HEADER.value)

    for fish in total_fish:
        print(Message.FISH_BODY.value.format(fish=fish))


def main():
    clear()

    name: str = Message.NAME.request_input(str)
    clear()
    fish_caught = compile_fish()

    fish_caught.sort(key=lambda f: f.adjusted_weight, reverse=True)
    top_fish = fish_caught[:3]

    display_stats(name, top_fish)


if __name__ == "__main__":
    main()
