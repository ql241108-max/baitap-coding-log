# Write your code here
def kt(a):
  for i in range(len(a)-3):
    if (a[i+1]-a[i])!==(a[i+2]-a[i+1]):
      return "Vo danh"
  if a[1]-a[0]>0:
    return "Tang"
  else:
    return "Giam"
a=map(int,input().split())
print(kt(a))