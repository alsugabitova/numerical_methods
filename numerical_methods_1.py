from time import perf_counter

def count_naive(a: int, b: int, c: int) -> int:
    if b < 2:
        raise ValueError("b должно быть не меньше 2")

    if not (0 <= a < b) or not (0 <= c < b):
        raise ValueError("a и c должны находиться в диапазоне от 0 до b-1")

    count = 0

    for y in range(b):
        result = 1

        for i in range(y):
            result = (result * a) % b

        if result == c:
            count += 1

    return count

def count_fastpow(a: int, b: int, c: int) -> int:
    if b < 2:
        raise ValueError("b должно быть не меньше 2")

    if not (0 <= a < b) or not (0 <= c < b):
        raise ValueError("a и c должны находиться в диапазоне от 0 до b-1")

    count = 0

    for y in range(b):
        result = pow(a, y, b)

        if result == c:
            count += 1

    return count

def count_iter(a: int, b: int, c: int) -> int:
    if b < 2:
        raise ValueError("b должно быть не меньше 2")

    if not (0 <= a < b) or not (0 <= c < b):
        raise ValueError("a и c должны находиться в диапазоне от 0 до b-1")

    count = 0
    result = 1

    for y in range(b):
        if result == c:
            count += 1

        result = (result * a) % b

    return count
#Проверка, что для всех точек из проверочной таблицы три функции дают одинаковый ответ(пункт 4). В приведенной таблице строки 3 и 4 ошибочны
test_cases = [
    (2, 7, 4, 2),
    (2, 7, 3, 0),
    (3, 11, 1, 3),
    (0, 7, 0, 6),
    (0, 7, 1, 1),
]

print(
   f"{'a':<5}"
   f"{'b':<5}"
   f"{'c':<5}"
   f"{'count_naive':<18}"
   f"{'count_fastpow':<20}"
   f"{'count_iter':<15}")

for a, b, c, expected in test_cases:
    naive = count_naive(a, b, c)
    fast = count_fastpow(a, b, c)
    iterative = count_iter(a, b, c)
    if not (naive == fast == iterative == expected):
        raise AssertionError(f"Для {(a, b, c)} ожидалось {expected}")
    print(
        f"{a:<5}"
        f"{b:<5}"
        f"{c:<5}"
        f"{naive:<18}"
        f"{fast:<20}"
        f"{iterative:<15}"
    )
#Пункт 6
b = [100, 300, 1000, 3000, 10**4]
a = 2
c = 1
print(
   f"{'b':<5} | "
   f"{'count_naive':<18} | "
   f"{'count_fastpow':<18} | "
   f"{'count_iter':<18}")

print("-" * 65)
for i in b:
    start_naive = perf_counter()
    result0 = count_naive(a, i, c)
    end_naive = perf_counter()
    time_naive = end_naive - start_naive

    start_fastpow = perf_counter()
    result1 = count_fastpow(a, i, c)
    end_fastpow = perf_counter()
    time_fastpow = end_fastpow - start_fastpow

    start_iter = perf_counter()
    result2 = count_iter(a, i, c)
    end_iter = perf_counter()
    time_iter = end_iter - start_iter

    print(f"{i:<5} | {time_naive:<18.6f} | {time_fastpow:<18.6f} | {time_iter:<18.6f}")


print("\n7.2.1. Возмущение c на +1")
a = (2, 3, 5)
b = (7, 11, 13, 17)

print(f"{'a':<3} | {'b':<3} | {'c':<3} | {'N(a,b,c)':<10} | {'N(a,b,(c+1)%b)':<18} | {'Скачок (разница)':<15}")
print("-" * 85)

for b0 in b:
    for a0 in a:
        for c in range(b0):
            n1 = count_iter(a0, b0, c)
            n2 = count_iter(a0, b0, (c + 1) % b0)
            print(f"{a0:<3} | {b0:<3} | {c:<3} | {n1:<10} | {n2:<18} | {abs(n1 - n2):<15}")


print("=" * 100)
print("7.2.2. Возмущение a на ±1")
print("=" * 100)
print(
    f"{'a':<3} | {'b':<3} | {'c':<3} | {'N(a,b,c)':<10} | {'N((a-1)%b, b, c)':<18} | {'N((a+1)%b, b, c)':<18} | {'|Δ-|':<4} | {'|Δ+|':<4}")
print("-" * 100)

for b0 in b:
    for a0 in a:
        for c0 in range(b0):
            n_orig = count_iter(a0, b0, c0)
            n_minus = count_iter((a0 - 1) % b0, b0, c0)
            n_plus = count_iter((a0 + 1) % b0, b0, c0)
            delta_minus = abs(n_orig - n_minus)
            delta_plus = abs(n_orig - n_plus)
            print(
                f"{a0:<3} | {b0:<3} | {c0:<3} | {n_orig:<10} | {n_minus:<18} | {n_plus:<18} | {delta_minus:<4} | {delta_plus:<4}")

print("\n" + "=" * 115)
print("7.2.2. Возмущение b на ±1")
print("=" * 115)
print(
    f"{'a':<3} | {'b':<3} | {'c':<3} | {'N(a,b,c)':<10} | {'N(a%b-, b-, c%b-)':<20} | {'N(a%b+, b+, c%b+)':<20} | {'|Δ-|':<4} | {'|Δ+|':<4}")
print("-" * 115)

for b0 in b:
    for a0 in a:
        for c0 in range(b0):
            n_orig = count_iter(a0, b0, c0)
            b_minus = b0 - 1
            if b_minus >= 2:
                a_new_minus = a0 % b_minus
                c_new_minus = c0 % b_minus
                n_minus = count_iter(a_new_minus, b_minus, c_new_minus)
                delta_minus = abs(n_orig - n_minus)
            else:
                n_minus = "N/A"
                delta_minus = 0
            b_plus = b0 + 1
            a_new_plus = a0 % b_plus
            c_new_plus = c0 % b_plus
            n_plus = count_iter(a_new_plus, b_plus, c_new_plus)
            delta_plus = abs(n_orig - n_plus)
            print(
                f"{a0:<3} | {b0:<3} | {c0:<3} | {n_orig:<10} | {str(n_minus):<20} | {n_plus:<20} | {delta_minus:<4} | {delta_plus:<4}")

def neighbors(p):
    a, b, c = p

    yield "a-1", ((a - 1) % b, b, c)
    yield "a+1", ((a + 1) % b, b, c)

    b_minus = b - 1
    if b_minus >= 2:
        yield "b-1", (a % b_minus, b_minus, c % b_minus)

    b_plus = b + 1
    yield "b+1", (a % b_plus, b_plus, c % b_plus)

    yield "c-1", (a, b, (c - 1) % b)
    yield "c+1", (a, b, (c + 1) % b)


def sensitivity(p, neighbor, n_original):
    a, b, c = p
    a_new, b_new, c_new = neighbor

    input_change = max(
        abs(a_new - a) / max(abs(a), 1),
        abs(b_new - b) / max(abs(b), 1),
        abs(c_new - c) / max(abs(c), 1),
    )

    n_new = count_iter(a_new, b_new, c_new)
    output_change = abs(n_new - n_original) / max(n_original, 1)

    if input_change == 0:
        return None
    return output_change / input_change

points = [
    (2, 7, 3), (2, 7, 4), (2, 7, 5),
    (3, 11, 0), (3, 11, 1), (5, 11, 1),
    (5, 13, 0), (5, 13, 1),
    (2, 17, 1), (3, 17, 5),
]

columns = ["a-1", "a+1", "b-1", "b+1", "c-1", "c+1"]

print("\n7.2.3. Чувствительность в десяти точках")
print("Точка        | N |   a-1 |   a+1 |   b-1 |   b+1 |   c-1 |   c+1 | kappa")

for p in points:
    a, b, c = p
    n_original = count_iter(a, b, c)

    values = {}
    for label, neighbor in neighbors(p):
        value = sensitivity(p, neighbor, n_original)
        if value is not None:
            values[label] = value

    kappa = max(values.values(), default=0)

    cells = []
    for label in columns:
        if label in values:
            cells.append(f"{values[label]:5.2f}")
        else:
            cells.append("  —  ")

    print(f"{str(p):12} | {n_original:1} | {' | '.join(cells)} | {kappa:5.2f}")

print("\n7.2.4. Переходы от N = 0 к N > 0")
print("p | p' | N(p) | N(p') | Строгая S | Регуляризованная S")
for point in [(2, 7, 3), (3, 11, 0), (5, 13, 0)]:
    a, b, c = point
    neighbor = (a, b, (c + 1) % b)
    n_original = count_iter(a, b, c)
    a_new, b_new, c_new = neighbor
    n_new = count_iter(a_new, b_new, c_new)
    if n_original != 0 or n_new <= 0:
        raise AssertionError(f"В точке {point} не получен переход из нуля")
    s = sensitivity(point, neighbor, n_original)
    print(f"{point} | {neighbor} | {n_original} | {n_new} | +∞ | {s:g}")

print("\n7.2.5. Перебор при 2 <= b <= 50")
all_counts = []
moduli = []
changed_shares = []

zero_count = 0
multiple_count = 0
max_kappa = 0
max_point = None
stable_point = None

for b in range(2, 51):
    changed_count = 0

    for a in range(b):
        for c in range(b):
            point = (a, b, c)
            n_original = count_iter(a, b, c)
            all_counts.append(n_original)

            if n_original == 0:
                zero_count += 1
            if n_original >= 2:
                multiple_count += 1

            kappa = 0
            for label, neighbor in neighbors(point):
                s = sensitivity(point, neighbor, n_original)
                if s is not None:
                    kappa = max(kappa, s)

            if kappa > 0:
                changed_count += 1

            if kappa > max_kappa:
                max_kappa = kappa
                max_point = point

            if b > 2 and kappa == 0 and stable_point is None:
                stable_point = point

    moduli.append(b)
    changed_shares.append(changed_count / (b * b))

print("Число решений N\tКоличество точек")

for n in range(max(all_counts) + 1):
    frequency = all_counts.count(n)
    print(f"{n}\t{frequency}")

print("Всего точек:", len(all_counts))
print("Точек с N = 0:", zero_count)
print("Точек с N >= 2:", multiple_count)
print("Максимум kappa:", max_kappa, "в точке", max_point)
print("Устойчивая точка:", stable_point)

print()
print("Модуль b\tДоля точек, где меняется N")

for i in range(len(moduli)):
    b = moduli[i]
    share = changed_shares[i]
    share_text = f"{share:.6f}".replace(".", ",")
    print(f"{b}\t{share_text}")


K = 500
TIME_LIMIT = 60
BENCHMARK_MODULI = (10**3, 10**5, 10**7, 10**9, 10**12, 10**15)


def sparse_exponents(b: int) -> set:
    selected_y = set()
    for i in range(K):
        y = i * (b - 1) // (K - 1)
        selected_y.add(y)
    return selected_y


def validate(a: int, b: int, c: int) -> None:
    if b < 2 or not (0 <= a < b and 0 <= c < b):
        raise ValueError("Требуется b >= 2 и 0 <= a, c < b")


def count_sp_naive(a: int, b: int, c: int) -> int:
    return _count_sp_naive(a, b, c)


def _count_sp_naive(a, b, c, deadline=None):
    validate(a, b, c)
    count = 0
    for y in sparse_exponents(b):
        result = 1
        for start in range(0, y, 65_536):
            if deadline is not None and perf_counter() >= deadline:
                raise TimeoutError
            for _ in range(start, min(start + 65_536, y)):
                result = (result * a) % b
        if result == c:
            count += 1
    return count

def count_sp_fastpow(a: int, b: int, c: int) -> int:
    validate(a, b, c)
    count = 0
    for y in sparse_exponents(b):
        if pow(a, y, b) == c:
            count += 1
    return count


def count_sp_iter(a: int, b: int, c: int) -> int:
    return _count_sp_iter(a, b, c)


def _count_sp_iter(a, b, c, deadline=None):
    validate(a, b, c)
    selected_y = sparse_exponents(b)
    count = 0
    result = 1
    for start in range(0, b, 65_536):
        if deadline is not None and perf_counter() >= deadline:
            raise TimeoutError
        for y in range(start, min(start + 65_536, b)):
            if y in selected_y and result == c:
                count += 1
            result = (result * a) % b
    return count


print("8.3.1. Проверка трёх реализаций")
print("a | b | c | naive | fastpow | iter")
cases = [
    (0, 2, 0, 1),
    (0, 2, 1, 1),
    (1, 499, 1, 499),
    (1, 500, 1, 500),
    (0, 1000, 0, 499),
    (0, 1000, 1, 1),
    (3, 1000, 0, 0),
    (1, 100_000, 1, 500),
    (2, 100_000, 1, 1),
    (10, 100_000, 10, 0),
]
for a, b, c, expected in cases:
    naive = count_sp_naive(a, b, c)
    fast = count_sp_fastpow(a, b, c)
    iterative = count_sp_iter(a, b, c)
    if not (naive == fast == iterative):
        raise AssertionError(f"Разные ответы в точке {(a, b, c)}")
    if fast != expected:
        raise AssertionError(f"В точке {(a, b, c)} ожидалось {expected}")
    print(f"{a} | {b} | {c} | {naive} | {fast} | {iterative}", flush=True)

def measure(function, a, b, c, limit=None):
    start = perf_counter()
    if limit is None:
        function(a, b, c)
    else:
        function(a, b, c, start + limit)
    elapsed = perf_counter() - start
    if limit is not None and elapsed >= limit:
        raise TimeoutError
    return elapsed


print("\n8.3.2. Время, секунды, a = 2, c = 1")
print("b | count_sp_naive | count_sp_fastpow | count_sp_iter", flush=True)

a, c = 2, 1

naive_time = 0
naive_operations = 0
iter_time = 0
iter_operations = 0

for b in BENCHMARK_MODULI:
    operations = sum(sparse_exponents(b))
    naive_estimate = 0
    if naive_operations > 0:
        naive_estimate = naive_time * operations / naive_operations

    if naive_estimate >= TIME_LIMIT:
        naive_cell = f"не выполнять (оценка {naive_estimate:.3g} с)"
    else:
        try:
            naive_time = measure(_count_sp_naive, a, b, c, TIME_LIMIT)
            naive_operations = operations
            naive_cell = f"{naive_time:.6f}"
        except TimeoutError:
            naive_cell = f"остановлено по лимиту {TIME_LIMIT} с"
            if naive_estimate > 0:
                naive_cell += f" (прогноз {naive_estimate:.3g} с)"

    fast_times = []
    for _ in range(5):
        fast_times.append(measure(count_sp_fastpow, a, b, c))
    fast_times.sort()
    fast_cell = f"{fast_times[2]:.6f}"

    iter_estimate = 0
    if iter_operations > 0:
        iter_estimate = iter_time * b / iter_operations

    if iter_estimate >= TIME_LIMIT:
        iter_cell = f"не выполнять (оценка {iter_estimate:.3g} с)"
    else:
        try:
            iter_time = measure(_count_sp_iter, a, b, c, TIME_LIMIT)
            iter_operations = b
            iter_cell = f"{iter_time:.6f}"
        except TimeoutError:
            iter_cell = f"остановлено по лимиту {TIME_LIMIT} с"
            if iter_estimate > 0:
                iter_cell += f" (прогноз {iter_estimate:.3g} с)"

    print(f"{b} | {naive_cell} | {fast_cell} | {iter_cell}", flush=True)

def sparse_neighbors(a: int, b: int, c: int) -> list:
    points = [
        ("a-1", (a - 1) % b, b, c),
        ("a+1", (a + 1) % b, b, c),
    ]
    if b > 2:
        points.append(("b-1", a % (b - 1), b - 1, c % (b - 1)))
    points.append(("b+1", a % (b + 1), b + 1, c % (b + 1)))
    points.append(("c-1", a, b, (c - 1) % b))
    points.append(("c+1", a, b, (c + 1) % b))
    return points


print("\n8.3.3. Чувствительность, a = 2, c = 1")
a, c = 2, 1
for b in (10**6, 10**9, 10**12):
    n_original = count_sp_fastpow(a, b, c)
    print(f"p = {(a, b, c)}, N_sp(p) = {n_original}")
    print("Возмущение | N_sp(p') | S")
    kappa = 0.0
    for label, a_new, b_new, c_new in sparse_neighbors(a, b, c):
        n_new = count_sp_fastpow(a_new, b_new, c_new)
        input_change = max(
            abs(a_new - a) / max(abs(a), 1),
            abs(b_new - b) / max(abs(b), 1),
            abs(c_new - c) / max(abs(c), 1),
        )
        if input_change == 0:
            continue
        output_change = abs(n_new - n_original) / max(n_original, 1)
        s = output_change / input_change
        print(f"{label} | {n_new} | {s:.6g}")
        kappa = max(kappa, s)
    print(f"kappa_lab = {kappa:.6g}\n")


b, c = 10**12, 1
print("8.3.4. Проверка утверждения о c = 1")
print("a | N_sp(a, 10^12, 1)")
for a in (0, 1, 2):
    print(f"{a} | {count_sp_fastpow(a, b, c)}")
print("y = 0 подходит для любого a, но при a = 1 подходят все 500 показателей.")




