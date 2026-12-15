# Write your code here
a=input().split()
k=int(input())
b={}
for i in range(0,len(a),2):
  if int(a[i+1])>k:
    b[a[i]]=int(a[i+1])
print(b)
  
  