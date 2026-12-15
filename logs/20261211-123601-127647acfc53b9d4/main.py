def sum_scores_by_course(records):
 # Add your code here
  for course,score in records.item():
      print(course,score)
n=int(input())
records={}
for i in range(n):
  chu,so=input().split()
  if chu not in records:
    records[chu]=int(so)
  else:
    records[chu]+=int(so)
  sum_scores_by_course(records)