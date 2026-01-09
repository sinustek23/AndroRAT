import unittest
import socket
import threading
import time
from unittest.mock import MagicMock, patch
from utils import recvall, recvallShell

class TestRecvall(unittest.TestCase):
    def test_recvall_with_terminator(self):
        # Create a socket pair
        server_socket, client_socket = socket.socketpair()

        # Function to send data from the server
        def send_data():
            server_socket.sendall(b"Hello, world!END123")
            server_socket.close()

        # Start the server thread
        server_thread = threading.Thread(target=send_data)
        server_thread.start()

        # Call recvall on the client socket
        result = recvall(client_socket)

        # Clean up the server thread
        server_thread.join()

        # Check the result
        self.assertEqual(result, "Hello, world!END123")

    def test_recvall_without_terminator(self):
        # Create a socket pair
        server_socket, client_socket = socket.socketpair()

        # Function to send data from the server
        def send_data():
            server_socket.sendall(b"Hello, world!")
            server_socket.close()

        # Start the server thread
        server_thread = threading.Thread(target=send_data)
        server_thread.start()

        # Call recvall on the client socket
        result = recvall(client_socket)

        # Clean up the server thread
        server_thread.join()

        # Check the result
        self.assertEqual(result, "Hello, world!")

    @patch('select.select')
    def test_recvall_shell_with_timeout(self, mock_select):
        # Mock the socket
        mock_socket = MagicMock()
        mock_socket.recv.return_value = b"some data"

        # Configure the mock for select.select to simulate a timeout
        mock_select.return_value = ([], [], [])

        # Call recvallShell
        result = recvallShell(mock_socket)

        # Check that it returns "bogus" on timeout
        self.assertEqual(result, "bogus")

if __name__ == '__main__':
    unittest.main()
