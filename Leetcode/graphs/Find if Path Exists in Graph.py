class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if source==destination:return True
        adj=defaultdict(list)
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited=set()
        queue=deque()
        queue.append(source)
        print(adj)
        while queue:
            node=queue.popleft()
            if node==destination:return True
            visited.add(node)
            for neigh in adj[node]:
                if neigh not in visited:
                    queue.append(neigh)
        return False
        # def dfs(node):
        #     nonlocal ans
        #     print(node)
        #     if node==destination:
        #         ans=True
        #         return
        #     visited.add(node)
        #     for neigh in adj[node]:
        #         if neigh not in visited:
        #             dfs(neigh)
        # dfs(source)
        # return ans

            
        