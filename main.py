a = list(map(int, input().split(',')))

s = []
ans = []

for i in range(len(a)-1, -1, -1):

    while s and s[-1] <= a[i]:
        s.pop()

    if s:
        ans.append(s[-1])
    else:
        ans.append(-1)

    s.append(a[i])

ans.reverse()
print(ans)