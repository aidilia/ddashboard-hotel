# Dashboard Analisis Pemesanan Hotel (Streamlit)

## Isi proyek
- `app.py`: aplikasi dashboard.
- `requirements.txt`: daftar paket Python yang dibutuhkan.

## Menjalankan di laptop
1. Install Python jika belum ada.
2. Buka terminal di folder proyek.
3. Jalankan:
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```
4. Buka alamat lokal yang ditampilkan oleh Streamlit.
5. Unggah file CSV hotel di panel sebelah kiri.

## Membuatnya online dengan Streamlit Community Cloud
1. Masuk ke GitHub dan buat repository baru, misalnya `dashboard-hotel`.
2. Unggah `app.py` dan `requirements.txt` ke repository tersebut.
3. Buka https://share.streamlit.io/ dan login dengan GitHub.
4. Pilih **Create app**, pilih repository, branch `main`, dan file utama `app.py`.
5. Klik **Deploy**.
6. Setelah aplikasi online, buka link yang diberikan.
7. Unggah CSV hotel melalui sidebar untuk melihat dashboard.

## Kolom data yang dikenali
Dashboard mencoba mengenali nama kolom seperti:
- `is_canceled`
- `adr`
- `hotel` atau `hotel_name`
- `arrival_date_year`
- `arrival_date_month`
- `market_segment`
- `deposit_type`
- `stays_in_weekend_nights`
- `stays_in_week_nights`

Nama kolom bisa berbeda. Buka bagian **Kolom yang terdeteksi** di aplikasi untuk memeriksa kolom yang berhasil dikenali.

## Catatan penting
- File yang diunggah melalui aplikasi diproses sementara selama sesi berjalan; untuk mengisi dashboard, pengguna perlu mengunggah CSV setelah membuka link.
- Metrik pendapatan adalah estimasi sederhana: ADR × total malam untuk pemesanan yang tidak dibatalkan. Nilai ini bukan jaminan pendapatan akuntansi aktual.
- Jangan masukkan data pribadi atau data sensitif ke repository publik.
