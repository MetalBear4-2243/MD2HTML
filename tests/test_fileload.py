import unittest

from md2html.fileload import FileLoad


class TestFileLoad(unittest.TestCase):
    def testemptyfilename(self):
        with self.assertRaises(ValueError):
            FileLoad("")     
            
    def testinvalidfilename(self):
        with self.assertRaises(ValueError):
            FileLoad("something")