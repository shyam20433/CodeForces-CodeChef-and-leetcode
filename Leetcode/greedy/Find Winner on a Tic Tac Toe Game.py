class Solution:
    def tictactoe(self, moves: list[list[int]]) -> str:
        board=[["."]*3 for i in range(3)]
        for i,move in enumerate(moves):
            player="A" if i%2==0 else "B"
            a,b=move
            board[a][b]=player
        print(board)
        
        for row in board:
            if set(row)=={'A'}:
                return "A"
            if set(row)=={'B'}:
                return "B"
        for i in range(3):
            col=[]
            for j in range(3):
                col.append(board[j][i])
            if set(col)=={'A'}:
                return "A"
            if set(col)=={'B'}:
                return "B"
        dia=[]
        for i in range(3):
            dia.append(board[i][i])
        print(set(dia))
        if set(dia)=={'A'}:return "A"
        if set(dia)=={'B'}:return "B"
        dia=[]
        col=0
        for i in range(3-1,-1,-1):
            dia.append(board[col][i])
            col+=1
        print(dia)
        if set(dia)=={'A'}:return "A"
        if set(dia)=={'B'}:return "B"
        if len(moves)==9:
            return "Draw"

        return "Pending"