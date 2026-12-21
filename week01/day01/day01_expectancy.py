win_rate = 0.4
win_amount = 15
loss_amount = 5
loss_rate = 1 - win_rate
cost = 3
print("Loss rate :", loss_rate)

rr_ratio = win_amount / loss_amount
breakeven_wr = (1 / (rr_ratio + 1))
print("RR Ratio :", rr_ratio)
print("Breakeven Ratio :", breakeven_wr)

gross_ev = (win_rate * win_amount) - (loss_rate * loss_amount)
net_ev = gross_ev - cost
print("Gross Expected Value :", gross_ev)
print("Net Expected Value :", net_ev)
