import random
import argparse
from rich.console import Console
from rich.table import Table


def simulate_loot(num_chests: int = 10):
    """Симуляция выпадения лута из сундуков."""
    items = {
        "Common Sword": 70,
        "Rare Armor": 20,
        "Epic Potion": 8,
        "Legendary Ring": 2,
    }

    drops = {item: 0 for item in items}

    for _ in range(num_chests):
        loot = random.choices(
            list(items.keys()), weights=list(items.values())
        )[0]
        drops[loot] += 1

    console = Console()
    table = Table(title=f"LootGen — {num_chests} сундуков")
    table.add_column("Предмет", style="cyan")
    table.add_column("Выпало", style="magenta")
    table.add_column("Шанс", style="green")

    for item, count in drops.items():
        rate = (count / num_chests) * 100 if num_chests > 0 else 0
        table.add_row(item, str(count), f"{rate:.1f}%")

    console.print(table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="LootGen — симуляция лута")
    parser.add_argument(
        "--chests",
        type=int,
        default=10,
        help="Количество открываемых сундуков (по умолчанию 10)",
    )
    args = parser.parse_args()
    simulate_loot(args.chests)