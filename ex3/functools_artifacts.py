from collections.abc import Callable
import operator
from functools import reduce, partial, lru_cache, singledispatch
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0

    ops = {
        "add": operator.add,
        "multiply": operator.mul,
    }

    if operation == "max":
        return max(spells)
    if operation == "min":
        return min(spells)
    if operation not in ops:
        raise ValueError("Unknown operation")

    return reduce(ops[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    fire = partial(base_enchantment, 50, "fire")
    ice = partial(base_enchantment, 50, "ice")
    light = partial(base_enchantment, 50, "light")

    return {
        "fire": fire,
        "ice": ice,
        "light": light
    }


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:

    @singledispatch
    def dispatch(arg: Any) -> str:
        return "Unknown spell type"

    @dispatch.register(int)
    def _(arg: int) -> str:
        return f"Damage spell: {arg} damage"

    @dispatch.register(str)
    def _(arg: str) -> str:
        return f"Enchantment: {arg}"

    @dispatch.register(list)
    def _(arg: list) -> str:
        return f"Multi-cast: {len(arg)} spells"

    return dispatch


def main() -> None:
    print("\nTesting spell reducer...")
    print("Sum:", spell_reducer([30, 30, 40], "add"))
    print("Porduct:", spell_reducer([20, 300, 40], "multiply"))
    print("Max:", spell_reducer([30, 30, 40], "max"))
    print("\nTesting partial enchanter...")

    def base(power, element, target):
        return f"{element} spell hits {target} with {power}"

    enchants = partial_enchanter(base)
    print(enchants["fire"]("Dragon"))

    print("\nTesting memoized fibonacci...")
    print("Fib(0):", memoized_fibonacci(0))
    print("Fib(1):", memoized_fibonacci(1))
    print("Fib(10):", memoized_fibonacci(10))
    print("Fib(15):", memoized_fibonacci(15))
    print(memoized_fibonacci.cache_info())

    print("\nTesting spell dispatcher...")
    dispatch = spell_dispatcher()
    print(dispatch(42))
    print(dispatch("fireball"))
    print(dispatch([1, 2, 3]))
    print(dispatch(3.14))


if __name__ == "__main__":
    try:
        main()
    except Exception as err:
        print(err)
