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

def run_quantum_computer(device_type):
    """
    Initializes a quantum device, creates a Bell state circuit,
    runs the circuit, and prints the results.
    """
    try:
        device = get_device(device_type)
    except ValueError as e:
        print(f"Error: {e}")
        return

    print(f"Initializing Quantum Virtual Computer on {device.name}...")

    # Create a Bell state circuit
    bell_circuit = Circuit().h(0).cnot(0, 1)
    print("Created Bell state circuit:")
    print(bell_circuit)

    # Run the circuit on the selected device
    print("Running circuit...")
    if device_type == "aws":
        task = device.run(bell_circuit, s3_folder=s3_folder, shots=100)
        print(f"Started AWS quantum task: {task.id}")
        print("This will incur costs. Waiting for task to complete...")
        # result() will block until the task is complete
        result = task.result()
    else: # local simulator
        task = device.run(bell_circuit, shots=100)
        result = task.result()

    # Get the measurement counts
    counts = result.measurement_counts
    print("\n--- Results ---")
    print("Measurement counts:")
    print(counts)
    print("---------------")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run a quantum circuit on AWS Braket.")
    parser.add_argument(
        "--device",
        type=str,
        default="local",
        choices=["local", "aws"],
        help="Specify the device to run on: 'local' for the local simulator, 'aws' for the AWS SV1 simulator."
    )
    args = parser.parse_args()
    run_quantum_computer(args.device)