import unittest
from unittest.mock import MagicMock, patch
import select

# It's better to import the specific functions you're testing
from utils import recvall, recvallShell

class TestUtils(unittest.TestCase):

    def test_recvall(self):
        """
        Tests the recvall function to ensure it correctly receives data until the 'END123' delimiter.
        """
        mock_socket = MagicMock()
        # Simulate the socket receiving data in chunks
        mock_socket.recv.side_effect = [
            b'part1',
            b'part2',
            b'part3END123'
        ]

        # Call the function with the mock socket
        result = recvall(mock_socket)

        # Assert that the result is the concatenation of the chunks, without the delimiter
        self.assertEqual(result, "part1part2part3END123")

    def test_recvallShell_with_data(self):
        """
        Tests the recvallShell function with immediate data available.
        """
        mock_socket = MagicMock()
        # Simulate receiving data in chunks
        mock_socket.recv.side_effect = [
            b'shell_part1',
            b'shell_part2',
            b'shell_part3END123'
        ]

        # Mock select.select to indicate the socket is ready for reading
        with patch('select.select', return_value=([mock_socket], [], [])):
            result = recvallShell(mock_socket)

        self.assertEqual(result, "shell_part1shell_part2shell_part3END123")

    def test_recvallShell_no_data(self):
        """
        Tests the recvallShell function when no data is available, expecting a 'bogus' return.
        """
        mock_socket = MagicMock()
        # Simulate no data being available
        with patch('select.select', return_value=([], [], [])):
            result = recvallShell(mock_socket)

        self.assertEqual(result, "bogus")

if __name__ == '__main__':
    unittest.main()
