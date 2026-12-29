def fib(n: int) -> int:
  n0=0
  n1=1
  for i in range(2,n+1):
    n=n0+n1
    n0=n1
    n1=n
  return n
n = int(input())
print(fib(n))