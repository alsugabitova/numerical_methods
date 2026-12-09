"""Лабораторная работа № 2. Запуск: python numerical_methods_2.py."""

import csv
from decimal import Decimal, localcontext
from math import ceil, sqrt
from pathlib import Path


GRID = "Сетка"
DICHOTOMY = "Дихотомия"
GOLDEN = "Золотое сечение"
FIBONACCI = "Фибоначчи"
METHODS = (GRID, DICHOTOMY, GOLDEN, FIBONACCI)

LEFT, RIGHT = -2.0, 2.0
CENTER, RADIUS = 0.37, 0.4
GOLD_RATIO = (sqrt(5) - 1) / 2
GRID_LIMIT = 100_000

FUNCTIONS = {
    "f1": (lambda x: x, LEFT, LEFT, -2),
    "f2": (lambda x: -x, RIGHT, RIGHT, -2),
    "f3": (lambda x: (x - CENTER) ** 2, CENTER, CENTER, 0),
    "f4": (lambda x: abs(x - CENTER), CENTER, CENTER, 0),
    "f5": (lambda x: (x - CENTER) ** 4, CENTER, CENTER, 0),
    "f6": (lambda x: max(abs(x - CENTER) - RADIUS, 0) ** 2,
           CENTER - RADIUS, CENTER + RADIUS, 0),
    "f0": (lambda x: 1, LEFT, RIGHT, 1),
    "краевой": (lambda x: (x - 2) ** 2, RIGHT, RIGHT, 0),
    "g": (lambda x: min((x - 1.2) ** 2, (x + 0.8) ** 2 + 0.15),
          1.2, 1.2, 0),
}


def value_at(function, x, values):
    if x not in values:
        values[x] = function(x)
    return values[x]


def step(a, b, kind, c=None, d=None, fc=None, fd=None):
    return dict(a=a, b=b, L=b - a, kind=kind, c=c, d=d, fc=fc, fd=fd)


def search_result(function, a, b, values, history, reason, nodes=None):
    x = (a + b) / 2
    fx = value_at(function, x, values)
    return dict(a=a, b=b, length=b - a, x=x, fx=fx, Nf=len(values),
                steps=len(history) - 1, reason=reason, history=history, nodes=nodes)


def grid(function, a, b, eps=None, budget=None):
    if budget is None:
        nodes = ceil((b - a) / eps) + 1
        if nodes + 1 > GRID_LIMIT:
            return dict(a=None, b=None, length=None, x=None, fx=None, Nf=0,
                        steps=0, reason="превышен лимит", history=[], nodes=nodes)

        if (b - a) / (nodes - 1) >= eps and nodes + 2 <= GRID_LIMIT:
            nodes += 1
    else:
        nodes = budget - 1

    values = {}
    value_at(function, a, values)
    value_at(function, b, values)
    h = (b - a) / (nodes - 1)
    points = []
    best = 0
    for i in range(nodes):
        x = b if i == nodes - 1 else a + i * h
        points.append(x)
        if value_at(function, x, values) < values[points[best]]:
            best = i

    lo = points[max(0, best - 1)]
    hi = points[min(nodes - 1, best + 1)]
    history = [step(a, b, "начало"), step(lo, hi, GRID)]
    history[-1]["grid_start"] = a
    history[-1]["grid_end"] = b
    history[-1]["grid_nodes"] = nodes
    history[-1]["probes"] = [(x, values[x]) for x in points]

    if budget is not None:
        reason = "бюджет"
    elif hi - lo <= 2 * eps:
        reason = "точность"
    else:
        reason = "округление"
    return search_result(function, lo, hi, values, history, reason, nodes)


def fibonacci_numbers(length, eps, budget):
    numbers = [0, 1, 1, 2, 3]
    if budget is None:
        shift = eps / 1000
        while length / numbers[-1] + shift > 2 * eps:
            numbers.append(numbers[-1] + numbers[-2])
    else:
        while len(numbers) - 1 < budget - 2:
            numbers.append(numbers[-1] + numbers[-2])
    return numbers


def sequential(method, function, a, b, eps=None, budget=None):
    values = {}
    value_at(function, a, values)
    value_at(function, b, values)
    history = [step(a, b, "начало")]
    delta = eps / 4 if eps is not None else 1e-8
    saved_c = saved_d = None

    if method == FIBONACCI:
        numbers = fibonacci_numbers(b - a, eps, budget)
        m = len(numbers) - 1

    while True:
        length = b - a
        if eps is not None and length <= 2 * eps:
            reason = "точность"
            break

        kind = method
        if method == DICHOTOMY:
            middle = (a + b) / 2
            c, d = middle - delta, middle + delta
        elif method == GOLDEN:
            c, d = b - GOLD_RATIO * length, a + GOLD_RATIO * length
        elif m > 3:
            c = a + length * (numbers[m - 2] / numbers[m])
            d = a + length * (numbers[m - 1] / numbers[m])
        elif m == 3:
            c = saved_c if saved_c is not None else saved_d
            shift = length / 1000 if eps is None else min(length, eps) / 1000
            d = c + shift
            kind = "Фибоначчи: последний шаг"
        else:
            reason = "бюджет" if budget is not None else "округление"
            break

        if method != DICHOTOMY and kind == method:
            if saved_c is not None:
                c = saved_c
            if saved_d is not None:
                d = saved_d

        if not a < c < d < b:
            reason = "округление"
            break
        if budget is not None:
            new_calls = int(c not in values) + int(d not in values)
            if len(values) + new_calls + 1 > budget:
                reason = "бюджет"
                break

        fc = value_at(function, c, values)
        fd = value_at(function, d, values)
        if fc <= fd:
            b = d
            saved_c, saved_d = None, c
        else:
            a = c
            saved_c, saved_d = d, None
        history.append(step(a, b, kind, c, d, fc, fd))
        if method == FIBONACCI:
            m -= 1

    return search_result(function, a, b, values, history, reason)


def solve(method, function, a, b, eps=None, budget=None):
    if method == GRID:
        return grid(function, a, b, eps, budget)
    return sequential(method, function, a, b, eps, budget)


def save_history(histories, history, description, grid_writer):
    for k, entry in enumerate(history):
        row = {key: value for key, value in entry.items() if key != "probes"}

        for key in ("grid_start", "grid_end", "grid_nodes"):
            row.setdefault(key, None)
        histories.append(dict(**description, k=k, **row))
        if grid_writer is not None and "probes" in entry:
            for x, fx in entry["probes"]:
                grid_writer.writerow(dict(**description, x=x, fx=fx))


def first_changed_comparison(history):

    with localcontext() as context:
        context.prec = 80
        center = Decimal("0.37")
        for i, entry in enumerate(history[1:], start=1):
            left = abs(Decimal.from_float(entry["c"]) - center)
            right = abs(Decimal.from_float(entry["d"]) - center)
            if (left <= right) != (entry["fc"] <= entry["fd"]):
                return i, entry["c"], entry["d"], entry["fc"], entry["fd"]
    return None


def experiment(grid_writer=None):
    rows, histories, scaling = [], [], []

    def run(section, name, method, eps=None, budget=None, a=LEFT, b=RIGHT):
        function, minimum_left, minimum_right, minimum = FUNCTIONS[name]
        result = solve(method, function, a, b, eps, budget)
        description = dict(section=section, f=name, method=method, eps=eps,
                           budget=budget, left=a, right=b)
        save_history(histories, result.pop("history"), description, grid_writer)
        x = result["x"]
        ex = ef = None
        if x is not None:
            ex = max(minimum_left - x, x - minimum_right, 0)
            ef = result["fx"] - minimum
        rows.append(dict(**description, Ex=ex, Ef=ef, **result))

    for method in METHODS[1:]:
        run("3", "f3", method, eps=1e-4)

    for name in ("f1", "f2", "f3", "f4", "f5", "f6", "f0", "краевой"):
        tolerances = (1e-4,) if name in ("f0", "краевой") else (1e-2, 1e-4, 1e-6)
        for eps in tolerances:
            for method in METHODS:
                run("4.2", name, method, eps=eps)

    for name in ("f3", "f6"):
        for budget in (10, 20, 40):
            for method in METHODS:
                run("4.3", name, method, budget=budget)

    for a in (LEFT, 0.5):
        for method in METHODS:
            run("5", "g", method, eps=1e-4, a=a)

    for name in ("f3", "f5"):
        function = FUNCTIONS[name][0]
        for scale in (1e-12, 1, 1e12):
            for offset in (0, 1e16):
                def shifted(x):
                    return scale * function(x) + offset

                result = solve(GOLDEN, shifted, LEFT, RIGHT, eps=1e-6)
                description = dict(section="6", f=name, method=GOLDEN, eps=1e-6,
                                   budget=None, left=LEFT, right=RIGHT)
                history = result.pop("history")
                save_history(histories, history, dict(**description, scale=scale, offset=offset), None)
                x = result["x"]
                scaling.append(dict(f=name, A=scale, B=offset, Ex=abs(x - CENTER),
                                    Ef_original=function(x),
                                    first_changed=first_changed_comparison(history), **result))
    return rows, histories, scaling


def save_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), restval="")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    with (folder / "grid_probes.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        columns = ["section", "f", "method", "eps", "budget", "left", "right", "x", "fx"]
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        rows, histories, scaling = experiment(writer)

    for name, data in (("results", rows), ("history", histories), ("scaling", scaling)):
        if name == "history":
            for row in data:
                row.setdefault("scale", None)
                row.setdefault("offset", None)
        save_csv(folder / (name + ".csv"), data)
    print(f"Готово. Запусков: {len(rows)}. Опытов с масштабированием: {len(scaling)}.")
