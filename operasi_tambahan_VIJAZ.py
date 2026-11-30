# Operasi tambahan kalkulator: pangkat dan sisa bagi
# Dikerjakan oleh Vijaz


def pangkat(a, b):
    # Mengembalikan a pangkat b, contoh 2 pangkat 3 = 8
    return a ** b


def sisa_bagi(a, b):
    # Mengembalikan sisa bagi a dengan b, contoh 7 sisa bagi 3 = 1
    # Dicek dulu supaya tidak dibagi nol
    if b == 0:
        return "Error: tidak bisa dibagi nol"
    return a % b
