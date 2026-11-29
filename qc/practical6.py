from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, DensityMatrix

def generate_bell_state(state_type):
    qc = QuantumCircuit(2);
    
    qc.h(0);
    qc.cx(0,1);
    
    if state_type == "Phi-":
        qc.z(0);
    elif state_type == "Psi+":
        qc.x(1);
    elif state_type == "Psi-":
        qc.x(1);
        qc.z(0);
    
    state = Statevector.from_instruction(qc)
    density_mat = DensityMatrix(state)
    
    print("\nBell State: ", state_type);
    print("\n Quantum Circuit: ");
    print(qc.draw());
    
    print("\n Statevector: ", state);
    
    print("\nMeasurement Probabilities: ", state.probabilities_dict());
    
    print("\nDensity Matrix: \n", density_mat.data);
    
    print("\nDiagonal Population Probabilities: ", density_mat.diagonal());
    
    return state, density_mat

generate_bell_state("Phi+")
generate_bell_state("Phi-")
generate_bell_state("Psi+")
generate_bell_state("Psi-")