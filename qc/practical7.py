from qiskit import QuantumCircuit
from qiskit.quantum_info import (
    Statevector,
    DensityMatrix,
    partial_trace,
    schmidt_decomposition,
    purity
)

import numpy as np


# STEP 2: DEFINE A FUNCTION TO ANALYZE QUANTUM STATES

def analyze_state(name, qc):

    print("\n====================================")
    print(name)
    print("====================================")

    # Generate statevector
    sv = Statevector.from_instruction(qc)

    print("\nQuantum Circuit:")
    print(qc.draw())

    print("\nStatevector:")
    print(sv)

    # Create full density matrix
    rho_AB = DensityMatrix(sv)

    print("\nFull Density Matrix:")
    print(np.round(rho_AB.data, 4))

    # Perform Schmidt decomposition
    decomposition = schmidt_decomposition(sv, qargs=[0])

    # Extract Schmidt coefficients
    coefficients = [abs(term[0]) for term in decomposition]

    print("\nSchmidt Coefficients:")
    print(np.round(coefficients, 6))

    # Calculate Schmidt rank
    schmidt_rank = sum(c > 1e-10 for c in coefficients)

    print("Schmidt Rank:", schmidt_rank)

    # Calculate reduced density matrix of qubit 0
    rho_A = partial_trace(rho_AB, qargs=[1])

    print("\nReduced Density Matrix of Qubit 0:")
    print(np.round(rho_A.data, 4))

    # Calculate subsystem purity
    subsystem_purity = purity(rho_A).real

    print("Subsystem Purity:", round(subsystem_purity, 4))

    # Determine whether the state is entangled
    if schmidt_rank > 1:
        print("Result: Entangled State")
    else:
        print("Result: Separable State")


# STEP 3: CREATE MAXIMALLY ENTANGLED BELL STATE

qc_bell = QuantumCircuit(2)

qc_bell.h(0)
qc_bell.cx(0, 1)

analyze_state("MAXIMALLY ENTANGLED BELL STATE", qc_bell)


# STEP 4: CREATE SEPARABLE PRODUCT STATE

qc_product = QuantumCircuit(2)

qc_product.h(0)

analyze_state("SEPARABLE PRODUCT STATE", qc_product)
