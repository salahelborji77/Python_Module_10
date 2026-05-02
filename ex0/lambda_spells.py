from typing import List, Dict


def artifact_sorter(artifacts: List[Dict]) -> List[Dict]:
    return sorted(artifacts, key=lambda a: a['power'], reverse=True)


def power_filter(mages: List[Dict], min_power: int) -> List[Dict]:
    return list(filter(lambda b: b['power'] >= min_power, mages))


def spell_transformer(spells: List[str]) -> List[str]:
    return list(map(lambda s: f"* {s} *", spells))


def mage_stats(mages: List[Dict]) -> Dict:
    if not mages:
        return {'max_power': 0, 'min_power': 0, 'avg_power': 0.0}

    max_power = max(mages, key=lambda m: m.get("power", 0)).get("power", 0)
    min_power = min(mages, key=lambda m: m.get('power', 0)).get('power', 0)
    avg_power = round(sum(m.get('power', 0) for m in mages) / len(mages), 2)

    return {
        'max_power': max_power,
        'min_power': min_power,
        'avg_power': avg_power
    }


def main() -> None:
    artifacts = [
        {'name': 'Crystal Orb', 'power': 85, 'type': 'orb'},
        {'name': 'Fire Staff', 'power': 92, 'type': 'staff'},
    ]

    spells = ['fireball', 'heal', 'shield']

    count = 1
    print("\nTesting artifact sorter...")
    for pp in artifact_sorter(artifacts):
        print(f" {pp['name']} ({pp['power']} power) ", end="")
        if count < len(artifact_sorter(artifacts)):
            print("comes before", end="")
            count += 1
    print("")
    print("\nTesting spell transformer...")
    for dd in spell_transformer(spells):
        print(f"{dd} ", end="")
    print()


if __name__ == "__main__":
    try:
        main()
    except Exception as err:
        print(err)
