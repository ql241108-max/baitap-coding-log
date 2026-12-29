so=list(map(int,input().split()))
kq={'positives':0,'negatives':0,'zeros':0}
for i in so:
  if i==0:
    d['zeros']+=1
  elif i>0:
    d['positives']+=1
  else:
    d['negatives']+=1
print(kq)