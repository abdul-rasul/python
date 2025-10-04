#Daxil edilmiş natural ədədin sadə olub-olmadığını 
# çıxışa verən proqramın altproqramını (funksiyasını) Python dilində yazın

def sade(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
number = int(input())

if sade(number):
    print(f"{number} sadedir")
else:
    print(f"{number} sade deyil")

