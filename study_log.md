# Quant Lab — Study State & Error Log

- **Goal:** Quant Trader & Quant Developer (\$0 → \$100)
- **Baseline:** Math 2/5 | Coding 0/5 | Trading 5/5 | 2 jam/hari
- **Current Progress:** Fase 1 — Minggu 1, Hari 1 **SELESAI** → Berikutnya: **Hari 2** (2026-12-22)

## Progress Hari 1 (2026-12-21)
- **Math Core:** Expected Value (`EV = p*W - (1-p)*L - c`), *Breakeven Win Rate* (`1 / (R + 1)`), pengaruh biaya eksekusi pada EV bersih.
- **Python Lab:** [day01_expectancy.py](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Lab/week01/day01/day01_expectancy.py) — variabel, tipe data, aritmetika, `print()`, membaca `SyntaxError`, kesadaran *silent bug* vs *crash*.
- **Skill Map Hari 1:**
  - `Intuisi frekuensi (N percobaan)`: 3/5
  - `Definisi & rumus Expected Value`: 3/5
  - `Breakeven Win Rate & Asimetri R:R`: 2/5
  - `EV multi-skenario & biaya trading`: 2/5
  - `Python Dasar (variabel, aritmetika, print)`: 2/5

## Spaced Review Queue
- **[H+1 — 2026-12-22]** Uji tanpa catatan: rumus `EV`, *breakeven win rate* `1 / (R + 1)` untuk R:R baru, dan 3 aturan sintaks Python (1 variabel/baris, `snake_case` tanpa spasi, kurung `print()`).
- **[H+3 — 2026-12-24]** Hitung cepat *net EV* dengan fee/slippage + *breakeven win rate* di kepala.
- **[H+7 — 2026-12-28]** Audit mini skrip Python untuk *silent bugs* (`win_rate > 1`, `loss_amount <= 0`).
- **[H+21 — 2027-01-11]** Gabungkan *EV* dengan *Kelly Criterion* dan simulasi Monte Carlo.

## Error & Misconception Log
| Tanggal | Topik | Miskonsepsi / Kesalahan | Model Mental yang Benar | Status Review |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-21 | Expected Value | Membagi profit dengan win rate (`300 / 40%`) atau `p / (W*L)` dan melupakan sisi rugi | `EV = p*W - (1-p)*L`: rata-rata tertimbang semua kemungkinan (menang & kalah) | H+1 (2026-12-22) |
| 2026-12-21 | Breakeven Win Rate | Mengira R:R `3:1` butuh `1/3 = 33%` | 1 menang menutup 3 kalah → 1 dari `3+1 = 4` trade = `1/(R+1) = 25%` | H+1 (2026-12-22) |
| 2026-12-21 | Python Syntax | Menulis banyak variabel dalam 1 baris dengan koma, kurung `print()` berlebih, dan spasi di nama variabel (`net ev`) | 1 variabel per baris, kurung `print(...)` sekali di luar, pakai underscore (`net_ev`) | H+1 (2026-12-22) |
| 2026-12-21 | Bug Audit | Mengira `loss_amount = 0` error karena EV=0, dan `win_rate = 40` adalah 400% | `loss_amount = 0` → `ZeroDivisionError` di `win_amount / loss_amount`; `40` = 4.000% (*silent bug*) | H+1 (2026-12-22) |
