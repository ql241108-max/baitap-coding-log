def fib(n: int) -> int:
    # Add your code here
  gt1,gt2=0,1
  if n>2:
    for i in range(1,n):
      gtn=gt1+gt2
      gt1=gt2
      gt2=gtn
    return gtn
  else:
    return n

n = int(input())
print(fib(n))