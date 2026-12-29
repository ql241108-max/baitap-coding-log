def sum_scores_by_course(records):
 # Add your code here
  kq=[]
  for i in records:
    if i not in kq:
      kq.append(i)
  return kq
n=int(input())
records={}
for i in range(n):
  chu,so=input().split()
  records[chu]=int(so)
print(records)