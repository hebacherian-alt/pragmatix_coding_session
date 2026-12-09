n=int(input("enter balance amount:"))
c100=n//100
rem100=n%100

c50=rem100//50
rem50=rem100%50

c20=rem50//20
rem20=rem50%20

c10=rem20//10
rem10=rem20%10

c5=rem10//5
rem5=rem10%5

c2=rem5//2
rem2=rem5%2

c1=rem2//1

print(c100+c50+c20+c10+c5+c2+c1)






