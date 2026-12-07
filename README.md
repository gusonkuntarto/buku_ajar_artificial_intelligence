[readme_dokumentasi_github.md](https://github.com/user-attachments/files/35980773/readme_dokumentasi_github.md)
# Buku Ajar Artificial Intelligence dengan Python

Repositori ini berisi implementasi kode sumber Python untuk **Buku Ajar Artificial Intelligence dengan Python: Implementasi Algoritma Agen Cerdas Berbasis Dataset Pariwisata Indonesia**.

Proyek ini dirancang sebagai bahan ajar praktis bagi mahasiswa untuk memahami dan mengimplementasikan empat paradigma utama agen cerdas (*Intelligent Agents*) menggunakan data pariwisata nusantara.

## Struktur Repositori

```text
├── README.md                   # Dokumentasi utama repositori
├── requirements.txt            # Daftar pustaka Python yang dibutuhkan
├── wisata_nusantara.csv        # Dataset pariwisata Indonesia (unduh dari Kaggle)
├── bab1_searching_agent.py     # Bab 1: Searching Agent (BFS & DFS)
├── bab2_reasoning_agent.py     # Bab 2: Reasoning Agent (Knowledge-Based Agent / FOL)
├── bab3_planning_agent.py      # Bab 3: Planning Agent (CSP & Partial Order Planning)
└── bab4_learning_agent.py      # Bab 4: Learning Agent (ML & Q-Learning)
```

## Persiapan Dataset

Kode program ini menggunakan dataset pariwisata Indonesia (`wisata_nusantara.csv`).
1. Unduh dataset dari Kaggle: [Indonesia Tourism Dataset](https://www.kaggle.com/datasets/sagitasantia/wisata-indonesia/data).
2. Letakkan file CSV tersebut di direktori utama (*root*) repositori ini dengan nama `wisata_nusantara.csv`.
3. Pastikan dataset memiliki kolom utama: `nama_wisata`, `provinsi`, `kota_kabupaten`, `latitude`, dan `longitude`.

## Instalasi

Pastikan Python 3.8+ sudah terpasang di sistem Anda. Instal seluruh dependensi yang diperlukan dengan menjalankan perintah berikut:

```bash
pip install -r requirements.txt
```

## Cara Menjalankan Program

Setiap modul dapat dijalankan secara mandiri melalui terminal:

### 1. Bab 1 - Searching Agent (BFS & DFS)
Membangun graf keterhubungan destinasi wisata dan mencari rute menggunakan *Breadth-First Search* dan *Depth-First Search*.
```bash
python bab1_searching_agent.py
```

### 2. Bab 2 - Reasoning Agent (Knowledge-Based Agent)
Menerapkan penalaran logis berbasis *First-Order Logic* (FOL) dan aturan inferensi *Modus Ponens* untuk mengklasifikasikan kategori dan rekomendasi wisata.
```bash
python bab2_reasoning_agent.py
```

### 3. Bab 3 - Planning Agent (CSP & POP)
Merancang jadwal perjalanan wisata (*itinerary*) menggunakan *Constraint Satisfaction Problem* (CSP) dan struktur *Partial Order Planning* (POP).
```bash
python bab3_planning_agent.py
```

### 4. Bab 4 - Learning Agent (Machine Learning & Q-Learning)
Mengimplementasikan *Unsupervised Learning* (K-Means, Hierarchical), *Supervised Learning* (Linear/Logistic Regression, Decision Tree), dan *Reinforcement Learning* (Q-Learning).
```bash
python bab4_learning_agent.py
```

## Referensi
* Kaggle. (n.d.). *Indonesia Tourism* [Data set]. Kaggle.
* Poole, D. L., & Mackworth, A. K. (2026). *Python code for Artificial Intelligence: Foundations of computational agents* (Version 0.9.18).
* Raschka, S. (2015). *Python machine learning: Unlock deeper insights into machine learning with this vital guide to cutting-edge predictive analytics*. Packt Publishing.

## Lisensi
Proyek ini dibuat untuk keperluan pendidikan dan pembelajaran Kecerdasan Buatan.
