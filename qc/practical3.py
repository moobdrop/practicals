from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector
import matplotlib.pyplot as plt

#-----------------------------1. Pauli-X Gate------------------------------
print("Pauli X Gate ");
qc_x = QuantumCircuit(1)

state1 = Statevector.from_instruction(qc_x)
qc_x.x(0)
state2 = Statevector.from_instruction(qc_x)

print("Initial State: ",state1);
print("Final State: ",state2);

fig1 = plot_bloch_multivector(state1);
fig1.text(0.5,0.002, "Before Gate", ha="center", fontsize=12)
plt.show()
fig2 = plot_bloch_multivector(state2);
fig2.text(0.5,0.002, "After X-Gate", ha="center", fontsize=12)
plt.show()

#-----------------------------2. Pauli-Y Gate------------------------------
print("Pauli Y Gate ");
qc_y = QuantumCircuit(1)

state1 = Statevector.from_instruction(qc_y)
qc_y.y(0)
state2 = Statevector.from_instruction(qc_y)

print("Initial State: ",state1);
print("Final State: ",state2);

fig1 = plot_bloch_multivector(state1);
fig1.text(0.5,0.002, "Before Gate", ha="center", fontsize=12)
plt.show()
fig2 = plot_bloch_multivector(state2);
fig2.text(0.5,0.002, "After Y-Gate", ha="center", fontsize=12)
plt.show()

#-----------------------------3. Pauli-Z Gate------------------------------
print("Pauli Z Gate ");
qc_z = QuantumCircuit(1)

state1 = Statevector.from_instruction(qc_z)
qc_z.z(0)
state2 = Statevector.from_instruction(qc_z)

print("Initial State: ",state1);
print("Final State: ",state2);

fig1 = plot_bloch_multivector(state1);
fig1.text(0.5,0.002, "Before Gate", ha="center", fontsize=12)
plt.show()
fig2 = plot_bloch_multivector(state2);
fig2.text(0.5,0.002, "After Z-Gate", ha="center", fontsize=12)
plt.show()

#-----------------------------4. Hadamard Gate------------------------------
print("Hadamrd Gate ");
qc_h = QuantumCircuit(1)

state1 = Statevector.from_instruction(qc_h)
qc_h.h(0)
state2 = Statevector.from_instruction(qc_h)

print("Initial State: ",state1);
print("Final State: ",state2);

fig1 = plot_bloch_multivector(state1);
fig1.text(0.5,0.002, "Before Gate", ha="center", fontsize=12)
plt.show()
fig2 = plot_bloch_multivector(state2);
fig2.text(0.5,0.002, "After H-Gate", ha="center", fontsize=12)
plt.show()

#-----------------------------5. S Gate------------------------------
print("S Gate ");
qc_s = QuantumCircuit(1)

state1 = Statevector.from_instruction(qc_s)
qc_s.h(0)
qc_s.s(0)
state2 = Statevector.from_instruction(qc_s)

print("Initial State: ",state1);
print("Final State: ",state2);

fig1 = plot_bloch_multivector(state1);
fig1.text(0.5,0.002, "Before Gate", ha="center", fontsize=12)
plt.show()
fig2 = plot_bloch_multivector(state2);
fig2.text(0.5,0.002, "After S-Gate", ha="center", fontsize=12)
plt.show()

#-----------------------------6. T Gate------------------------------
print("T Gate ");
qc_t = QuantumCircuit(1)

state1 = Statevector.from_instruction(qc_t)
qc_t.h(0)
qc_t.t(0)
state2 = Statevector.from_instruction(qc_t)

print("Initial State: ",state1);
print("Final State: ",state2);

fig1 = plot_bloch_multivector(state1);
fig1.text(0.5,0.002, "Before Gate", ha="center", fontsize=12)
plt.show()
fig2 = plot_bloch_multivector(state2);
fig2.text(0.5,0.002, "After T-Gate", ha="center", fontsize=12)
plt.show()