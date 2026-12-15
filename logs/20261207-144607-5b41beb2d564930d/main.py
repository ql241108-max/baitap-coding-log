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
  for j in a:
    if len(chu)>4 and j not in chu:
      return len(chu)
  return len(chu)+7
a=input().lower()
b=input().lower()
n=int(input())
t=0
for i in range(n):
  chu=input()
  t+=diem(chu.lower())
  print(chu,diem(chu.lower()))
  
print("Total:",t)