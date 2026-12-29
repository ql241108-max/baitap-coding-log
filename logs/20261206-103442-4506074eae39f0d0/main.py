def factorial(n: int) -> int:
    kq=1
    for i in range(1,n+1):
      kq*=i
    return kq
n = int(input())
print(factorial(n))