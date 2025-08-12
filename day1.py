rows = int(input("Enter the rows:"))
for i in range(0,5):
   for j in range(0,i*2+1):
        if (j <=i):
            print((i-j)+1,end="")
        else:
            print((i-j)+1,end="")
   print()
