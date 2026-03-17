# LootGen

**Консольная утилита для симуляции вероятности выпадения редкого лута** из сундуков в видеоигре.

## Технологии
- Python 3.12
- rich (красивые таблицы в консоли)
- ruff (линтер)
- GitHub Actions (CI)
- Git + GitHub

## Развёртывание (одной командой после клона)

```bash
git clone https://github.com/ВАШ_НИК/lootgen.git
cd lootgen

python -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows

pip install -r requirements.txt
```

## Запуск

```bash
python lootgen.py --chests 100
```

## Функциональность

Утилита симулирует открытие сундуков и показывает статистику выпадения предметов:

- **Common Sword** (70% шанс)
- **Rare Armor** (20% шанс)  
- **Epic Potion** (8% шанс)
- **Legendary Ring** (2% шанс)

Результат отображается в красивой таблице с процентным соотношением фактических выпадений.

## Примеры использования

```bash
# 10 сундуков (по умолчанию)
python lootgen.py

# 100 сундуков
python lootgen.py --chests 100

# 1000 сундуков для точной статистики
python lootgen.py --chests 1000
```

## Разработка

Проект использует:
- **ruff** для линтинга кода
- **GitHub Actions** для автоматической проверки
- **rich** для красивого вывода в консоль

Готово! ✅