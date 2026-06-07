ans = []

n = int(input())

for i in range(n):
    ans.append(list(map(int, input().split())))

m = len(ans[0])

for j in range(m):
    for i in range(n):
        print(ans[i][j], end=" ")
    print()