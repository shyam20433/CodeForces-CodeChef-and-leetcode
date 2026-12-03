class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        def dfs(i,visited,index):
            visited.add(i)
            index.append(i)
            for neigh in adj[i]:
                if neigh not in visited:
                    dfs(neigh,visited,index)
        adj=defaultdict(list)

        for a,b in pairs:
            adj[a].append(b)
            adj[b].append(a)
        res=["."]*(len(s))
        visited=set()
        for i in range(len(s)):
            if i not in visited:
                index=[]
                dfs(i,visited,index)
                characters=[s[i] for i in index]
                index.sort()
                characters.sort()

                for i in range(len(index)):
                    res[index[i]]=characters[i]
        return "".join(res)
        

        