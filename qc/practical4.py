from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# PART A: CNOT GATE Implementation

qc_cnot = QuantumCircuit(2)

state_before_cnot = Statevector.from_instruction(qc_cnot)
print("Statevector before CNOT gate:", state_before_cnot)
print("Measurement probabilities before CNOT gate:", state_before_cnot.probabilities_dict())

qc_cnot.x(0);
qc_cnot.cx(0,1);

print("CNOT Gate Circuit:");
print(qc_cnot.draw())

state_after_cnot = Statevector.from_instruction(qc_cnot)
print("Statevector after CNOT gate:", state_after_cnot)
print("Measurement probabilities after CNOT gate:", state_after_cnot.probabilities_dict())


# PART B: Entangled Bell State using CNOT Gate

qc_bell = QuantumCircuit(2);

state_before_bell = Statevector.from_instruction(qc_bell)
print("Statevector before Bell state:", state_before_bell)
print("Measurement probabilities before Bell state:", state_before_bell.probabilities_dict())

qc_bell.h(0);
qc_bell.cx(0,1);

print("Bell State Circuit:");
print(qc_bell.draw())

state_after_bell = Statevector.from_instruction(qc_bell)
print("Statevector after Bell state:", state_after_bell)
print("Measurement probabilities after Bell state:", state_after_bell.probabilities_dict())


# PART C: SWAP Gate Implementation

qc_swap = QuantumCircuit(2);

state_before_swap = Statevector.from_instruction(qc_swap)
print("Statevector before SWAP gate:", state_before_swap)
print("Measurement probabilities before SWAP gate:", state_before_swap.probabilities_dict())

qc_swap.x(0);
qc_swap.swap(0,1);

print("SWAP Gate Circuit:");
print(qc_swap.draw())

state_after_swap = Statevector.from_instruction(qc_swap)
print("Statevector after SWAP gate:", state_after_swap)
print("Measurement probabilities after SWAP gate:", state_after_swap.probabilities_dict())