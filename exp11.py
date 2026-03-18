def solve(n):
    board = [-1]*n

    def safe(r,c):
        for i in range(r):
            if board[i]==c or abs(board[i]-c)==r-i:
                return False
        return True

    def backtrack(r):
        if r==n:
            print(board)
            return
        for c in range(n):
            if safe(r,c):
                board[r]=c
                backtrack(r+1)
                board[r]=-1

    backtrack(0)

solve(8)
