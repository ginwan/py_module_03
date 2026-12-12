import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    player = ["alice", "bob", "charlie", "dylan"]
    actions = [
        "run", "eat", "sleep", "grab", "move",
        "swim", "climb", "use", "release"
    ]

    while True:
        rand_player = random.choice(player)
        rand_action = random.choice(actions)
        event = (rand_player, rand_action)
        yield event


def consume_event(
    event_list: list[tuple[str, str]]
) -> Generator[tuple[str, str], None, None]:
    while len(event_list) > 0:
        random_idx = random.randint(0, len(event_list) - 1)
        event = event_list.pop(random_idx)
        yield event


def ft_data_stream() -> None:
    gen = gen_event()
    event_list = []

    print("=== Game Data Stream Processor ===")
    for i in range(1000):
        event = next(gen)
        print(f"Even {i}: Player {event[0]} did action {event[1]}")

    for i in range(10):
        event = next(gen)
        event_list.append(event)
    print(f"Built list of 10 events: {event_list}")

    for event in consume_event(event_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")


if __name__ == "__main__":
    ft_data_stream()
