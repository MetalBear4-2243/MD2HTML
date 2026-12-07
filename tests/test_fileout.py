import unittest

from md2html.fileoutput import FileOutput


class TestFileOut(unittest.TestCase):
    def testfilerename(self):
        fileoutput = FileOutput("<p>hi</p>\n", "notes.md")
        self.assertEqual(fileoutput.filename, "notes.html")