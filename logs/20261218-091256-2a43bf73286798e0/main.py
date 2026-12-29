# Write your code here
a=eval(input())
c=[]
l=[]
for i in a:
  if i%2==0:
    c.append(i)
  else:
    l.append(i)
c=sorted(c)
l=sorted(l,reverse=True)
print(c+l)