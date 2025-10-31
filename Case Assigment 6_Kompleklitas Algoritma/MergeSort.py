def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    merged = []
    i = j = 0
    while i < len(left_sorted) and j < len(right_sorted):
   
        if left_sorted[i][1] < right_sorted[j][1]:
            merged.append(left_sorted[i])
            i += 1
        else:
            merged.append(right_sorted[j])
            j += 1

    merged.extend(left_sorted[i:])
    merged.extend(right_sorted[j:])
    
    return merged

students = [("Andi", 78), ("Budi", 65), ("Citra", 85), ("Dewi", 72), ("Eka", 90)]

sorted_students_merge = merge_sort(students)

print("Hasil Merge Sort:", sorted_students_merge)