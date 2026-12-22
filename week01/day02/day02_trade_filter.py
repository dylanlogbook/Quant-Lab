# BAGIAN 1: MEMBUAT MESIN (def) - cukup 1 kali, pakai NAMA LABEL (bukan angka)
def analyze_trade(name, win_rate, win_amount, loss_amount, cost):
    # Validasi anti silent bug
    if win_rate < 0 or win_rate > 1:
        print(name, "-> ERROR: win_rate harus antara 0 dan 1!")
        return
    if loss_amount <= 0:
        print(name, "-> ERROR: loss_amount harus di atas 0!")
        return

    # Hitung EV
    loss_rate = 1 - win_rate
    gross_ev = (win_rate * win_amount) - (loss_rate * loss_amount)
    net_ev = round(gross_ev - cost, 2)

    # Keputusan
    if net_ev > 0.1:
        decision = "TAKE TRADE"
    elif net_ev == 0:
        decision = "BREAKEVEN - SKIP"
    else:
        decision = "SKIP"

    print(name, "| Net EV:", net_ev, "| Keputusan:", decision)


# BAGIAN 2: MEMAKAI MESIN (TANPA kata def) - masukkan ANGKA ASLI berkali-kali
analyze_trade("BULLISH", 0.4, 1000, 200, 10)
analyze_trade("SIDEWAYS", 0.4, 1000, 0, 10)
analyze_trade("BEARISH", 0.1, 100, 20, 10)
analyze_trade("TYPO TEST", 40, 100, 20, 10)
