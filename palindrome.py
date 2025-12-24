l=int(input())
u=int(input())
for i in range(l,u+1):
    if(str(i)==str(i)[::-1]):
       print(i)
