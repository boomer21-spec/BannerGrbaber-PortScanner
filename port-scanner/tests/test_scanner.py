import socket
import unittest
from unittest.mock import MagicMock, patch

import scanner
import utils

class CheckPortsTests(unittest.TestCase):
    def test_open_with_mocked_socket(self):
        with patch("scanner.socket.socket",MagicMock()) as factory:
            client = factory.return_value.__enter__.return_value
            client.connect_ex.return_value = 0
            self.assertEqual(scanner.check_port("127.0.0.1",22), utils.OPEN)
            
    def test_refused_maps_to_closed(self):
        with patch("scanner.socket.socket",MagicMock()) as factory:
            client = factory.return_value.__enter__.return_value
            client.connect_ex.return_value = 111
            self.assertEqual(scanner.check_port("127.0.0.1",22), utils.CLOSED)

    def test_timeout_maps_to_no_response(self):
        with patch("scanner.socket.socket",MagicMock()) as factory:
            client = factory.return_value.__enter__.return_value
            client.connect_ex.side_effect = socket.timeout()
            self.assertEqual(
                scanner.check_port("127.0.0.1",22), utils.NO_RESPONSE
                )     
            
if __name__ == "__main__":
    unittest.main()                              