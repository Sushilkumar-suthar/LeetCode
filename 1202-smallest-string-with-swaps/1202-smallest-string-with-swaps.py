class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX == rootY:
                return

            if rank[rootX] < rank[rootY]:
                parent[rootX] = rootY

            elif rank[rootX] > rank[rootY]:
                parent[rootY] = rootX

            else:
                parent[rootY] = rootX
                rank[rootX] += 1

        for a, b in pairs:
            union(a, b)

        from collections import defaultdict

        groups = defaultdict(list)

        for i in range(n):
            root = find(i)
            groups[root].append(s[i])

        for root in groups:
            groups[root].sort(reverse=True)

        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)