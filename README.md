# ПР 13-14. Точкові та інтервальні оцінки параметрів розподілу

Ковальов Володимир, група ЗІПЗ-25-1. Варіант 13: Блок 2 — варіант 2 (RAM сервера БД), Блок 4 — варіант 4 (конверсія A/B).

## Що робить програма
| Блок | Файл | Зміст |
|---|---|---|
| 1 | `PythonApplication1.py` | Exp(λ = 0,04): оцінка λ̂ = 1/x̄ (MoM = MLE), M = 1000 вибірок для n = 5…10 000, Bias і MSE, графіки |
| 2 | `block2_variants.py` | N(2048; 210,5²), n = 80: довірчі інтервали для μ (t-розподіл), σ² і σ (χ²) при γ = 0,95 і 0,99 |
| 3 | `PythonApplication1.py` | Частка помилок 35/500: інтервали Волда і Вілсона, ширина Δ від n, мінімальний n = 2501 для ε ≤ 0,01 |
| 4 | `PythonApplication1.py` | Конверсія 80/1000: 95 % і 99 % інтервали Волда і Вілсона |

## Запуск
```
pip install -r requirements.txt
cd PythonApplication1
python PythonApplication1.py
```
Результати виводяться в консоль, графіки зберігаються в `PythonApplication1/graphics/`.

## Структура
```
├── PythonApplication1.sln
├── PythonApplication1/
│   ├── PythonApplication1.py
│   ├── block2_variants.py
│   └── graphics/
├── report/
│   └── PR13-14_Report_Kovalov_Volodymyr.pdf
├── README.md
├── requirements.txt
└── .gitignore
```
