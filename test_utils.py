
import unittest
from unittest.mock import MagicMock
import select

# This is a bit of a hack to import from a file in the same directory
# It's better than modifying sys.path
import utils

class TestRecvAll(unittest.TestCase):

    def test_recvall_single_chunk(self):
        mock_socket = MagicMock()
        mock_socket.recv.side_effect = [
            b'Hello WorldEND123'
        ]
        result = utils.recvall(mock_socket)
        self.assertEqual(result, 'Hello WorldEND123')

    def test_recvall_multiple_chunks(self):
        mock_socket = MagicMock()
        mock_socket.recv.side_effect = [
            b'Hello ',
            b'World',
            b' this is ',
            b'a testEND123'
        ]
        result = utils.recvall(mock_socket)
        self.assertEqual(result, 'Hello World this is a testEND123')

    def test_recvall_split_terminator(self):
        mock_socket = MagicMock()
        mock_socket.recv.side_effect = [
            b'Hello END',
            b'123'
        ]
        result = utils.recvall(mock_socket)
        self.assertEqual(result, 'Hello END123')

    def test_recvall_connection_closed(self):
        mock_socket = MagicMock()
        mock_socket.recv.side_effect = [
            b'Hello',
            b'World',
            b''  # Empty byte string signifies connection closed
        ]
        result = utils.recvall(mock_socket)
        self.assertEqual(result, 'HelloWorld')

    def test_recvall_empty_string(self):
        mock_socket = MagicMock()
        mock_socket.recv.side_effect = [
            b'END123'
        ]
        result = utils.recvall(mock_socket)
        self.assertEqual(result, 'END123')


class TestRecvAllShell(unittest.TestCase):

    def test_recvallshell_single_chunk(self):
        mock_socket = MagicMock()
        mock_socket.recv.side_effect = [ b'Hello ShellEND123' ]
        # Ensure select is called inside the loop
        with unittest.mock.patch('select.select') as mock_select:
            mock_select.return_value = ([mock_socket], [], [])
            result = utils.recvallShell(mock_socket)
            self.assertEqual(result, 'Hello ShellEND123')
            self.assertGreaterEqual(mock_select.call_count, 1)

    def test_recvallshell_multiple_chunks(self):
        mock_socket = MagicMock()
        mock_socket.recv.side_effect = [
            b'Hello ',
            b'Shell ',
            b'this is ',
            b'a testEND123'
        ]
        with unittest.mock.patch('select.select') as mock_select:
            mock_select.return_value = ([mock_socket], [], [])
            result = utils.recvallShell(mock_socket)
            self.assertEqual(result, 'Hello Shell this is a testEND123')
            self.assertGreaterEqual(mock_select.call_count, 4)

    def test_recvallshell_split_terminator(self):
        mock_socket = MagicMock()
        mock_socket.recv.side_effect = [
            b'Hello END',
            b'123'
        ]
        with unittest.mock.patch('select.select') as mock_select:
            mock_select.return_value = ([mock_socket], [], [])
            result = utils.recvallShell(mock_socket)
            self.assertEqual(result, 'Hello END123')
            self.assertGreaterEqual(mock_select.call_count, 2)

    def test_recvallshell_connection_closed(self):
        mock_socket = MagicMock()
        mock_socket.recv.side_effect = [
            b'Hello',
            b'Shell',
            b''
        ]
        with unittest.mock.patch('select.select') as mock_select:
            mock_select.return_value = ([mock_socket], [], [])
            result = utils.recvallShell(mock_socket)
            self.assertEqual(result, 'HelloShell')
            self.assertGreaterEqual(mock_select.call_count, 3)

    def test_recvallshell_timeout(self):
        mock_socket = MagicMock()
        with unittest.mock.patch('select.select', return_value=([], [], [])) as mock_select:
            result = utils.recvallShell(mock_socket)
            self.assertEqual(result, 'bogus')
            mock_select.assert_called_once()


if __name__ == '__main__':
    unittest.main()
