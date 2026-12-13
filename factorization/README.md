# Алгоритмы факторизации.

В файле [utils.py](utils.py) представлены вспомогательные функции: генерация простых чисел, проверка на гладкость, нахождение ядра матрицы и линейных зависимостей над полем `GF(2)`.

В файле [cipolla.py](cipolla.py) представлен алгоритм Чипполы из [прошлой лабораторной работы](../cipolla/README.md) (используется в методе квадратичного решета).

Реализации алгоритмов факторизации:
- [trial_division.py](trial_division.py) — метод пробных делений;
- [fermat.py](fermat.py) — метод Ферма;
- [rho_pollard.py](rho_pollard.py) — ρ-метод Полларда;
- [p_minus_one.py](p_minus_one.py) — `(p - 1)`-метод Полларда;
- [p_plus_one.py](p_plus_one.py) — `(p + 1)`-метод Уильямса;
- [dixon.py](dixon.py) — метод Диксона;
- [quadratic_sieve.py](quadratic_sieve.py) — метод квадратичного решета.

Примеры использования и проверка корректности находятся внутри файлов с алгоритмами (в блоке `if __name__ == "__main__"`).

Зависимости (для методов Диксона и квадратичного решета):

```bash
pip install galois
```

Запуск программ:

```bash
python trial_division.py
python fermat.py
python rho_pollard.py
python p_minus_one.py
python p_plus_one.py
python dixon.py
python quadratic_sieve.py
```
