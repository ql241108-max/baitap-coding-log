def np(so):
  a=1
  while so>0:
    a=a*10+so%2
    so=so//2
  return a
def hamming_distance(x: int, y: int) -> int:
    a,b=np(x),np(y)
    kc=0
    if a>b:
      a,b=b,a
    while len(str(a))!=len(str(b)):
      a=a*10
    for i in range(len(str(a))):
      if str(a)[i]!=str(b)[i]:
        kc+=1
    return kc
x, y = map(int, input().split())
print(hamming_distance(x, y))