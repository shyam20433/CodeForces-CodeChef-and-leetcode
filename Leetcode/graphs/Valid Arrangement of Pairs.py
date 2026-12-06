class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj=defaultdict(list)
        inDegree=defaultdict(int)
        outDegree=defaultdict(int)
        for a,b in pairs:
            adj[a].append(b)
            inDegree[b]+=1
            outDegree[a]+=1
        start=pairs[0][0]
        for node in outDegree:
            if outDegree[node]-inDegree[node]==1:
                start=node
                break
        res=[]
        def dfs(node):
            while adj[node]:
                nextNode=adj[node].pop()
                dfs(nextNode)
                res.append([node,nextNode])
        dfs(start)
        return res[::-1]
