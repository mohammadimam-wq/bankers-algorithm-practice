# Banker’s Algorithm Implementation

## Deskripsi
Proyek ini merupakan implementasi Banker’s Algorithm yang digunakan untuk menganalisis kondisi sistem dalam pengelolaan sumber daya pada sistem operasi. Algoritma ini bertujuan untuk menghindari deadlock dengan memastikan sistem selalu berada dalam kondisi aman (safe state).

## Tujuan
- Memahami konsep deadlock dan pengelolaan sumber daya
- Mengimplementasikan Banker’s Algorithm menggunakan Python
- Menentukan safe state dari suatu sistem
- Menentukan urutan eksekusi proses (safe sequence)

## Metode
Langkah-langkah yang dilakukan dalam program:
1. Menginput data Allocation, Max, dan Available
2. Menghitung matriks Need (Need = Max - Allocation)
3. Mengevaluasi proses yang dapat dijalankan (Need ≤ Available)
4. Menentukan safe sequence
5. Menentukan apakah sistem dalam kondisi safe atau tidak

## Hasil
Berdasarkan hasil eksekusi program:
- Sistem berada dalam kondisi **SAFE STATE**
- Safe sequence yang diperoleh:
  P1 → P3 → P4 → P0 → P2

## File
- `BankersAlgorithm.py` → Source code program
- `laporan.pdf` → Laporan praktikum
- `screenshot.png` → Output program

## Teknologi
- Python
- NumPy

## Kesimpulan
Banker’s Algorithm dapat digunakan secara efektif untuk menghindari deadlock dengan memastikan bahwa setiap alokasi sumber daya tidak menyebabkan sistem masuk ke kondisi tidak aman.
