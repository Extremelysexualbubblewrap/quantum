from flask import Flask, request, jsonify
from quantum_computer import get_device, generate_random_number_circuit, run_circuit

app = Flask(__name__)

@app.route("/")
def index():
    return "Welcome to the Quantum Random Number Generation Service!"

@app.route("/random", methods=['GET'])
def get_random_number():
    """
    Generates a random number from a quantum simulator.
    Accepts 'n_bits' as a query parameter.
    """
    try:
        n_bits_str = request.args.get('n_bits', '8')
        n_bits = int(n_bits_str)
        if n_bits <= 0:
            return jsonify({"error": "n_bits must be a positive integer."}), 400
    except ValueError:
        return jsonify({"error": "Invalid n_bits parameter. Must be an integer."}), 400

    try:
        # We'll use the local simulator for this service
        device = get_device("local")

        # Create a circuit to generate n_bits random numbers
        random_circuit = generate_random_number_circuit(n_bits)

        # Run the circuit with a single shot to get one random outcome
        result = run_circuit(device, random_circuit, shots=1)

        # The measurement result is a bitstring, which is the random number
        # Since shots=1, there will be only one key in measurement_counts
        random_bits = list(result.measurement_counts.keys())[0]

        return jsonify({
            "random_number_bits": random_bits,
            "n_bits": n_bits
        })

    except Exception as e:
        return jsonify({"error": f"An unexpected error occurred: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5001)