# Quant Lab — Study State & Error Log

- **Goal:** Quant Trader & Quant Developer (\$0 → \$100)
- **Baseline:** Math 2/5 | Coding 0/5 | Trading 5/5 | 2 jam/hari
- **Current Progress:** Fase 1 — Minggu 1, Hari 2 **SELESAI** → Berikutnya: **Hari 3** (2026-12-23)

## Progress Hari 2 (2026-12-22)
- **Spaced Review H+1:** Lulus 100% tanpa catatan untuk `EV`, `Net EV`, dan `Breakeven Win Rate`.
- **Math Core:** *Conditional Probability* ($P(A \mid B)$), *Base Rate Fallacy*, metode frekuensi 1.000 setup (*Bayes' Theorem*), serta integrasi *Bayes + EV* untuk membedakan *regime* *choppy* vs *trending*.
- **Python Lab:**
  - [day02_trade_filter.py](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Lab/week01/day02/day02_trade_filter.py) — `if / elif / else`, fungsi `def`, `return` untuk validasi anti *silent bug*, dan `round()`.
  - [day02_breakeven.py](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Lab/week01/day02/day02_breakeven.py) — fungsi mini mandiri `calc_breakeven(rr_ratio)` + *keyword arguments*.
- **Skill Map Saat Ini:**
  - `Definisi & rumus Expected Value`: 4/5 *(independent!)*
  - `Breakeven Win Rate & Asimetri R:R`: 3/5
  - `Conditional Probability & Metode 1.000 Setup (Bayes)`: 3/5
  - `Gabung Bayes + EV (keputusan trade)`: 3/5
  - `Python Dasar (variabel, aritmetika, print, if/elif/else, def)`: 2.5/5

## Progress Hari 1 (2026-12-21)
- **Math Core:** Expected Value (`EV = p*W - (1-p)*L - c`), *Breakeven Win Rate* (`1 / (R + 1)`), pengaruh biaya eksekusi pada EV bersih.
- **Python Lab:** [day01_expectancy.py](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Lab/week01/day01/day01_expectancy.py) — variabel, tipe data, aritmetika, `print()`, membaca `SyntaxError`, kesadaran *silent bug* vs *crash*.

## Spaced Review Queue
- **[H+1 — 2026-12-23]** Uji tanpa catatan: hitung Bayes cepat (1.000 setup) untuk kasus baru + tulis fungsi `def` mini dengan `if/else` dan `return` tanpa salah indentasi/`else:`.
- **[H+3 — 2026-12-24]** Hitung cepat *net EV* dengan fee/slippage + *breakeven win rate* di kepala.
- **[H+7 — 2026-12-28]** Audit mini skrip Python untuk *silent bugs* (`win_rate > 1`, `loss_amount <= 0`, float `== 0`).
- **[H+21 — 2027-01-11]** Gabungkan *EV*, *Bayes*, dan *Kelly Criterion* dalam simulasi Monte Carlo.

## Error & Misconception Log
| Tanggal | Topik | Miskonsepsi / Kesalahan | Model Mental yang Benar | Status Review |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-21 | Expected Value | Membagi profit dengan win rate (`300 / 40%`) atau `p / (W*L)` | `EV = p*W - (1-p)*L`: rata-rata tertimbang menang & kalah | **Lulus H+1** (H+3: 12-24) |
| 2026-12-21 | Breakeven Win Rate | Mengira R:R `3:1` butuh `1/3 = 33%` | 1 menang menutup 3 kalah → `1/(R+1) = 25%` | **Lulus H+1** (H+3: 12-24) |
| 2026-12-21 | Python Syntax | Banyak variabel 1 baris, kurung `print()` berlebih, spasi di nama variabel | 1 variabel/baris, kurung `print(...)` sekali di luar, pakai `snake_case` | **Sebagian lulus** (cek kurung `print` lagi H+1) |
| 2026-12-22 | Conditional Prob | Mengira `80` sinyal BUY benar = `80%`, lupa membagi total semua sinyal BUY | `P(Breakout \| BUY) = BUY Benar / (BUY Benar + BUY Palsu)` | H+1 (2026-12-23) |
| 2026-12-22 | Python `else` | Menulis kondisi setelah `else` (`else net_ev < 0:`) | `else:` tidak boleh diberi kondisi; pakai `elif` jika ada syarat | H+1 (2026-12-23) |
| 2026-12-22 | Python `def` | Memasukkan angka asli ke `def` & menyalin `def` 3x, lupa `:` / indentasi 8 spasi, typo nama fungsi | `def` dibuat 1x pakai nama label; panggil berkali-kali di luar `def` dengan angka asli & ejaan persis | H+1 (2026-12-23) |
