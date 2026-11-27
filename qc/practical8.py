from qiskit import QuantumCircuit
from qiskit.quantum_info import DensityMatrix, Kraus, state_fidelity, purity, entropy
import numpy as np
import matplotlib.pyplot as plt

# Create initial quantum state
qc = QuantumCircuit(1)
qc.h(0)
rho0 = DensityMatrix.from_instruction(qc)

# Bit Flip Channel
def bit_flip(p):
    return Kraus([
        np.sqrt(1 - p) * np.eye(2),
        np.sqrt(p) * np.array([[0, 1], [1, 0]])
    ])

# Phase Flip Channel
def phase_flip(p):
    return Kraus([
        np.sqrt(1 - p) * np.eye(2),
        np.sqrt(p) * np.array([[1, 0], [0, -1]])
    ])

# Amplitude Damping Channel
def amplitude_damping(gamma):
    return Kraus([
        np.array([[1, 0], [0, np.sqrt(1 - gamma)]]),
        np.array([[0, np.sqrt(gamma)], [0, 0]])
    ])

# Define only three noise channels
channels = {
    "Bit Flip": bit_flip,
    "Phase Flip": phase_flip,
    "Amplitude Damping": amplitude_damping
}

# Noise levels
noise_levels = [0.00, 0.25, 0.50, 0.75, 1.00]

results = {}

print("Initial Density Matrix:")
print(rho0.data)

print("Initial Purity:", round(purity(rho0).real, 4))
print("Initial Entropy:", round(entropy(rho0, base=2).real, 4))

# Apply noise channels
for name, channel_function in channels.items():

    results[name] = {
        "Fidelity": [],
        "Purity": [],
        "Entropy": []
    }

    print("\n" + "=" * 50)
    print(name, "CHANNEL")
    print("=" * 50)

    for p in noise_levels:

        channel = channel_function(p)
        rho_final = rho0.evolve(channel)

        fidelity = state_fidelity(rho0, rho_final).real
        state_purity = purity(rho_final).real
        state_entropy = entropy(rho_final, base=2).real

        results[name]["Fidelity"].append(fidelity)
        results[name]["Purity"].append(state_purity)
        results[name]["Entropy"].append(state_entropy)

        print("\nNoise Level:", p)
        print("Fidelity:", round(fidelity, 4))
        print("Purity:", round(state_purity, 4))
        print("Entropy:", round(state_entropy, 4))

        if p == 1.00:
            print("\nDensity Matrix at Maximum Noise:")
            print(np.round(rho_final.data, 4))

# Plot graphs
metrics = ["Fidelity", "Purity", "Entropy"]

for metric in metrics:

    plt.figure(figsize=(8, 5))

    for name in channels:
        plt.plot(
            noise_levels,
            results[name][metric],
            marker='o',
            label=name
        )

    plt.xlabel('Noise Parameter')
    plt.ylabel(metric)
    plt.title(metric + " vs Noise Level")
    plt.xticks(noise_levels)
    plt.grid(True)
    plt.legend()
    plt.show()