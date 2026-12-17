t=int(input())
for i in range (t): 
    n,k=map(int,input().split())
    if k>n+1: 
        print ("NO")
        continue
    a=[1]+[3<<i for i in range (n)]
    print ("YES")
    print (len(a))
    print (*a)


