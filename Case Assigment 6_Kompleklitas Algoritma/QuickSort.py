def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        # Pilih pivot (kita ambil elemen tengah agar lebih aman)
        pivot = arr[len(arr) // 2]
        pivot_score = pivot[1] # Skor dari pivot

        # Bagi (Divide / Partition) - Ini adalah pekerjaan utamanya
        # Pisahkan elemen berdasarkan skor (elemen indeks ke-1)
        left = [x for x in arr if x[1] < pivot_score]
        middle = [x for x in arr if x[1] == pivot_score] # Untuk menangani skor duplikat
        right = [x for x in arr if x[1] > pivot_score]

        # Taklukkan (Conquer) dan Gabung (Combine)
        # Langkah 'combine' di sini sangat sederhana (hanya +)
        return quick_sort(left) + middle + quick_sort(right)

# Data Awal
students = [("Andi", 78), ("Budi", 65), ("Citra", 85), ("Dewi", 72), ("Eka", 90)]

# Jalankan sorting
sorted_students_quick = quick_sort(students)

# TAMBAHKAN BARIS INI UNTUK MELIHAT HASILNYA
print("Hasil Quick Sort:", sorted_students_quick)