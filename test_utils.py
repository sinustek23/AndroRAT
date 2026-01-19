import unittest
from unittest.mock import Mock, patch
from utils import recvall, recvallShell

class TestUtils(unittest.TestCase):

    def test_recvall_single_chunk(self):
        mock_socket = Mock()
        mock_socket.recv.return_value = b'Hello WorldEND123'
        result = recvall(mock_socket)
        self.assertEqual(result, 'Hello WorldEND123')

    def test_recvall_multiple_chunks(self):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'Hello ', b'World', b'END123']
        result = recvall(mock_socket)
        # The last call to recv should not happen due to the loop condition
        self.assertEqual(result, 'Hello WorldEND123')
        self.assertEqual(mock_socket.recv.call_count, 3)

    def test_recvall_connection_closed(self):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'Hello ', b'World', b'']
        result = recvall(mock_socket)
        self.assertEqual(result, 'Hello World')

    @patch('select.select')
    def test_recvallShell_single_chunk(self, mock_select):
        mock_socket = Mock()
        mock_socket.recv.return_value = b'Hello ShellEND123'
        mock_select.return_value = ([mock_socket], [], [])
        result = recvallShell(mock_socket)
        self.assertEqual(result, 'Hello ShellEND123')

    @patch('select.select')
    def test_recvallShell_multiple_chunks(self, mock_select):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'Hello ', b'Shell', b'END123']
        mock_select.return_value = ([mock_socket], [], [])
        result = recvallShell(mock_socket)
        self.assertEqual(result, 'Hello ShellEND123')
        self.assertEqual(mock_socket.recv.call_count, 3)

    @patch('select.select')
    def test_recvallShell_timeout(self, mock_select):
        mock_socket = Mock()
        mock_select.return_value = ([], [], [])
        result = recvallShell(mock_socket)
        self.assertEqual(result, 'bogus')

    @patch('select.select')
    def test_recvallShell_connection_closed(self, mock_select):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'Hello ', b'Shell', b'']
        mock_select.return_value = ([mock_socket], [], [])
        result = recvallShell(mock_socket)
        self.assertEqual(result, 'Hello Shell')

if __name__ == '__main__':
    unittest.main()
