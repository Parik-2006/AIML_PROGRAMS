# HILL CLIMBING ALGORITHM
def hill_climbing(func, start, step = 0.01, max_iter = 1000):
    x = start
    for _ in range(max_iter):
        fx = func(x)
        fx_positive = func(x + step)
        fx_negative = func(x - step)

        if fx_positive > fx and fx_positive >= fx_negative:
            x += step
        elif fx_negative > fx and fx_negative > fx_positive:
            x -= step
        else:
            break
    return x, func(x)

if __name__ == "__main__":
    while True:
        try:
            func_str = input("Enter function of x:")
            func = eval(f"Lambda x: {func_str}")
            func(0)
            break
        except Exception as e:
            print(f"Invalid Function!! Error:{e}")

    while True:
        try:
            start = float(input("Enter Start Value:"))
            break
        except ValueError:
            print("Invalid Number")

    max_x, max_val = hill_climbing(func, start)
    print(f"Maxima: {max_x}")
    print(f"Maximum Value: {max_val}")
            
    