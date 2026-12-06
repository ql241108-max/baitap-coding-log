def is_prime_number(x:int) -> bool:
  if x>1:
    for i in range(2,x):
      if x%i==0:
        return "False"
    return "True"
  else:
    return "False"
x = int(input())
print(is_prime_number(x))