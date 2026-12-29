def sum_scores_by_course(records):
 # Add your code here
  kq=[]
  for course,score in records.item():
    if course not in kq:
      kq.append(course)
    return kq
n=int(input())
records={}
for i in range(n):
  chu,so=input().split()
  if chu not in records:
    records[chu]=int(so)
  else:
    records[chu]+=int(so)
print(records)