def classifyNumber(n):
    # add your code here
  tong=0
  for i in range(n):
    if n%i==0:
      tong+=i
  if tong==n:
    return 0
  elif tong<n:
    return -1
  elif tong>n:
    return 1

n = int(input())
print(classifyNumber(n))