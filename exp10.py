from queue import PriorityQueue
goal = (1,2,3,4,5,6,7,8,0)
def h(state):
    return sum(abs((val-1)//3 - i//3) + abs((val-1)%3 - i%3)
               for i, val in enumerate(state) if val != 0)
def solve(start):
    pq = PriorityQueue()
    pq.put((h(start), start))
    visited = set()
    while not pq.empty():
        _, state = pq.get()
        if state == goal:
            return True
        visited.add(state)

        i = state.index(0)
        moves = []
        if i%3>0: moves.append(i-1)
        if i%3<2: moves.append(i+1)
        if i//3>0: moves.append(i-3)
        if i//3<2: moves.append(i+3)

        for m in moves:
            new = list(state)
            new[i], new[m] = new[m], new[i]
            new = tuple(new)
            if new not in visited:
                pq.put((h(new), new))
    return False
print(solve((2,8,3,1,6,4,7,0,5)))
