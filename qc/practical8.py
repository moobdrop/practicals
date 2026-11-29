from qiskit import QuantumCircuit
import numpy as np

from qiskit.quantum_info import (
    DensityMatrix,
    Kraus,
    state_fidelity,
    purity,
    entropy
)


# STEP 2: DEFINE IDENTITY AND PAULI MATRICES

I = np.array([
    [1, 0],
    [0, 1]
], dtype=complex)

X = np.array([
    [0, 1],
    [1, 0]
], dtype=complex)

Z = np.array([
    [1, 0],
    [0, -1]
], dtype=complex)


# STEP 3: DEFINE BIT-FLIP CHANNEL

def bit_flip_channel(p: float) -> Kraus:
    """
    Bit-Flip Channel:
    E(rho) = (1-p)rho + pXrhoX
    """

    E0 = np.sqrt(1 - p) * I
    E1 = np.sqrt(p) * X

    return Kraus([E0, E1])


# STEP 4: DEFINE PHASE-FLIP CHANNEL

def phase_flip_channel(p: float) -> Kraus:
    """
    Phase-Flip Channel:
    E(rho) = (1-p)rho + pZrhoZ
    """

    E0 = np.sqrt(1 - p) * I
    E1 = np.sqrt(p) * Z

    return Kraus([E0, E1])


# STEP 5: DEFINE AMPLITUDE DAMPING CHANNEL

def amplitude_damping_channel(gamma: float) -> Kraus:
    """
    Amplitude Damping Channel:
    Represents energy loss from |1> to |0>.
    """

    E0 = np.array([
        [1, 0],
        [0, np.sqrt(1 - gamma)]
    ], dtype=complex)

    E1 = np.array([
        [0, np.sqrt(gamma)],
        [0, 0]
    ], dtype=complex)

    return Kraus([E0, E1])


# STEP 6: PREPARE INITIAL QUANTUM STATE

qc = QuantumCircuit(1)

# Apply Hadamard gate
qc.h(0)

print("INITIAL QUANTUM CIRCUIT:")
print(qc.draw())

# Convert circuit into density matrix
rho0 = DensityMatrix.from_instruction(qc)

print("\nINITIAL DENSITY MATRIX:")
print(rho0)


# STEP 7: CALCULATE INITIAL PURITY AND ENTROPY

initial_purity = purity(rho0)
initial_entropy = entropy(rho0, base=2)

print("\nINITIAL STATE PROPERTIES:")
print("Initial Purity:", round(float(np.real(initial_purity)), 4))
print("Initial Entropy:", round(float(np.real(initial_entropy)), 4))


# STEP 8: DEFINE NOISE LEVELS

noise_levels = [0.00, 0.25, 0.50, 0.75, 1.00]


# STEP 9: DEFINE THE THREE NOISE CHANNELS

channels = {
    "Bit-Flip": bit_flip_channel,
    "Phase-Flip": phase_flip_channel,
    "Amplitude Damping": amplitude_damping_channel
}


# STEP 10: APPLY NOISE CHANNELS AND CALCULATE METRICS

results = {}

for channel_name, channel_function in channels.items():

    print("\n==========================================")
    print("NOISE CHANNEL:", channel_name)
    print("==========================================")

    results[channel_name] = []

    for p in noise_levels:

        # Create noise channel
        channel = channel_function(p)

        # Evolve the initial density matrix
        rho_final = rho0.evolve(channel)

        # Calculate fidelity
        fidelity_value = state_fidelity(rho0, rho_final)

        # Calculate purity
        purity_value = purity(rho_final)

        # Calculate von Neumann entropy
        entropy_value = entropy(rho_final, base=2)

        # Store results
        results[channel_name].append({
            "Noise": p,
            "Fidelity": fidelity_value,
            "Purity": purity_value,
            "Entropy": entropy_value
        })

        # Display results
        print("\nNoise Level:", p)
        print("Final Density Matrix:")
        print(np.round(rho_final.data, 4))

        print("Fidelity:", round(float(np.real(fidelity_value)), 4))
        print("Purity:", round(float(np.real(purity_value)), 4))
        print("Entropy:", round(float(np.real(entropy_value)), 4))


# STEP 11: DISPLAY FINAL DENSITY MATRICES
# AT MAXIMUM NOISE LEVEL (1.00)

print("\n\n========== MAXIMUM NOISE ANALYSIS ==========")

for channel_name, channel_function in channels.items():

    channel = channel_function(1.00)

    rho_final = rho0.evolve(channel)

    print("\nChannel:", channel_name)
    print("Density Matrix at Noise Level 1.00:")
    print(np.round(rho_final.data, 4))


# STEP 12: DISPLAY SUMMARY TABLE

print("\n\n========== SUMMARY OF RESULTS ==========")

for channel_name, records in results.items():

    print("\nChannel:", channel_name)
    print("-" * 65)

    print(
        f"{'Noise':<12}"
        f"{'Fidelity':<15}"
        f"{'Purity':<15}"
        f"{'Entropy':<15}"
    )

    print("-" * 65)

    for row in records:

        print(
            f"{row['Noise']:<12.2f}"
            f"{row['Fidelity']:<15.4f}"
            f"{row['Purity']:<15.4f}"
            f"{row['Entropy']:<15.4f}"
        )
        
# https://chatgpt.com/s/t_6b09ccf38a608191b64d7b94107afcae