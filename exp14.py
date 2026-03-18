from collections import deque

def bfs():
    start = (3,3,1)
    goal = (0,0,0)
    q = deque([(start, [])])
    visited = set()

    while q:
        (m,c,b), path = q.popleft()
        if (m,c,b) in visited:
            continue
        visited.add((m,c,b))

        if (m,c,b)==goal:
            return path+[(m,c,b)]

        moves=[(1,0),(2,0),(0,1),(0,2),(1,1)]
        for dm,dc in moves:
            if b==1:
                nm, nc = m-dm, c-dc
                nb=0
            else:
                nm, nc = m+dm, c+dc
                nb=1

            if 0<=nm<=3 and 0<=nc<=3 and (nm==0 or nm>=nc) and ((3-nm)==0 or (3-nm)>=(3-nc)):
                q.append(((nm,nc,nb), path+[(m,c,b)]))

solution = bfs()
for state in solution:
    print(state)
