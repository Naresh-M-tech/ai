def vacuum(room):
    for i in range(len(room)):
        for j in range(len(room[0])):
            if room[i][j]==1:
                room[i][j]=0
    return room

room = [[1,0],
        [1,1]]

print("Before Cleaning:", room)
cleaned = vacuum(room)
print("After Cleaning:", cleaned)
