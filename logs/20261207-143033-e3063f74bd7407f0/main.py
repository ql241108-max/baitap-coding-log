def diem(chu):
  if len(chu)<4:
    return 0
  elif b not in chu:
    return 0
  for i in chu:
    if i not in a:
      return 0
    elif len(chu)==4:
      return 1
    return len(chu)
a=input().lower()
b=input().lower()
n=int(input())
for i in range(n):
  chu=input().lower()
  print(diem(chu))