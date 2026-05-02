from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable:
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    power = initial_power

    def accumulator(amount: int) -> int:
        nonlocal power
        power += amount
        return power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    def allo(item: str) -> str:
        return f"{enchantment_type} {item}"
    return allo


def memory_vault() -> dict[str, Callable]:
    storage = {}

    def store(key: str, value) -> None:
        storage[key] = value

    def recall(key: str) -> Any:
        return storage.get(key, "Memory not found")

    return {
        "store": store,
        "recall": recall
    }


def main() -> None:
    print("Testing mage counter...")
    c1 = mage_counter()
    c2 = mage_counter()

    print("counter_a call 1:", c1())
    print("counter_a call 2:", c1())
    print("counter_b call 1:", c2())

    print("\nTesting spell accumulator...")
    acc = spell_accumulator(100)
    print("base 100, add 20:", acc(20))
    print("base 100, add 20:", acc(30))

    print("\nTesting enchantment factory...")
    fire = enchantment_factory("Flaming")
    print(fire("Sword"))
    fire = enchantment_factory("Frozen")
    print(fire("Shield"))

    print("\nTesting memory vault...")
    vault = memory_vault()
    vault["store"]("secret", 42)
    print("Store 'secret' = ", vault["recall"]("secret"))
    vault["recall"](42)
    print("Recall 'secret':", vault["recall"]("secret"))
    print("Recall 'unknown':", vault["recall"]("unknown"))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
