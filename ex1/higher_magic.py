from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combiner(target: str, power: int) -> tuple[str, str]:
        res1 = spell1(target, power)
        res2 = spell2(target, power)
        return (res1, res2)
    return combiner


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def caster(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return caster


def spell_sequence(spells: list[Callable]) -> Callable:
    def caster(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]
    return caster


def main() -> None:
    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target} for {power} damage"

    def heal(target: str, power: int) -> str:
        return f"Heal restores {target} for {power} HP"

    def lightning(target: str, power: int) -> str:
        return f"Original: {target} Amplified: {power}"

    print("Testing spell combiner...")
    fonc = spell_combiner(fireball, heal)
    x, y = fonc("Dragon", 10)
    print(x, y)
    print("\nTesting power amplifier...")
    allo = power_amplifier(lightning, 10)
    print(allo(10, 3))


if __name__ == "__main__":
    try:
        main()
    except Exception as err:
        print(err)
