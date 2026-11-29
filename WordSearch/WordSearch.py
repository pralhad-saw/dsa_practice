class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows,cols= len(board),len(board[0])

        def dfs(row,col,word_index):
            
            if word_index==len(word):
                return True

            if row<0 or col<0 or row>=rows or col>= cols or board[row][col]!=word[word_index]:
                return False

            temp,board[row][col]=board[row][col],'#'

            if dfs(row+1,col,word_index+1) or dfs(row-1,col,word_index+1) or dfs(row,col+1,word_index+1) or dfs(row,col-1,word_index+1):
                return True
            board[row][col] = temp  
            return False

        for r in range(rows):
            for c in range(cols):
                if board[r][c]==word[0]:
                    if dfs(r,c,0):
                        return True
        return False
