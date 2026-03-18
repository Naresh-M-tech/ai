from collections import deque

def water_jug(x,y,z):
    q = deque([(0,0)])
    visited = set()

    while q:
        a,b = q.popleft()
        if (a,b) in visited:
            continue
        visited.add((a,b))

        if a==z or b==z:
            return (a,b)

        q.extend([
            (x,b), (a,y),
            (0,b), (a,0),
            (max(0,a-(y-b)), min(y,a+b)),
            (min(x,a+b), max(0,b-(x-a)))
        ])
    return "No solution"

print(water_jug(4,3,2))
