def process_scores(data): 
  tb=0
  a=[]
  for ten,diem in data:
    tb+=diem
  tb=tb/len(data)
  for ten,diem in data:
    if diem >= tb:
      a.append(ten)
  return tuple(tb,sorted(a))
data = eval(input())
print(process_scores(data))