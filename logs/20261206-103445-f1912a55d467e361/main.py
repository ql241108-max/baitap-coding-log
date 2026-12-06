def ma(chu):
  kq=1
  for i in range(len(chu)):
    for j in range(len(chu)):
      if chu[i]==chu[j]:
        kq=kq*10+j
  return kq
def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
    if ma(a)==ma(b):
      return "True"
    return "False"
a, b = input().split()
print(is_isomorphic(a, b))