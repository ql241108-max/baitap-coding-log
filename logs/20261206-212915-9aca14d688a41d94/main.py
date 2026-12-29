a=input().split()
kq={}
for i in range(0,len(a),2):
  kq[a[i+1]]=a[i]
print(kq)
