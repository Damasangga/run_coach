# Run Coach — Road to Marathon
Dashboard statis (HTML/JS) untuk GitHub Pages: Dashboard, Timeline Training (30 minggu), Achievement.

## Deploy
1. Buat repo baru di github.com/Damasangga, mis. `run_coach`, lalu upload isi folder ini.
2. Settings → Pages → Deploy from branch → `main` / root.
3. Buka https://damasangga.github.io/run_coach/

## Sinkron Strava otomatis (setiap 3 jam)
1. Di strava.com/settings/api buat ulang Client Secret, lalu ambil Client ID.
2. Dapatkan refresh token dengan scope `activity:read_all` (otorisasi OAuth sekali; lihat developers.strava.com/docs/authentication).
3. Settings → Secrets and variables → Actions: tambahkan `STRAVA_CLIENT_ID`, `STRAVA_CLIENT_SECRET`, `STRAVA_REFRESH_TOKEN`.
4. Actions → Sync Strava → Run workflow. Setiap aktivitas baru memperbarui dashboard, dan volume minggu berikutnya otomatis disesuaikan (turun 10% bila volume < 70% rencana).
Jangan pernah menaruh kunci Strava di file kode.

## Huawei Watch Fit 3
Tab Timeline: tombol "Salin untuk Huawei" per sesi (pemanasan, inti, pendinginan) untuk dibuat sebagai kursus lari kustom di Huawei Health. File `.ics` mengisi kalender HP dengan alarm 04:00 (lari) dan 19:00 (strength). Impor file latihan otomatis ke jam tidak saya jamin didukung Huawei.

## Google Sheets (otomatis)
Repo harus **public**. Di tab Timeline, tombol **Spreadsheet** membuka spreadsheet baru di akun Google dan menyalin rumus impor ke clipboard. Tempel rumus di sel A1 untuk menampilkan timeline lengkap dengan rincian latihan, fueling, status berikon warna, fase, pace aktual, dan HR. Tanggal ditampilkan sebagai teks `dd/mm/yyyy` agar tidak berubah menjadi angka serial; urutannya tetap kronologis. Alternatifnya, gunakan tombol "Salin rumus Google Sheets" dan tempel sendiri:
`=IMPORTDATA("https://raw.githubusercontent.com/Damasangga/run_coach/main/timeline.csv")`
Kolom status, aktual, pace, dan HR ikut ter-update setiap sinkron. Google memuat ulang `IMPORTDATA` sekitar tiap jam; cron GitHub tiap 3 jam bisa terlambat beberapa menit.

## Laporan latihan
Buka `report.html` (link "📋 Laporan latihan" di header dashboard). Isinya satu halaman ringkasan 4 minggu untuk coach atau fisioterapis: ringkasan 7 hari, ACWR (beban 7 hari vs rata-rata 28 hari), distribusi intensitas berdasarkan HR (ideal 80/10/10), rencana vs aktual, VDOT dan prediksi Riegel, volume bulanan, catatan coach, dan 7 sesi berikutnya. Tombol **Cetak / PDF** dan **Unduh Markdown** untuk dibagikan. Format terinspirasi dari fitur report export di [open-running-coach](https://github.com/MathisCertenais/open-running-coach).
