from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

simulator = AerSimulator()

#-----------------------------1. Pauli-X Gate------------------------------
qc_x = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_x)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_x.x(0)

print("Pauli-X Gate: ");
print(qc_x.draw())

state2 = Statevector.from_instruction(qc_x)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After Pauli-X Gate")
plt.savefig('PAULI_X.png')
plt.show()
qc_measure = qc_x.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())

#-----------------------------2. Pauli-Y Gate------------------------------
qc_y = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_y)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_y.y(0)

print("Pauli-Y Gate: ");
print(qc_y.draw())

state2 = Statevector.from_instruction(qc_y)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After Pauli-Y Gate")
plt.show()
plt.savefig('PAULI_Y.png')
qc_measure = qc_y.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())

#-----------------------------3. Pauli-Z Gate------------------------------
qc_z = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_z)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_z.z(0)

print("Pauli-Z Gate: ");
print(qc_z.draw())

state2 = Statevector.from_instruction(qc_z)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After Pauli-Z Gate")
plt.show()
plt.savefig('PAULI_Z.png')
qc_measure = qc_z.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())

#-----------------------------4. Hadamard Gate------------------------------
qc_h = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_h)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_h.h(0)

print("Hadamard Gate: ");
print(qc_h.draw())

state2 = Statevector.from_instruction(qc_h)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After Hadamard Gate")
plt.show()
plt.savefig('HADAMARD.png')
qc_measure = qc_h.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())

#-----------------------------5. S Gate------------------------------
qc_s = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_s)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_s.s(0)

print("S Gate: ");
print(qc_s.draw())

state2 = Statevector.from_instruction(qc_s)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After S Gate")
plt.show()
plt.savefig('S.png')
qc_measure = qc_s.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())

#-----------------------------6. T Gate------------------------------
qc_t = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_t)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_t.t(0)

print("T Gate: ");
print(qc_t.draw())

state2 = Statevector.from_instruction(qc_t)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After T Gate")
plt.show()
plt.savefig('T.png')
qc_measure = qc_t.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())

#-----------------------------7. X GATE ON |+> STATE------------------------------
qc_x_plus = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_x_plus)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_x_plus.h(0)
qc_x_plus.x(0)

print("X Gate on |+> State: ");
print(qc_x_plus.draw())

state2 = Statevector.from_instruction(qc_x_plus)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After X Gate on |+> State")
plt.show()
plt.savefig('X_on_plus.png')
qc_measure = qc_x_plus.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())

#-----------------------------8. Y GATE ON |+> STATE------------------------------
qc_y_plus = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_y_plus)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_y_plus.h(0)
qc_y_plus.y(0)

print("Y Gate on |+> State: ");
print(qc_y_plus.draw())

state2 = Statevector.from_instruction(qc_y_plus)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After Y Gate on |+> State")
plt.show()
plt.savefig('Y_on_plus.png')
qc_measure = qc_y_plus.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())

#-----------------------------9. Z GATE ON |+> STATE------------------------------
qc_z_plus = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_z_plus)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_z_plus.h(0)
qc_z_plus.z(0)

print("Z Gate on |+> State: ");
print(qc_z_plus.draw())

state2 = Statevector.from_instruction(qc_z_plus)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After Z Gate on |+> State")
plt.show()
plt.savefig('Z_on_plus.png')
qc_measure = qc_z_plus.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())

#-----------------------------10. H GATE ON |+> STATE------------------------------
qc_h_plus = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_h_plus)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_h_plus.h(0)
qc_h_plus.h(0)

print("H Gate on |+> State: ");
print(qc_h_plus.draw())

state2 = Statevector.from_instruction(qc_h_plus)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After H Gate on |+> State")
plt.show()
plt.savefig('H_on_plus.png')
qc_measure = qc_h_plus.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())

#-----------------------------11. S GATE ON |+> STATE------------------------------
qc_s_plus = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_s_plus)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_s_plus.h(0)
qc_s_plus.s(0)

print("S Gate on |+> State: ");
print(qc_s_plus.draw())

state2 = Statevector.from_instruction(qc_s_plus)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After S Gate on |+> State")
plt.show()
plt.savefig('S_on_plus.png')
qc_measure = qc_s_plus.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())

#-----------------------------12. T GATE ON |+> STATE------------------------------
qc_t_plus = QuantumCircuit(1)
state1 = Statevector.from_instruction(qc_t_plus)
print("Initial State: ", state1);
plot_bloch_multivector(state1, title="Initial State")

qc_t_plus.h(0)
qc_t_plus.t(0)

print("T Gate on |+> State: ");
print(qc_t_plus.draw())

state2 = Statevector.from_instruction(qc_t_plus)
print("Final State: ", state2);
plot_bloch_multivector(state2, title="After T Gate on |+> State")
plt.show()
plt.savefig('T_on_plus.png')
qc_measure = qc_t_plus.copy()
qc_measure.measure_all()
result = simulator.run(qc_measure, shots=1000).result()
print("Measurement Result: ", result.get_counts())