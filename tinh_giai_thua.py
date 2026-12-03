def giai_thua(n):
    if n == 0 or n == 1:
        return 1
    return n* giai_thua(n-1)
print(giai_thua(5))
number=int(input("Nhap vao 1 so nguyen duong"))
if not number:
    print("Phai nhap so")
else:
    print(f"{number} != {giai_thua(number)}")


def kiemtra_nt(n):
    if n<2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n%i==0:
            return False
        return True

def kiemtra_nt_dequy(index, n):
    if index>int(n**0.5)+1:
        return True
    if n<2:
        return False
    if n%index:
        return False
    return kiemtra_nt_dequy(index+1, n)
