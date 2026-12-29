def process_scores(data): 
  tb=0
  a=[]
  for ten,diem in data:
    tong+=diem
  for ten,diem in data:
    if data[ten]>tong:
      a.append(ten)
  return sorted(a)
data = eval(input())
print(process_scores(data))