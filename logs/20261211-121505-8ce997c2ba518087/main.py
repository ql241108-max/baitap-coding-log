def process_scores(data): 
  if data==[]:
    return (0.0,[])
  tb=0
  a=[]
  for ten,diem in data:
    tb+=diem
  tb=tb/len(data)
  for ten,diem in data:
    if diem >= tb:
      a.append(ten)
  return (tb,sorted(a))
data = eval(input())
print(process_scores(data))
a=["chi"]
print(a)