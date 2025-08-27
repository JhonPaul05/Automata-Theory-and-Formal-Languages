# Automata Theory and Formal Languages - Laboratory 1
# DFA/NFA simulation for given automata diagrams

# -------------------------
# Automaton 1
# -------------------------
# States: a, b, c
# Start state: a
# Accepting state: c
# Transitions:
# a --0--> a
# a --1--> b
# b --0--> c
# b --1--> a
# c --0--> b
# c --1--> c (loop)

automaton1 = {
    'a': {'0': 'a', '1': 'b'},
    'b': {'0': 'c', '1': 'a'},
    'c': {'0': 'b', '1': 'c'}
}
start1 = 'a'
accept1 = {'c'}


# -------------------------
# Automaton 2
# -------------------------
# States: q0, q1, q2, q3
# Start state: q0
# Accepting state: q0 (highlighted)
# Transitions: square movement
# q0 --a--> q1, q0 --b--> q2
# q1 --a--> q3, q1 --b--> q0
# q2 --a--> q0, q2 --b--> q3
# q3 --a--> q2, q3 --b--> q1

automaton2 = {
    'q0': {'a': 'q1', 'b': 'q2'},
    'q1': {'a': 'q3', 'b': 'q0'},
    'q2': {'a': 'q0', 'b': 'q3'},
    'q3': {'a': 'q2', 'b': 'q1'}
}
start2 = 'q0'
accept2 = {'q0'}


# -------------------------
# DFA Simulator
# -------------------------
def simulate(automaton, start, accept, string):
    state = start
    for ch in string:
        if ch not in automaton[state]:
            return False
        state = automaton[state][ch]
    return state in accept


# -------------------------
# Test Examples
# -------------------------

# Automaton 1 tests
examples1 = ["10", "110", "1011", "0", "111", "1000"]
print("Automaton 1 Results:")
for s in examples1:
    print(f"{s} -> {'ACCEPTED' if simulate(automaton1, start1, accept1, s) else 'REJECTED'}")

print("\n")

# Automaton 2 tests
examples2 = ["", "ab", "aba", "abba", "bb", "aa"]
print("Automaton 2 Results:")
for s in examples2:
    print(f"{s} -> {'ACCEPTED' if simulate(automaton2, start2, accept2, s) else 'REJECTED'}")