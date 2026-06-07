ans = []

n = int(input())

for i in range(n):
    ans.append(list(map(int, input().split())))
pd = 0
sd = 0

for i in range(n):
    for j in range(n):
        if(i == j):
            pd += ans[i][j]
        if(j == n-1-i):
            sd += ans[i][j]

print(f"Primary Diagonal Sum = {pd}")
print(f"Secondary Diagonal Sum = {sd}")