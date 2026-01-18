import unittest
from unittest.mock import Mock, patch
from utils import recvall, recvallShell

class TestRecvAll(unittest.TestCase):
    def test_recvall_receives_data_in_single_chunk(self):
        mock_socket = Mock()

        def recv_side_effect(bufsize):
            if not hasattr(recv_side_effect, "called"):
                recv_side_effect.called = True
                return b'test_dataEND123'
            return b''

        mock_socket.recv.side_effect = recv_side_effect

        result = recvall(mock_socket)
        self.assertIn('test_dataEND123', result)

    def test_recvall_receives_data_in_multiple_chunks(self):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'test_', b'data', b'END123', b'']
        result = recvall(mock_socket)
        self.assertIn('test_dataEND123', result)

    def test_recvall_handles_connection_closure(self):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'test_', b'data', b'']
        result = recvall(mock_socket)
        self.assertEqual('test_data', result)

class TestRecvAllShell(unittest.TestCase):
    @patch('select.select')
    def test_recvallshell_receives_data(self, mock_select):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'shell_', b'data', b'END123', b'']
        mock_select.return_value = ([mock_socket], [], [])
        result = recvallShell(mock_socket)
        self.assertIn('shell_dataEND123', result)
        self.assertGreaterEqual(mock_select.call_count, 3)


    @patch('select.select')
    def test_recvallshell_timeout(self, mock_select):
        mock_socket = Mock()
        mock_select.return_value = ([], [], [])
        result = recvallShell(mock_socket)
        self.assertEqual('bogus', result)

    @patch('select.select')
    def test_recvallshell_handles_connection_closure(self, mock_select):
        mock_socket = Mock()
        mock_socket.recv.side_effect = [b'shell_', b'data', b'']
        mock_select.return_value = ([mock_socket], [], [])
        result = recvallShell(mock_socket)
        self.assertEqual('shell_data', result)

if __name__ == '__main__':
    unittest.main()
