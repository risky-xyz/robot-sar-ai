# Sistem Agen Cerdas Terpadu: Robot SAR Otonom di Zona Runtuhan Gempa

**Tugas Besar Praktikum Kecerdasan Buatan (Individu)**  
Program Studi Teknik Komputer, Fakultas Teknik Elektro, Telkom University Surabaya (2026)

---

## 1. Ringkasan Proyek
Proyek ini mengimplementasikan satu sistem agen cerdas terpadu untuk **Robot Search and Rescue (SAR) Otonom** yang menavigasi peta grid runtuhan gempa berukuran **20 × 20** dengan rintangan total serta tiga tingkat biaya lintasan (koridor aman = 1, puing ringan = 3, zona bahaya gas/panas = 5) untuk mengunjungi **8 titik sinyal korban (T1–T8)**.

Seluruh **6 modul praktikum** diintegrasikan dalam satu program utama:
1. **Breadth-First Search (BFS)** — pencarian langkah minimum tanpa bobot (ditulis mandiri).
2. **Depth-First Search (DFS)** — penelusuran mendalam iteratif (ditulis mandiri).
3. **Greedy Best-First Search** — pencarian heuristik jarak Manhattan (ditulis mandiri).
4. **A\* (A-Star)** — pencarian jalur optimal dengan heuristik jarak Manhattan × biaya langkah terkecil ($c_{\min}=1$) yang terbukti *admissible* dan terverifikasi NetworkX.
5. **Logika Fuzzy Mamdani** — inferensi 2 masukan (*Sinyal Kehidupan* & *Bahaya Struktur*, masing-masing 3 himpunan) dan 1 keluaran (*Skor Urgensi Evakuasi*, 3 himpunan) dengan 9 aturan lengkap dan defuzzifikasi centroid.
6. **Genetic Algorithm (GA)** — optimasi permutasi urutan kunjungan berbasis *Tournament Selection*, *Order Crossover (OX)*, *Swap Mutation*, dan *Elitism*, dilengkapi pembanding eksak **Brute Force** pada 8 tujuan ($8! = 40.320$ permutasi).

---

## 2. Struktur Direktori
```text
robot_sar_ai/
├── config/
│   └── environment.json          # Konfigurasi peta 20x20, 8 target, & parameter GA
├── src/
│   ├── environment.py            # Pemodelan peta grid berbobot & baca/simpan JSON
│   ├── search_algorithms.py      # Implementasi mandiri BFS, DFS, Greedy, A* + verifikasi NetworkX
│   ├── fuzzy_logic.py            # Sistem Fuzzy Mamdani (2 masukan, 1 keluaran, 9 aturan)
│   ├── genetic_algorithm.py      # Genetic Algorithm (OX, Swap, Elitism) & Brute Force
│   ├── mission_planner.py        # Pengintegrasi seluruh modul menjadi satu alur misi
│   └── gui.py                    # Antarmuka visual interaktif Tkinter + Matplotlib
├── experiments/
│   └── run_experiments.py        # Skrip benchmark otomatis Bagian V & generator grafik
├── results/                      # Hasil eksperimen (JSON) dan grafik resolusi 300 DPI
├── flowchart_robot_sar.drawio    # Diagram alur sistem terpadu (Draw.io)
├── referensi_mendeley.bib        # Bibliografi BibTeX (Mendeley/Zotero)
├── referensi_mendeley.ris        # Bibliografi RIS
├── Sources.xml                   # Bibliografi XML Microsoft Word
├── main.py                       # Titik masuk utama (GUI, CLI, dan Eksperimen)
├── requirements.txt              # Daftar pustaka Python yang dibutuhkan
└── README.md                     # Dokumentasi proyek
```

---

## 3. Cara Menjalankan Program

### Instalasi Pustaka
Pastikan Python 3.10+ telah terpasang, lalu jalankan:
```bash
pip install -r requirements.txt
```

### Menjalankan Aplikasi Visual Interaktif (GUI)
```bash
python main.py
```
Pada antarmuka GUI, pengguna dapat:
- Memilih algoritma pencarian (`A*`, `BFS`, `DFS`, `Greedy`) serta mode optimasi (`GA` atau `Brute Force`).
- Mengubah masukan fuzzy (*Sinyal Kehidupan* dan *Bahaya Struktur*) pada setiap target, atau menekan tombol **Skenario A (Default)** dan **Skenario B (Darurat Selatan)** untuk langsung melihat perubahan urutan kunjungan.
- Mengklik langsung sel peta untuk menambah/menghapus rintangan maupun zona biaya, serta memuat/menyimpan konfigurasi JSON tanpa mengubah kode.
- Menjalankan **Animasi Robot** untuk melihat pergerakan agen menyusuri rute optimal.

### Menjalankan Mode Terminal (CLI)
```bash
python main.py --cli --algo A*
python main.py --cli --algo BFS --brute-force
```

### Menjalankan Seluruh Eksperimen & Membuat Grafik
```bash
python main.py --experiments
```
Hasil numerik tersimpan di `results/experiment_results.json` dan seluruh grafik di folder `results/`.

---

## 4. Tautan Pengumpulan
- **Repositori GitHub**: `[Isi tautan repositori GitHub Anda di sini]`
- **Video Demo (10–15 menit, 720p+)**: `[Isi tautan Google Drive / YouTube Unlisted Anda di sini]`

---

## 5. Daftar Pustaka & Pustaka Bantu
1. S. Russell and P. Norvig, *Artificial Intelligence: A Modern Approach*, 4th ed. Hoboken, NJ, USA: Pearson, 2021.
2. P. E. Hart, N. J. Nilsson, and B. Raphael, "A Formal Basis for the Heuristic Determination of Minimum Cost Paths," *IEEE Trans. Syst. Sci. Cybern.*, vol. 4, no. 2, pp. 100–107, 1968.
3. E. H. Mamdani and S. Assilian, "An Experiment in Linguistic Synthesis with a Fuzzy Logic Controller," *Int. J. Man-Machine Studies*, vol. 7, no. 1, pp. 1–13, 1975.
4. G. Tang et al., "Geometric A-Star Algorithm: An Improved A-Star Algorithm for AGV Path Planning in a Port Environment," *IEEE Access*, vol. 9, pp. 59196–59210, 2021.
5. H. Wang, Z. Zhou, and M. Li, "Hybrid A-Star and Genetic Algorithm for Multi-Target Path Planning of Autonomous Rescue Robots," *IEEE Trans. Autom. Sci. Eng.*, vol. 19, no. 4, pp. 3124–3137, 2022.
6. B. K. Patle et al., "Fuzzy Logic Based Intelligent Decision Making for Autonomous Mobile Robot Navigation in Hazardous Environments," *Robotics and Autonomous Systems*, vol. 151, 2022.
7. Z. Liu, W. Zhang, and H. Chen, "An Improved Genetic Algorithm with Order Crossover for Multi-Point Inspection and Emergency Dispatch," *Applied Soft Computing*, vol. 136, 2023.
8. Y. Zhang, X. Li, and R. Wang, "Priority-Aware Task Allocation and Path Planning for Search and Rescue Robots Using Fuzzy Inference and Evolutionary Optimization," *IEEE Robotics and Automation Letters*, vol. 9, no. 3, pp. 2415–2422, 2024.

**Pustaka Python:** `numpy`, `matplotlib`, `networkx` (hanya untuk verifikasi hasil A*), `tkinter` (bawaan Python).
