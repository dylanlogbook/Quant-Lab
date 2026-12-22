def calc_breakeven(rr_ratio):
    be = 1 / (rr_ratio + 1)
    print("Breakeven:", round(be, 3))


calc_breakeven(rr_ratio=3)
calc_breakeven(rr_ratio=1.5)
calc_breakeven(rr_ratio=4)
