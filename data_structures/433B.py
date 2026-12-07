n = int(input())
a = list(map(int, input().split()))

b = sorted(a)

prefix_a = [0] * (n + 1)
prefix_b = [0] * (n + 1)

for i in range(n):
    prefix_a[i + 1] = prefix_a[i] + a[i]
    prefix_b[i + 1] = prefix_b[i] + b[i]
    
m = int(input())

for _ in range(m):
    t, l, r = map(int, input().split())

    if t == 1:
        print(prefix_a[r] - prefix_a[l - 1])
    else:
        print(prefix_b[r] - prefix_b[l - 1])