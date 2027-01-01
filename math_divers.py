import asyncio


def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

def show_fib(gear: int):
    print("->", end=" ")
    for i in range(gear):
        if i < gear - 1:
            print(f"{fib(i)} -", end=" ")
        else:
            print(f"{fib(i)} <-")


def kaprekar_algo(n: int) -> tuple[str, int]:
    # Exemple minimal à remplacer par ta logique exacte
    s = f"{n}"
    dec = f"0{len(s)}" if len(s) < 10 else f"{len(s)}"

    high = int("".join(sorted(s, reverse=True)))
    low = int("".join(sorted(s)))
    nxt = high - low

    return f"{high:{dec}d} - {low:{dec}d} = {nxt:{dec}d}", nxt


async def show_result(initial_value: int, delay: float = 1.0) -> None:
    result = initial_value
    seen: set[int] = set()

    while True:
        display, next_result = kaprekar_algo(result)
        print(display)

        if next_result == result or next_result in seen:
            break

        seen.add(next_result)
        result = next_result
        await asyncio.sleep(delay)


if __name__ == "__main__":
    print("Suite de Fibonacci\n")
    gear = int(input("Combien de tour pour la suite --> "))
    show_fib(gear)
    print("\nConstante de Kaprekar\n")
    nb = int(input("Entrez un nombre à tester --> "))
    asyncio.run(show_result(nb))
