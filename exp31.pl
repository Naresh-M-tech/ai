bird(parrot).
bird(penguin).

canfly(parrot).

fly(X) :-
    bird(X),
    canfly(X).