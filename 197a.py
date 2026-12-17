t=int(input())
for i in range (t): 
    n=int(input())
    s=input() 
    a=0 
    for j in range (n): 
        if s[j]==s[j+1] and (j==0 or s[j-1]!=s[j]): 
            a+=1 
    print (a)

    

    