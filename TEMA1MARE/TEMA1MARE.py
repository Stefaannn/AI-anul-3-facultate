import numpy as np
from sklearn.datasets import load_iris


iris = load_iris()
data = iris.data
target = iris.target

two_class_indices = np.where((target == 0) | (target == 1))[0]
two_class_data = data[two_class_indices]
two_class_target = target[two_class_indices] 
setosa_indices_full = np.where(two_class_target == 0)[0]
versicolor_indices_full = np.where(two_class_target == 1)[0]

training_indices_rel = np.concatenate([setosa_indices_full[:5], versicolor_indices_full[:5]])

training_data = two_class_data[training_indices_rel]
training_target = np.where(two_class_target[training_indices_rel] == 0, 1, -1)

test_indices_rel = np.concatenate([setosa_indices_full[5:], versicolor_indices_full[5:]])
test_data = two_class_data[test_indices_rel]
test_target = np.where(two_class_target[test_indices_rel] == 0, 1, -1)

num_features = training_data.shape[1] 
weights = np.random.rand(num_features)
learning_rate = 0.1
max_epochs = 100

def calculate_net(input_vector, weights):
    return np.dot(weights, input_vector)

def activation_function(net):
    return np.sign(net)

print("Instruire perceptron:")
print("--------------------")

for epoch in range(max_epochs):
    total_error = 0

    for i in range(len(training_data)):
        input_vector = training_data[i]
        target_output = training_target[i]

        net = calculate_net(input_vector, weights)
        output = activation_function(net)

        error = target_output - output
        total_error += np.abs(error) 
        weights += learning_rate * error * input_vector

    print(f'Epoca {epoch + 1}, Eroare totala: {total_error}')

    if total_error == 0:
        print("Antrenare completa, eroarea a devenit 0.")
        break

print("\nTestare perceptron:")
print("------------------")
correct_predictions = 0
for i in range(len(test_data)):
    input_vector = test_data[i]
    target_output = test_target[i]

    net = calculate_net(input_vector, weights)
    output = activation_function(net)

    if output == target_output:
        correct_predictions += 1
    print(f'Input: {input_vector}, Iesire prevazuta: {output}, Raspuns dorit: {target_output}')
accuracy = (correct_predictions / len(test_data)) * 100
print(f'\nProcent clasificare corecta pe cele {len(test_data)} de mostre de test: {accuracy:.2f}%')