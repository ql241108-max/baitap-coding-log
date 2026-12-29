def kiemtra(chu):
  diem=0
  chu=chu.lower()
  dem=0
  if len(chu)<4:
    return diem
  elif b not in chu:
    return diem
  for i in chu:
    if i not in a:
      return diem
  if len(chu)==4:
    return 1
  elif len(set(chu))>=7:
    diem=len(chu)+7
  else:
    diem=len(chu)
  return diem
a=input().lower()
b=input().lower()
n=int(input())
tong=0
for i in range(n):
  chu=input()
  kq=kiemtra(chu)
  tong=tong+kq
  print(f"{chu} {kq}")
print(f"Total: {tong}")