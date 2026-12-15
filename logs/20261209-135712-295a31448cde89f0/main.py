# Write your code here
def kt(a):
  for i in range(len(a)-2):
    if a[i+1]-a[i]==0:
      return "Vo danh"
    elif (a[i+1]-a[i]>0)!=(a[i+2]-a[i+1]>0):
      return "Vo danh"
    
  if a[1]-a[0]>0:
    return "Tang"
  else:
    return "Giam"
a=list(map(int,input().split()))
print(kt(a))