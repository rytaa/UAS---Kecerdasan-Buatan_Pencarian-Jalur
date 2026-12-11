# Simulasi Pencarian Jalur Cerdas

Aplikasi UAS Kecerdasan Buatan – Kategori B. Logika algoritma ditulis dengan Python, sedangkan antarmuka menggunakan HTML, CSS, dan JavaScript.

## Fitur
- BFS, Dijkstra, Greedy Best-First Search, dan A*
- Grid 10x10, 15x15, 20x20, dan 30x30
- Tembok, lumpur (biaya 5), rumput (biaya 1), Start, dan Goal
- Gerak 4/8 arah dan heuristik Manhattan, Euclidean, serta Octile
- Animasi eksplorasi, perbandingan algoritma, dan enam skenario uji otomatis

## Menjalankan aplikasi
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Buka alamat lokal yang ditampilkan Flask, biasanya http://127.0.0.1:5000.

## Struktur
- `app.py`: server Flask dan endpoint API
- `algorithms.py`: implementasi algoritma pencarian dan skenario pengujian
- `templates/index.html`: struktur antarmuka
- `static/style.css`: tampilan
- `static/app.js`: interaksi grid dan komunikasi API
