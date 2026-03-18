move(monkey, chair).
move(chair, banana).
grab(monkey, banana).

can_get_banana :-
    move(monkey, chair),
    move(chair, banana),
    grab(monkey, banana).