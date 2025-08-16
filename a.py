n = int(input())
for _ in range (n):
    a,b,c = map(int, input().split())
    d=int(c/30)
    e=d+a 
    if e%b==0:
        print(int (e/b))
    elif e>b and e%b!=0:
        print (int(e/b+1))
    elif a<b:
        print(1)