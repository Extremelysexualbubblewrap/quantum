# Quantum Virtual Computer

This project provides a basic example of a quantum virtual computer that uses the AWS Braket SDK to run a simple quantum circuit on either a local simulator or an on-demand AWS simulator.

## Prerequisites

*   Python 3.10 or greater
*   An AWS account
*   The AWS CLI installed and configured

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Install the Python dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## AWS Configuration

To run this application against AWS Braket's on-demand simulators, you need to have your AWS credentials configured.

1.  **Install the AWS CLI:** Follow the instructions [here](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-install.html) to install the AWS CLI.

2.  **Configure the AWS CLI:** Run the following command and provide your AWS Access Key ID, Secret Access Key, and default region. Make sure to choose a region that supports Amazon Braket, such as `us-east-1` or `us-west-2`.
    ```bash
    aws configure
    ```
3.  **Configure the S3 Bucket:** Before running the script with the `aws` device, you **must** open the `quantum_computer.py` file and change the `S3_BUCKET` variable to the name of an S3 bucket that you own and have access to. This bucket must be in the same region you configured for Braket.
    ```python
    # quantum_computer.py
    S3_BUCKET = "your-actual-s3-bucket-name"
    ```

For more detailed instructions, please refer to the [AWS Braket documentation](https://docs.aws.amazon.com/braket/latest/developerguide/braket-enable-details.html).

## Running the Application

You can run the application against a local simulator or an AWS on-demand simulator.

### Running on the Local Simulator (Free)

The local simulator runs on your machine, does not require an active internet connection to AWS, and does not incur any cost. This is the default option.

To run the application locally, execute the following command:
```bash
python quantum_computer.py --device local
```
or simply:
```bash
python quantum_computer.py
```

### Running on the AWS On-Demand Simulator (Incurs Costs)

This option runs the circuit on the AWS SV1 on-demand simulator.

**Warning:** Running tasks on AWS Braket will incur costs on your AWS account. Please consult the [Braket pricing page](https://aws.amazon.com/braket/pricing/) for details.

To run the application on AWS, execute the following command:
```bash
python quantum_computer.py --device aws
```

When you run this command, you will see output indicating that an AWS quantum task has started. The script will wait for the task to complete and then print the results.

## Quantum Random Number Generation (QRNG) Service

This project also includes a web service for generating quantum random numbers using the local simulator.

### Running the QRNG Service

1.  **Start the Flask web server:**
    ```bash
    python app.py
    ```
    The server will start on `http://127.0.0.1:5001`.

2.  **Request a random number:**
    Open a new terminal and use `curl` to make a request to the `/random` endpoint. You can specify the number of random bits you want with the `n_bits` query parameter.

    *   **Get 8 random bits (default):**
        ```bash
        curl http://127.0.0.1:5001/random
        ```

    *   **Get 16 random bits:**
        ```bash
        curl "http://127.0.0.1:5001/random?n_bits=16"
        ```

    You will receive a JSON response containing the random number as a bitstring.

## Monetization Strategy

While this application provides a functional QRNG service, it is a foundational step towards a monetizable product. True revenue generation requires building a commercial service around this core technology. Here are several potential strategies:

*   **API Subscription Model:** Offer tiered access to the QRNG API.
    *   **Free Tier:** A limited number of free requests for developers to try the service.
    *   **Paid Tiers:** Offer higher request limits, faster response times, and access to more advanced features (like running on real QPUs) for a monthly subscription fee.
*   **Usage-Based Pricing:** Charge customers per-request or per-block of random numbers generated. This is a common model for utility APIs.
*   **Certified Randomness:** For applications requiring high-assurance randomness (e.g., regulated gaming, cryptography), provide a "certified" or "audited" random number service. This could involve generating numbers on actual quantum hardware and providing a certificate of authenticity, which would command a premium price.

Implementing these strategies would require adding user authentication, a payment gateway (like Stripe), and a robust API management layer.

## Next Steps

This project provides a solid foundation for a commercial QRNG service. Here are the next steps to turn this proof-of-concept into a monetizable product:

*   **Implement User Authentication:**
    *   Add a user registration and login system.
    *   Generate API keys for authenticated users to track usage.
*   **Integrate a Payment Gateway:**
    *   Integrate a service like Stripe or PayPal to handle subscriptions and payments.
    *   Create different pricing tiers and plans.
*   **Build a Production-Ready API:**
    *   Implement API rate limiting and throttling to prevent abuse.
    *   Add a dashboard for users to view their API usage and manage their subscription.
*   **Expand to Real Quantum Hardware:**
    *   Modify the application to allow paying users to run their requests on actual QPUs available through AWS Braket. This would be a premium feature.
*   **Develop a Frontend/Website:**
    *   Create a user-friendly website to market the service, handle sign-ups, and provide documentation.