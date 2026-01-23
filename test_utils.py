import unittest
from unittest.mock import Mock, patch
from utils import recvall, recvallShell

class TestUtils(unittest.TestCase):
    def test_recvall_success(self):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'hello', b'worldEND', b'123']
        result = recvall(mock_socket)
        self.assertEqual(result, 'helloworldEND123')

    def test_recvall_empty(self):
        mock_socket = Mock()
        mock_socket.recv.return_value = b''
        result = recvall(mock_socket)
        self.assertEqual(result, '')

    def test_recvall_no_terminator(self):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'some data', b'']
        result = recvall(mock_socket)
        self.assertEqual(result, 'some data')

    @patch('utils.select.select')
    def test_recvall_shell_success(self, mock_select):
        mock_socket = Mock()
        mock_select.return_value = ([mock_socket], [], [])
        mock_socket.recv.side_effect = [b'shell', b'outputEND', b'123']
        result = recvallShell(mock_socket)
        self.assertEqual(result, 'shelloutputEND123')

    @patch('utils.select.select')
    def test_recvall_shell_timeout(self, mock_select):
        mock_socket = Mock()
        mock_select.return_value = ([], [], [])
        result = recvallShell(mock_socket)
        self.assertEqual(result, 'bogus')

    @patch('utils.select.select')
    def test_recvall_shell_no_terminator(self, mock_select):
        mock_socket = Mock()
        mock_select.return_value = ([mock_socket], [], [])
        mock_socket.recv.side_effect = [b'some data', b'']
        result = recvallShell(mock_socket)
        self.assertEqual(result, 'some data')

if __name__ == '__main__':
    unittest.main()
