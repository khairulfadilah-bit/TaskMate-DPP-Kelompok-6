# TaskMate

Aplikasi pengelolaan tugas akademik berbasis web dengan Python dan Streamlit untuk membantu mahasiswa mengatur daftar tugas, memantau progres, mengatur prioritas, serta menyaring tenggat waktu.

Proyek Akhir Dasar-Dasar Pemrograman, Kelompok 6 (Big Hero Six), STT Terpadu Nurul Fikri.

- **Tautan aplikasi:** https://taskmate-dpp-kelompok-6-snvjrektwz5vezzpiqm6aj.streamlit.app/
- **Repositori GitHub:** https://github.com/khairulfadilah-bit/TaskMate-DPP-Kelompok-6
- **Video demo:** https://drive.google.com/drive/folders/1uS5Az66-zr4X8NgCXXBg0tyR1udWQdIT?usp=sharing
- **Data awal pengujian:** `[1] Matematika Komputer` (deadline `2026-12-30`, progress `Belum Dikerjakan`, prioritas `Sedang`; total 1 tugas)

## Fitur utama
1. Model data `Task` dan validasi input (`validasi_input()`: judul tidak kosong, format tanggal `YYYY-MM-DD`, status dan prioritas valid)
2. Manajemen tugas: tambah (`tambah_tugas()`), edit (`edit_tugas()`), dan hapus (`hapus_tugas()`)
3. Statistik tugas (`hitung_statistik()`): total, rekap per progres, dan rekap per prioritas
4. Pengingat tenggat (`filter_deadline()`): menyaring dan mengurutkan tugas berdasarkan tanggal batas (*Deadline Reminder*)

## Struktur file
app.py - Antarmuka Streamlit (`tampilan_dashboard`, `tampilan_daftar_tugas`)
logika.py - Class `Task`, `validasi_input()`, CRUD tugas, `hitung_statistik()`, `filter_deadline()`
requirements.txt - Daftar dependensi (mis. `streamlit`)
README.md - Dokumentasi proyek

## Menjalankan di komputer
cd Taskmate_DDP
pip install -r requirements.txt
streamlit run app.py

## Ringkasan pengujian
- **S01 (Normal):** Tambah tugas `Laporan Praktikum DDP` (`2026-12-23`, `Sedang Dikerjakan`, `Tinggi`) — Lulus
- **S02 (Normal):** Ubah status dan prioritas `Matematika Komputer` menjadi `Selesai` dan `Sedang` — Lulus
- **S03 (Salah):** Uji input judul kosong (`2026-12-25`, `Rendah`, `Belum Dikerjakan`) — Gagal (pesan merah *"Judul tugas tidak boleh kosong."* muncul di sidebar, tetapi validasi belum dipastikan menghentikan penyimpanan secara konsisten sebelum pembaruan tampilan/metrik)
- **Ringkasan:** 2 dari 3 skenario lulus

## Anggota
0110226162 - Dhias Rahma Aindira - Analis dan Perancang
0110226152 - Ghaizan Akhtar Fadlurrachman - Pengembang Logika
0110226104 - Muhammad Khairul Fadilah - Antarmuka dan Deploy
0110226156 - Sofwatunnisa - Penguji dan Dokumentasi

Video demo: https://drive.google.com/drive/folders/1uS5Az66-zr4X8NgCXXBg0tyR1udWQdIT?usp=sharing

## Referensi dan penggunaan AI
- Penyimpanan data menggunakan st.session_state (tanpa basis data eksternal, sehingga data reset saat sesi berakhir atau halaman dimuat ulang).
- Gemini: Membantu menelusuri penyebab error dan merapikan dokumentasi.
- docs.streamlit.io: Referensi penggunaan st.session_state dan deployment Streamlit.
- RPS Dasar-Dasar Pemrograman (KMIE11002TI): STT Terpadu Nurul Fikri, 2026-1.
