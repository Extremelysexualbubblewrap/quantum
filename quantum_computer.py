import argparse
import boto3
from braket.aws import AwsDevice
from braket.devices import LocalSimulator
from braket.circuits import Circuit

# IMPORTANT: Replace "your-bucket-name" with the name of an S3 bucket you own.
# This bucket must be in the same AWS region you are configured to use for Braket.
S3_BUCKET = "your-bucket-name"
S3_PREFIX = "quantum-results"
s3_folder = (S3_BUCKET, S3_PREFIX)

def get_device(device_type):
    """Gets the Braket device based on the specified type."""
    if device_type == "local":
        print("Using local simulator.")
        return LocalSimulator()
    elif device_type == "aws":
        if S3_BUCKET == "your-bucket-name":
            raise ValueError("Please update the S3_BUCKET variable in quantum_computer.py with a real S3 bucket name.")

        print("Connecting to AWS Braket SV1 on-demand simulator...")
        # Note: AWS credentials must be configured for this to work.
        # The region is determined by your AWS CLI configuration.
        return AwsDevice("arn:aws:braket:::device/quantum-simulator/amazon/sv1")
    else:
        raise ValueError("Invalid device type specified. Choose 'local' or 'aws'.")

def create_bell_state_circuit():
    """Creates a quantum circuit that prepares a Bell state."""
    c = Circuit()
    c.h(0)
    c.cnot(0, 1)
    return c

def generate_random_number_circuit(n_bits):
    """Creates a quantum circuit for generating random numbers."""
    if n_bits <= 0:
        raise ValueError("Number of bits must be a positive integer.")

    circuit = Circuit()
    # Apply Hadamard gate to each qubit to create superposition
    for i in range(n_bits):
        circuit.h(i)

    # By default, not specifying a result type means all qubits are measured.

    return circuit

def run_circuit(device, circuit, shots=100):
    """Runs a quantum circuit on a specified device and returns the results."""
    print(f"Running circuit on {device.name}...")

    if isinstance(device, AwsDevice):
        task = device.run(circuit, s3_folder=s3_folder, shots=shots)
        print(f"Started AWS quantum task: {task.id}")
        print("Waiting for task to complete...")
        result = task.result()
    else: # LocalSimulator
        task = device.run(circuit, shots=shots)
        result = task.result()

    return result

def main():
    """
    Main function to run the quantum computer example.
    Initializes a device, creates a Bell state circuit, runs it, and prints results.
    """
    parser = argparse.ArgumentParser(description="Run a quantum circuit on AWS Braket.")
    parser.add_argument(
        "--device",
        type=str,
        default="local",
        choices=["local", "aws"],
        help="Specify the device to run on: 'local' or 'aws'."
    )
    args = parser.parse_args()

    try:
        device = get_device(args.device)
    except ValueError as e:
        print(f"Error: {e}")
        return

    print(f"Initializing Quantum Virtual Computer on {device.name}...")

    # Create and run a Bell state circuit
    bell_circuit = create_bell_state_circuit()
    print("Created Bell state circuit:")
    print(bell_circuit)

    result = run_circuit(device, bell_circuit, shots=100)

    # Get the measurement counts
    counts = result.measurement_counts
    print("\n--- Results ---")
    print("Measurement counts:")
    print(counts)
    print("---------------")

if __name__ == "__main__":
    main()