def main():
    n = int(input())
    cities = [tuple(map(int, input().split())) for _ in range(n)]
    cities_set = set(cities)
    xs = sorted([city[0] for city in cities])
    ys = sorted([city[1] for city in cities])
    x_med = xs[n // 2]
    y_med = ys[n // 2]
    if (x_med, y_med) not in cities_set:
        print(x_med, y_med)
        return
    shift = n // 2 + 1
    cities_candidates = (
        (cx, cy)
        for cx in range(x_med - shift, x_med + shift + 1)
        for cy in range(y_med - shift, y_med + shift + 1)
        if (cx, cy) not in cities_set
    )
    best_x, best_y = min(
        cities_candidates,
        key=lambda p: sum(abs(p[0] - cx) + abs(p[1] - cy) for cx, cy in cities)
    )
    print(best_x, best_y)


if __name__ == '__main__':
    main()
