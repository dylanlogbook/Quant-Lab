# CURRICULUM — Quant Trader & Developer ($0 → $100)

Kurikulum resmi **24 minggu (6 bulan, 2 jam/hari)** untuk membangun, mengaudit, dan menjalankan algo trading sendiri di Python + AI — dari nol coding sampai DFM Algo v2 berjalan di paper trading.

> [!NOTE]
> **Restart dari Hari 1 (2026-12-24).** Run baru dimulai bersih dari Hari 1. Progres lama (Day 1–2 & sebagian Day 3) tetap tersimpan sebagai arsip di git history, bukan bagian dari kalender aktif ini.
>
> Dokumen ini menggantikan blueprint lama sebagai acuan utama.

## Profil & Kendala
- **Baseline:** Math/Probabilitas **2/5** · Coding (Python/C++) **0/5** · Trading/Finansial **5/5** (strategi SMC/Fibonacci sendiri: **DFM**)
- **Target:** Quant Trader & Developer — mampu membangun, mengaudit, dan menjalankan algo trading sendiri
- **Ritme:** 2 jam/hari, 24 minggu
- **Kendala:** 100% gratis (Rp 0) — hanya tools open-source, materi lokal, data/paper trading gratis

## Prinsip Belajar
1. **Trading-first bridge** — setiap konsep math & coding memakai contoh trading nyata (EV, breakeven, sizing, losing streak, drawdown, biaya per-sisi, backtest).
2. **Socratic** — 1 pertanyaan per giliran, tanpa bocoran jawaban; kamu menalar sendiri.
3. **Active recall & spaced repetition** — uji tanpa catatan di H+1, H+3, H+7, H+21.
4. **Feynman close** — tutup tiap hari dengan menjelaskan inti dalam bahasa sederhana.
5. **Deliberate coding** — tulis, jalankan, audit sendiri (fokus: silent bug, look-ahead bias, edge case).
6. **Bebas biaya** — Python 3.12, VS Code, Git/GitHub, library standar + NumPy/Pandas/Matplotlib/SciPy/statsmodels/scikit-learn/pytest, data publik/CSV gratis, paper trading demo gratis.
7. **DFM sebagai laboratorium** — aturan strategi sendiri (komoditas, fractal pivot, fib 0.382–0.618, FVG overlap, TP1 1.272 partial 50% → BE, TP2 1.618, biaya per-sisi) diuji objektif, termasuk vs level fib acak (placebo).

## Protokol Harian (2 Jam)
| Blok | Durasi | Isi |
| :--- | :---: | :--- |
| **Spaced Review** | 15 mnt | Recall H-1/H-3/H-7/H-21 tanpa catatan |
| **Math / Quant Core** | 40 mnt | Konsep baru, Socratic, turunkan sendiri |
| **Python Lab** | 55 mnt | Tulis, run, audit kode (trading-first) |
| **Feynman Close** | 10 mnt | Ringkas 3 kalimat + update `study_log.md` |

Kalender review tiap konsep: **H+1 → H+3 → H+7 → H+21**. Minggu berakhir dengan **Gerbang Minggu** (cek lulus sebelum lanjut).

## Peta 5 Fase & Milestone
| Fase | Minggu | Hari | Fokus | Capstone / Hasil Nyata | Gerbang |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **1. Fondasi Edge** | 1–4 | 1–28 | Python dari nol + probabilitas & EV | **Edge & Risk Simulator** (CLI, 10.000 jalur equity, Kelly vs fixed fraction) | Tulis simulator 1.000 trade dari memori + 5 soal EV/probabilitas |
| **2. Data & Backtest** | 5–9 | 29–63 | NumPy/Pandas, aturan DFM, backtest jujur | **DFM Backtest v1** di komoditas (GC/SI/HG/CL) + placebo fib acak | Backtest v1 jalan, trade log terverifikasi, bebas look-ahead |
| **3. Validasi & Regime** | 10–13 | 64–91 | Uji statistik, time series, volatilitas/regime | **DFM Robustness Report** (placebo, bootstrap, biaya, regime, walk-forward) | Laporan lengkap + kesimpulan jujur soal edge |
| **4. Derivatif & Risiko** | 14–17 | 92–119 | Opsi, Black-Scholes, Monte Carlo, VaR/CVaR | **Pricing & Risk Module** | Invarian opsi lolos + VaR lolos Kupiec |
| **5. Eksekusi, ML & Produksi** | 18–24 | 120–168 | Microstructure, ML, C++, paper trading | **DFM Algo v2 (Paper Trading)** | Paper/replay jalan + audit lulus + mock interview |

**Timeline singkat:**
- **Hari 28 (Minggu 4):** Capstone Fase 1 — Edge & Risk Simulator
- **Hari 63 (Minggu 9):** **Algo v1** — DFM Backtest v1 (komoditas, fee/slippage, tanpa look-ahead)
- **Hari 91 (Minggu 13):** DFM Robustness Report
- **Hari 119 (Minggu 17):** Pricing & Risk Module
- **Hari 161 (Minggu 23):** **Algo v2** — DFM Paper Trading Bot
- **Hari 168 (Minggu 24):** Graduasi

---

## Fase 1 (Minggu 1–4): Python dari Nol + Probabilitas & Edge
*Tujuan: menerjemahkan logika trading ke skrip Python bersih dan menghitung edge secara matematis.*

### Tabel Harian — Hari 1–28
| Hari | Math / Quant Core (40m) | Python Lab (55m) | Output / Artefak |
| :---: | :--- | :--- | :--- |
| **1** | Expected value & payoff asymmetry (`EV = p·W − (1−p)·L`) | Variabel, angka, string, operasi aritmetika, `print()` | `week01/day01/day01_expectancy.py` — kalkulator expectancy |
| **2** | Breakeven win rate, R:R, biaya eksekusi (net EV) | Tipe data & konversi, f-string | `week01/day02/` — kalkulator breakeven + net EV |
| **3** | Conditional probability & base rate (metode 1.000 setup) | `if / elif / else` | `week01/day03/` — filter aturan masuk posisi |
| **4** | Bayes + EV (regime choppy vs trending) | `def`, parameter, `return`, validasi | `week01/day04/` — fungsi `analyze_trade(...)` |
| **5** | Independent events & losing streak probability | `for` / `while`, modul `random` | `week01/day05/` — simulator 1.000 trade → max losing streak |
| **6** | Linearity of expectation | `list` & list comprehension | `week01/day06/` — equity curve + running max drawdown dari list return |
| **7** | **Spaced Review + Mini Drill** | Audit & refactor kode Minggu 1 | **Lulus Gerbang Minggu 1** |
| **8** | Variansi & standar deviasi | `dict`, list of dict (trade log) | `week02/day08/` — rekap statistik trade log |
| **9** | Sharpe ratio & volatilitas | Fungsi statistik dari nol | `week02/day09/` — laporan Sharpe dari trade log |
| **10** | Distribusi Bernoulli & Binomial | Nested loop | `week02/day10/` — tabel distribusi frekuensi |
| **11** | Distribusi Normal, z-score, ekor | Aproksimasi normal (`math.erf`) | `week02/day11/` — P(drawdown > x) |
| **12** | Central Limit Theorem | Sampling, mean/std manual | `week02/day12/` — sampling distribution |
| **13** | Kelly criterion vs fixed fraction | Simulasi 1.000 trade per fraksi | `week02/day13/` — perbandingan pertumbuhan & max DD |
| **14** | **Spaced Review + Debugging** | Baca traceback, refactor | **Lulus Gerbang Minggu 2** |
| **15** | Monte Carlo & random walk | `random.seed`, simulasi harga 1D | `week03/day15/` — random walk tanpa/dengan drift |
| **16** | Edge dalam random walk | Simulasi strategi (p, R:R) | `week03/day16/` — distribusi hasil akhir 1.000 trade |
| **17** | Risk of ruin | Simulasi 10.000 jalur (loop) | `week03/day17/` — fungsi `simulate_ruin()` |
| **18** | Estimasi & standard error | f-string, formatting tabel konsol | `week03/day18/` — laporan konsol rapi |
| **19** | Edge cases probabilitas (p=0/1, cost=0) | `assert`, debugging, `ZeroDivisionError` | `week03/day19/` — daftar uji edge case |
| **20** | Verifikasi rumus EV/breakeven | Modularisasi, `if __name__ == "__main__"`, modul `csv` | `week03/day20/` — baca/tulis CSV trade log |
| **21** | **Spaced Review + Mini Test Suite** | Test `assert` mandiri | **Lulus Gerbang Minggu 3** |
| **22** | Desain capstone (spesifikasi) | Rancang CLI & pembagian fungsi | `week04/` — sketsa arsitektur `edge_simulator.py` |
| **23** | Implementasi v1: EV → breakeven → Kelly → sim 1.000 trade | Tulis kode inti | v1 berjalan |
| **24** | Implementasi v2: 10.000 jalur + bandingkan fraksi | Simulasi + output tabel | v2 berjalan |
| **25** | Implementasi v3: validasi input + simpan CSV | `csv`, validasi anti silent bug | v3 berjalan |
| **26** | Audit silang | Audit: cari silent bug & edge case | Laporan audit + perbaikan |
| **27** | Feynman & dokumentasi | README minggu | Dokumentasi capstone |
| **28** | **Gerbang Fase 1** | Tulis dari memori + drill 5 soal | **Capstone lulus** + mulai `study_log.md` baru |

**Capstone Fase 1 — Edge & Risk Simulator:** CLI pure Python yang menerima statistik strategi (win rate, R:R, biaya), menghitung EV/breakeven/Kelly, menjalankan 10.000 jalur equity, membandingkan fixed fraction vs full/half Kelly, dan melaporkan max drawdown, probabilitas ruin, serta Sharpe.

**Resource lokal:** [Probability and Statistics Cheatsheet.pdf](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Mathematics/Probability%20and%20Statistics%20Cheatsheet.pdf) · [Python/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Python/readme.md) · [Python/Books/README.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Python/Books/README.md)

---

## Fase 2 (Minggu 5–9): Data, Aturan DFM & Backtest Pertama

### Minggu 5 — NumPy & Vektorisasi
- **Tujuan:** mengganti loop lambat dengan operasi array.
- **Math/Quant Core:** array vs list, shape/dtype, broadcasting, RNG (`default_rng`), statistik vektor (mean/std/quantile).
- **Coding Lab:** tulis ulang simulator 1.000 trade & equity path pakai NumPy; benchmark `time.perf_counter` loop vs NumPy.
- **Artefak:** `week05/vec_benchmark.py` + tabel hasil benchmark.
- **Gerbang Lulus:** tulis ulang satu fungsi loop → vektor tanpa catatan + jelaskan kenapa NumPy cepat.
- **Resource lokal:** [Python/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Python/readme.md) · [Python/Books/Effective Python.pdf](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Python/Books/Effective%20Python.pdf)

### Minggu 6 — Pandas & Data Pasar
- **Tujuan:** mengolah data OHLCV komoditas dengan benar.
- **Math/Quant Core:** time-series indexing, resample H1→H4/D1, missing bar & duplikat, timezone UTC, return vs log return, catatan kontrak berjangka kontinu (roll gap).
- **Coding Lab:** baca CSV OHLCV gratis (GC/SI/HG/CL), parse tanggal, resample, cek kualitas data, plot close + volume, fitur rolling (ATR, volatilitas).
- **Artefak:** `week06/load_ohlcv.py` + grafik + laporan kualitas data.
- **Gerbang Lulus:** resample sendiri dan deteksi bar hilang/duplikat tanpa melihat catatan.
- **Resource lokal:** [Python/Books/Python Cookbook.pdf](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Python/Books/Python%20Cookbook.pdf) · [Econometrics/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Econometrics/readme.md)

### Minggu 7 — Statistik Return & Spesifikasi DFM
- **Tujuan:** mengkarakterisasi return komoditas dan menulis aturan DFM secara objektif.
- **Math/Quant Core:** mean/median, skew, kurtosis, fat tail, volatilitas rolling, ACF; hypothesis testing dasar (H0/H1, p-value) & p-hacking; spesifikasi DFM yang unambiguous: fractal pivot 5 bar, zona fib 0.382–0.618, FVG overlap, trigger close strict di luar 0.382, stop di luar swing, TP1 1.272 (partial 50% → BE), TP2 1.618.
- **Coding Lab:** statistik return per komoditas, ACF sederhana, histogram vs normal; tulis `DFM_SPEC.md`.
- **Artefak:** `week07/return_stats.py` + `week07/DFM_SPEC.md`.
- **Gerbang Lulus:** setiap aturan DFM punya definisi yang bisa diuji + bisa memberi contoh p-hacking.
- **Resource lokal:** [Probability and Statistics Cheatsheet.pdf](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Mathematics/Probability%20and%20Statistics%20Cheatsheet.pdf) · [Mathematics/Statistics/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Mathematics/Statistics/readme.md)

### Minggu 8 — Encode Aturan DFM & Audit Look-Ahead
- **Tujuan:** mengubah aturan menjadi fungsi murni yang bisa diuji.
- **Math/Quant Core:** fungsi murni vs efek samping, unit test `pytest`, look-ahead bias (close bar yang belum selesai, `shift`, intrabar ambiguity), biaya per-sisi.
- **Coding Lab:** `find_swings(highs, lows, k=5)`, `fib_zone(...)`, `detect_fvg(...)`, `entry_trigger(...)`; test tiap fungsi dengan kasus kecil & edge case (bar awal/akhir, swing kembar); audit semua akses data hanya indeks ≤ t.
- **Artefak:** `week08/dfm_rules.py` + `test_dfm_rules.py` lulus.
- **Gerbang Lulus:** test lulus, satu contoh trade ditelusuri manual bar per bar, nol akses data masa depan.
- **Resource lokal:** [Python/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Python/readme.md) · [Python/Books/Effective Python.pdf](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Python/Books/Effective%20Python.pdf)

### Minggu 9 — Backtest v1 DFM di Komoditas
- **Tujuan:** backtest pertama yang jujur.
- **Math/Quant Core:** definisi fill (entry next open setelah trigger close), SL, TP1 partial 50% → BE, TP2 1.618, biaya per-sisi di **semua** fill (entry, TP1, TP2, SL/BE); metrik: win rate, avg R, expectancy, profit factor, max DD, Sharpe, hitungan TP1/TP2/BE; desain placebo level fib acak.
- **Coding Lab:** `backtest_dfm_v1.py` untuk GC/SI/HG/CL (minimal 2 komoditas), sensitivitas zero-cost vs net-cost, tabel hasil, trade log CSV.
- **Artefak:** `week09/backtest_dfm_v1.py` + tabel hasil + trade log.
- **Gerbang Lulus:** 3 trade diverifikasi manual, bebas look-ahead, placebo siap dijalankan.
- **Resource lokal:** [Projects/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Projects/readme.md) · [Risk Management/README.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Risk%20Management/README.md)

---

## Fase 3 (Minggu 10–13): Validasi Statistik, Time Series & Regime

### Minggu 10 — Robustness & Placebo
- **Tujuan:** memisahkan edge nyata dari kebetulan.
- **Math/Quant Core:** shuffle-future invariance, permutation test, bootstrap CI, multiple testing, placebo fib acak.
- **Coding Lab:** `robustness.py` — shuffle future (hasil harus sama), placebo 1.000 iterasi (distribusi expectancy acak vs DFM), bootstrap CI expectancy/avg R, breakdown per komoditas & timeframe (H1 vs H4/D1).
- **Artefak:** `week10/robustness.py` + laporan "DFM vs placebo".
- **Gerbang Lulus:** laporan DFM vs placebo dengan interval kepercayaan.
- **Resource lokal:** [Mathematics/Statistics/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Mathematics/Statistics/readme.md) · [Econometrics/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Econometrics/readme.md)

### Minggu 11 — Regresi, Stasioneritas & Walk-Forward
- **Tujuan:** memahami kapan regresi bermakna dan kapan menipu.
- **Math/Quant Core:** OLS, koefisien & R², spurious regression, stasioneritas (ADF), autokorelasi, walk-forward (in-sample vs out-of-sample).
- **Coding Lab:** regresi return DFM vs fitur pasar (trend/vol), ADF test, split walk-forward.
- **Artefak:** `week11/regression_walkforward.py`.
- **Gerbang Lulus:** bisa menjelaskan kenapa dua deret random bisa punya R² tinggi + membuat split walk-forward.
- **Resource lokal:** [Econometrics/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Econometrics/readme.md) · [Statsmodels/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Statsmodels/readme.md)

### Minggu 12 — Volatilitas & Regime
- **Tujuan:** menguji DFM per kondisi pasar.
- **Math/Quant Core:** EWMA, GARCH (parameter & intuisi), realized vol; deteksi regime choppy vs trending; base rate DFM per regime; position sizing berbasis volatilitas.
- **Coding Lab:** `vol_regime.py` — klasifikasi regime, filter statistik DFM per regime, inverse-vol sizing.
- **Artefak:** `week12/vol_regime.py` + tabel DFM per regime.
- **Gerbang Lulus:** analisis DFM per regime + sizing berbasis vol berjalan.
- **Resource lokal:** [Projects/ARIMA + GARCH Trading Strategy on Stock Market Using Python and R/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Projects/ARIMA%20%2B%20GARCH%20Trading%20Strategy%20on%20Stock%20Market%20Using%20Python%20and%20R/readme.md) · [Statsmodels/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Statsmodels/readme.md)

### Minggu 13 — Cointegration & Capstone Fase 3
- **Tujuan:** menutup Fase 3 dengan laporan validasi utuh.
- **Math/Quant Core:** kointegrasi & pairs trading dasar (spread, half-life).
- **Coding Lab:** susun **DFM Robustness Report** — backtest v1 + placebo + sensitivitas biaya (zero-cost vs net) + regime + walk-forward.
- **Artefak:** `reports/dfm_robustness_report.md` + `week13/cointegration_intro.py`.
- **Gerbang Lulus:** laporan lengkap dengan kesimpulan jujur (edge ada/tidak).
- **Resource lokal:** [Projects/CoIntegration-Based Pairs Trading Strategy/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Projects/CoIntegration-Based%20Pairs%20Trading%20Strategy/readme.md) · [Quantitative Probability Research Projects/01. Probability of Market Direction/README.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Projects/Quantitative%20Probability%20Research%20Projects/01.%20Probability%20of%20Market%20Direction/README.md)

---

## Fase 4 (Minggu 14–17): Derivatif, Volatilitas & Risiko

### Minggu 14 — Opsi Dasar & Binomial Tree
- **Tujuan:** memahami harga opsi dari nol.
- **Math/Quant Core:** payoff call/put, put-call parity, binomial tree (1 periode → multi periode), opsi komoditas (futures options), implied volatility.
- **Coding Lab:** `binomial_tree.py`, diagram payoff, cari IV dengan bisection.
- **Artefak:** `week14/binomial_tree.py`.
- **Gerbang Lulus:** pohon binomial konvergen + put-call parity lolos secara numerik.
- **Resource lokal:** [Financial Theory/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Financial%20Theory/readme.md) · [Projects/Option Chain Analyser and Payoff Visualizer Using Python/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Projects/Option%20Chain%20Analyser%20and%20Payoff%20Visualizer%20Using%20Python/readme.md)

### Minggu 15 — Black-Scholes, Greeks & Monte Carlo
- **Tujuan:** pricing analitik vs numerik.
- **Math/Quant Core:** Brownian motion, intuisi Ito's Lemma, Black-Scholes (intuisi + derivasi), Greeks (Δ, Γ, ν, Θ, ρ), delta hedging; Monte Carlo + antithetic variate.
- **Coding Lab:** `bs_pricer.py` + Greeks + MC pricer; bandingkan BS vs binomial vs MC.
- **Artefak:** `week15/bs_pricer.py`.
- **Gerbang Lulus:** MC & binomial konvergen ke BS dalam toleransi; nilai Greeks sesuai uji numerik.
- **Resource lokal:** [Projects/Deriving & Numerically Solving the Black-Scholes PDE using Python/README.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Projects/Deriving%20%26%20Numerically%20Solving%20the%20Black-Scholes%20PDE%20using%20Python/README.md) · [Mathematics/Calculus/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Mathematics/Calculus/readme.md)

### Minggu 16 — Volatility Surface & Metode Numerik
- **Tujuan:** melihat keterbatasan asumsi Black-Scholes.
- **Math/Quant Core:** volatility smile/skew, term structure, intuisi Heston/SABR; konvergensi numerik (PDE Crank-Nicolson / binomial).
- **Coding Lab:** PDE solver Crank-Nicolson untuk BS, atau studi konvergensi binomial; plot vol surface sintetis.
- **Artefak:** `week16/pde_vol_surface.py`.
- **Gerbang Lulus:** PDE konvergen ke BS + bisa menjelaskan kenapa ada smile.
- **Resource lokal:** [Mathematics/Numerical Methods/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Mathematics/Numerical%20Methods/readme.md) · [Financial Theory/Portfolio Theory/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Financial%20Theory/Portfolio%20Theory/readme.md)

### Minggu 17 — Risk Management & Capstone Fase 4
- **Tujuan:** mengukur risiko kerugian ekstrem dan mengikat ukuran posisi.
- **Math/Quant Core:** VaR/CVaR historis, parametrik, Monte Carlo; Kupiec backtest; position sizing, Kelly dengan partial TP, kontrol max drawdown.
- **Coding Lab:** `risk_module.py` (VaR/CVaR/Kupiec) + integrasi sizing ke edge simulator → **Pricing & Risk Module**.
- **Artefak:** `week17/risk_module.py` + laporan risk.
- **Gerbang Lulus:** VaR lolos Kupiec di data sintetis + modul risk terintegrasi.
- **Resource lokal:** [Risk Management/README.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Risk%20Management/README.md) · [Mathematics/Optimization/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Mathematics/Optimization/readme.md)

---

## Fase 5 (Minggu 18–24): Eksekusi, ML, C++ & Algo Produksi

### Minggu 18 — Microstructure & Execution
- **Tujuan:** memodelkan biaya eksekusi secara realistis.
- **Math/Quant Core:** order book, spread, slippage, market impact, adverse selection, order types, TWAP/VWAP, intuisi Almgren-Chriss.
- **Coding Lab:** simulator eksekusi (spread + slippage) untuk trade DFM; bandingkan market vs limit entry; execution shortfall.
- **Artefak:** `week18/execution_sim.py`.
- **Gerbang Lulus:** model biaya eksekusi terpasang di backtest.
- **Resource lokal:** [Financial Theory/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Financial%20Theory/readme.md) · [Computer Networks/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Computer%20Networks/readme.md)

### Minggu 19 — Market Making
- **Tujuan:** memahami sisi lain order book.
- **Math/Quant Core:** inventory risk, Avellaneda-Stoikov (intuisi quote skew), adverse selection.
- **Coding Lab:** `mm_sim.py` — market maker sederhana di order book simulasi; PnL vs inventory.
- **Artefak:** `week19/mm_sim.py`.
- **Gerbang Lulus:** simulasi MM jalan + bisa menjelaskan efek inventory negatif terhadap PnL.
- **Resource lokal:** [Game Theory/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Game%20Theory/readme.md) · [Poker Theory/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Poker%20Theory/readme.md)

### Minggu 20 — Financial ML (Leakage-Free)
- **Tujuan:** mencoba ML tanpa melanggar disiplin backtest.
- **Math/Quant Core:** fitur berbasis DFM (regime, vol, sesi, ukuran FVG), purged K-Fold CV + embargo, meta-labeling, baseline aturan vs model.
- **Coding Lab:** `ml_meta_label.py` — classifier take/skip sinyal DFM, evaluasi walk-forward tanpa leakage.
- **Artefak:** `week20/ml_meta_label.py`.
- **Gerbang Lulus:** pipeline ML bebas leakage + perbandingan adil vs aturan murni.
- **Resource lokal:** [Artificial Intelligence/Machine Learning/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Artificial%20Intelligence/Machine%20Learning/readme.md) · [Projects/LSTM based Time-Series Forecasting for Algorithmic Trading/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Projects/LSTM%20based%20Time-Series%20Forecasting%20for%20Algorithmic%20Trading/readme.md)

### Minggu 21 — Arsitektur Algo Produksi
- **Tujuan:** merancang bot yang aman dijalankan.
- **Math/Quant Core:** alur data → signal → risk → execution → logging; state persistence, error handling, retry, kill switch, monitoring & daily report; paper trading API gratis.
- **Coding Lab:** kerangka bot modular: `config`, `data_feed`, `strategy_dfm`, `risk`, `execution_paper`, `logger`; unit test tiap modul.
- **Artefak:** `week21/bot_skeleton/`.
- **Gerbang Lulus:** bot jalan end-to-end di data historis/replay dengan log + laporan harian.
- **Resource lokal:** [Python/Books/Python_Concurrency_with_asyncio_Matthew_Fowler.pdf](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Python/Books/Python_Concurrency_with_asyncio_Matthew_Fowler.pdf) · [Projects/Automated Algo Trading Strategy using EMA and Bollinger Bands/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Projects/Automated%20Algo%20Trading%20Strategy%20using%20EMA%20and%20Bollinger%20Bands/readme.md)

### Minggu 22 — C++ Low-Latency Dasar (Opsional)
- **Tujuan:** mengenal bahasa sistem berperforma tinggi.
- **Math/Quant Core:** toolchain C++ (g++/clang), modern C++17: value semantics, reference, RAII, STL, cache-friendly data, micro-benchmark.
- **Coding Lab:** `lob.cpp` — limit order book / matching engine sederhana (limit/market/cancel, price-time priority) + benchmark `std::chrono`.
- **Artefak:** `week22/lob.cpp`.
- **Gerbang Lulus:** LOB lolos test kebenaran + benchmark stabil.
- **Resource lokal:** [C++/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/C++/readme.md) · [Computer Architecture/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Computer%20Architecture/readme.md) · [High Performance Computing/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/High%20Performance%20Computing/readme.md)

### Minggu 23 — Capstone: DFM Algo v2 (Paper Trading)
- **Tujuan:** mengintegrasikan seluruh jalur menjadi algo berjalan.
- **Math/Quant Core:** integrasi DFM rules → signal → risk limit → partial 50% @ TP1 → BE → TP2 1.618, biaya per-sisi, jurnal harian.
- **Coding Lab:** bot paper trading komoditas (API demo gratis atau replay feed), risk limit harian, log CSV, daily report; audit menyeluruh.
- **Artefak:** `algo_v2/` + laporan paper trading/replay.
- **Gerbang Lulus:** paper/replay ≥ 1 minggu data berjalan, laporan harian, audit lulus.
- **Resource lokal:** [Projects/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/Projects/readme.md) · [QuantCompetition_Fellowships.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/QuantCompetition_Fellowships.md)

### Minggu 24 — Final Mastery & Graduasi
- **Tujuan:** menutup kurikulum dengan bukti kompetensi.
- **Math/Quant Core:** mock interview penuh (probabilitas, market making, derivatif, coding), review H+21.
- **Coding Lab:** polish portofolio repo (README, struktur, dokumentasi) + rencana lanjutan (live small capital / research log).
- **Artefak:** portofolio final + `reports/final_summary.md`.
- **Gerbang Lulus:** lulus mock interview + capstone siap portofolio → **Graduasi**.
- **Resource lokal:** [BrainTeasers_Puzzles/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/BrainTeasers_Puzzles/readme.md) · [ResumeTemplates/readme.md](file:///C:/Users/kai/.gemini/antigravity/scratch/Quant-Developers-Resources/ResumeTemplates/readme.md)

---

## Catatan Eksekusi
- Progres harian dicatat di `study_log.md` (mulai baru di Hari 1): topik selesai, review queue H+1/H+3/H+7/H+21, error & misconception log.
- Kode harian masuk ke `weekXX/dayYY/` di repo ini; tiap hari ditutup dengan commit & push.
- Kurikulum boleh diadaptasi (geser 1–2 hari) tanpa mengubah urutan gerbang fase.
