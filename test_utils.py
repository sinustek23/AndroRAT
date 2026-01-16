import unittest
from unittest.mock import Mock, patch
import socket
import select
from utils import recvall, recvallShell

class TestUtils(unittest.TestCase):

    def test_recvall_success(self):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'some data', b' more data', b'END123']
        result = recvall(mock_socket)
        self.assertEqual(result.strip(), "some data more data")

    def test_recvall_empty_data(self):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'', b'END123']
        result = recvall(mock_socket)
        self.assertEqual(result.strip(), "")

    def test_recvall_connection_closed(self):
        mock_socket = Mock()
        mock_socket.recv.return_value = b''
        result = recvall(mock_socket)
        self.assertEqual(result, "")

    @patch('select.select')
    def test_recvallShell_success(self, mock_select):
        mock_socket = Mock()
        mock_select.return_value = ([mock_socket], [], [])
        mock_socket.recv.side_effect = [b'shell data', b'END123']
        result = recvallShell(mock_socket)
        self.assertEqual(result.strip(), "shell data")

    @patch('select.select')
    def test_recvallShell_timeout(self, mock_select):
        mock_socket = Mock()
        mock_select.return_value = ([], [], [])
        result = recvallShell(mock_socket)
        self.assertEqual(result, "bogus")

    @patch('select.select')
    def test_recvallShell_connection_closed(self, mock_select):
        mock_socket = Mock()
        mock_select.return_value = ([mock_socket], [], [])
        mock_socket.recv.return_value = b''
        result = recvallShell(mock_socket)
        self.assertEqual(result, "")

if __name__ == '__main__':
    unittest.main()
