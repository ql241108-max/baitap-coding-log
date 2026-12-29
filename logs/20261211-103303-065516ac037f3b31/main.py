def process_scores(data): 
  # Add your code here 
  tb=0
  a=[]
  for ten,diem in data.item():
    tong+=diem
  for ten,diem in data.item():
    if data[ten]>tong:
      a.append(ten)
  return sorted(a)
      

data = eval(input())
print(process_scores(data))