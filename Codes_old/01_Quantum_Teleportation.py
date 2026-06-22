# Quantum Teleportation
# Qiskit Implementation with detailed explanations

# from qiskit import QuantumCircuit, Aer, execute
# from qiskit import QuantumRegister, ClassicalRegister

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer



# Step 1: Create quantum and classical registers
qr = QuantumRegister(3)  # 3 qubits for computation
cr = ClassicalRegister(3)  # 3 classical bits to store results

# Step 2: Create quantum circuit
qc = QuantumCircuit(qr, cr)  # Combine registers into a circuit

# Step 3: Apply gates
qc.h(qr[0])  # Create superposition on first qubit
qc.cx(qr[0], qr[1])  # Entangle qubit 0 and 1

# Step 4: Measurement
qc.measure(qr, cr)  # Measure all qubits

# Step 5: Execute circuit
backend = Aer.get_backend('qasm_simulator')  # Use simulator
# job = execute(qc, backend, shots=1024)  # Run 1024 times
compiled = transpile(qc, backend,optimization_level=0)
job = backend.run(compiled)

# Step 6: Get results
result = job.result()  # Get computation result
counts = result.get_counts()  # Extract measurement counts

# Step 7: Output
print(counts)  # Display result
