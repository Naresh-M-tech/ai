symptom(fever, flu).
symptom(cough, flu).
symptom(headache, migraine).

diagnose(S,D) :- symptom(S,D).