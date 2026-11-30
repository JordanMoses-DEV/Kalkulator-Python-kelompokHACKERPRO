# Operasi lanjut kalkulator: kali dan bagi
# Dikerjakan oleh Yehekiel


def kali(a, b):
    # Mengembalikan hasil a dikali b
    return a * b


def bagi(a, b):
    # Mengembalikan hasil a dibagi b
    # Angka tidak boleh dibagi nol, jadi dicek dulu
    if b == 0:
        return "Error: tidak bisa dibagi nol"
    return a / b
