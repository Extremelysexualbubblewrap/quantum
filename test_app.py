import unittest
import json
from app import app

class QRCodeServiceTest(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_random_endpoint_default(self):
        """Test the /random endpoint with default n_bits."""
        response = self.app.get('/random')
        self.assertEqual(response.status_code, 200)

        data = json.loads(response.data)
        self.assertIn('random_number_bits', data)
        self.assertIn('n_bits', data)
        self.assertEqual(data['n_bits'], 8)
        self.assertEqual(len(data['random_number_bits']), 8)

    def test_random_endpoint_with_nbits(self):
        """Test the /random endpoint with a specified n_bits."""
        response = self.app.get('/random?n_bits=16')
        self.assertEqual(response.status_code, 200)

        data = json.loads(response.data)
        self.assertEqual(data['n_bits'], 16)
        self.assertEqual(len(data['random_number_bits']), 16)

    def test_random_endpoint_invalid_nbits(self):
        """Test the /random endpoint with an invalid n_bits parameter."""
        response = self.app.get('/random?n_bits=invalid')
        self.assertEqual(response.status_code, 400)

        data = json.loads(response.data)
        self.assertIn('error', data)

    def test_random_endpoint_zero_nbits(self):
        """Test the /random endpoint with n_bits=0."""
        response = self.app.get('/random?n_bits=0')
        self.assertEqual(response.status_code, 400)

        data = json.loads(response.data)
        self.assertIn('error', data)

if __name__ == '__main__':
    unittest.main()