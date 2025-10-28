a,b = map(int,input().split())
gcd = 1
n = min(a,b)
while True:
    if a%n == 0 and b%n == 0:
        gcd = n
        break
    else:
        n -= 1
print(gcd)
