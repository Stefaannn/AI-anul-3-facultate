import numpy as np
W = np.array([
    [0, 1, -1],
    [1, 0, -1],
    [-1, -1, 0]
])

def sgn(x):
    return np.where(x >= 0, 1, -1)

def update_network_async(state):
    new_state = state.copy()
    changed = False
    for i in range(3):
        h_i = np.dot(W[i, :], new_state)

        output_i = sgn(h_i)
        if new_state[i] != output_i:
            new_state[i] = output_i
            changed = True
            
    return new_state, changed

def find_stable_state(initial_state):
    current_state = initial_state.copy()
    max_iterations = 100 
    
    for _ in range(max_iterations):
        next_state, has_changed = update_network_async(current_state)
        
        if not has_changed:
            return next_state
        
        current_state = next_state
        
    print(f"Atentie: Reteaua nu s-a stabilizat pentru {initial_state}")
    return current_state

print("--- Testarea Stabilitatii Retelei Hopfield ---")
print(f"Matricea de Ponderi (W):\n{W}\n")

initial_states = [
    np.array([-1, -1, -1]),
    np.array([-1, -1, +1]),
    np.array([-1, +1, -1]),
    np.array([-1, +1, +1]),
    np.array([+1, -1, -1]),
    np.array([+1, -1, +1]),
    np.array([+1, +1, -1]),
    np.array([+1, +1, +1])
]

stable_states_found = set()
results = []

for start_state in initial_states:
    stable_state = find_stable_state(start_state)
    stable_states_found.add(tuple(stable_state)) 
    results.append(f"Start: {start_state}  ->  Stabil: {stable_state}")

print("Evolutia starilor:")
for res in results:
    print(res)

print("\n--- Iesirile Stabile (Atractorii) Retelei ---")
print(f"Reteaua are {len(stable_states_found)} stari stabile:")
for s in stable_states_found:
    print(np.array(s))