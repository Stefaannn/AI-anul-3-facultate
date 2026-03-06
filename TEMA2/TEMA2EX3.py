import numpy as np

def predict(matrix_input, weights):
    inputs = matrix_input.flatten()
    weighted_sum = np.dot(inputs, weights)
    if weighted_sum > 0:
        output = 1
    else:
        output = 0
        
    return output, weighted_sum

weights = np.array([
    -0.14, 0.06, -0.28,
    -0.93, -0.08, 0.28,
    -0.64, 0.47, -0.85
])

sample_1 = np.array([
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]) 

sample_2 = np.array([
    [0, 1, 0],
    [1, 0, 1],
    [0, 1, 0]
]) 

sample_3 = np.array([
    [0, 1, 0],
    [0, 1, 0],
    [0, 1, 0]
]) 

sample_4 = np.array([
    [1, 1, 0],
    [0, 1, 0],
    [0, 1, 0]
]) 

test_data = [
    {"input": sample_1, "expected_label": 1, "name": "Sample 1 (cifra '1')"},
    {"input": sample_2, "expected_label": 1, "name": "Sample 2 (cifra '1')"},
    {"input": sample_3, "expected_label": 0, "name": "Sample 3 (cifra '0')"},
    {"input": sample_4, "expected_label": 0, "name": "Sample 4 (cifra '0')"}
]

print("--- a) Verificarea raspunsului pentru datele de antrenare ---")

predictions = [] 
correct_predictions_count = 0

for item in test_data:
    sample_input = item["input"]
    expected = item["expected_label"]
    name = item["name"]
    prediction, weighted_sum = predict(sample_input, weights)
    predictions.append(prediction)
    is_correct = (prediction == expected)
    if is_correct:
        correct_predictions_count += 1
        
    print(f"\nTestare: {name}")
    print(f"Suma Ponderata (S): {weighted_sum:.4f}")
    print(f"Iesire Neuron (Y):   {prediction}")
    print(f"Rezultat Asteptat:   {expected}")
    print(f"Clasificare:         {'CORECTA' if is_correct else 'INCORECTA'}")
print("\n\n--- b) Rata de clasificare corecta ---")
total_samples = len(test_data)
accuracy = correct_predictions_count / total_samples
accuracy_percentage = accuracy * 100
print(f"Neuronul a clasificat corect {correct_predictions_count} din {total_samples} exemple de antrenare.")
print(f"Rata de clasificare corecta este: {accuracy_percentage:.2f}%")