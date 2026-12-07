import os
import unittest


from md2html.main import main
from md2html.fileload import FileLoad
from md2html.parser import Parser
from md2html.fileoutput import FileOutput

import pytest

@pytest.mark.integration
class TestIntegration(unittest.TestCase):
    filepath = "tests/testfiles/integrationtestfiles/"

    # testing that the full run from start to finish works
    def testendtoend(self):
        fileinput = FileLoad(self.filepath + "integration.md")
        parser = Parser(fileinput.ReturnContent())
        parser.Parse()

        parsedfile = parser.ReturnOutput()

        fileoutput = FileOutput(parsedfile, fileinput.filename)
        fileoutput.WriteFile()
        self.addCleanup(os.remove, fileoutput.filename)

        with open(fileoutput.filename, "r", encoding="utf-8") as f:
            actual = f.read()

        with open(self.filepath + "expectedintegration.html", "r", encoding="utf-8") as f:
            expected = f.read()

        self.assertEqual(actual, expected)

    # test that empty markdown files work as expected
    def testemptyfiles(self):
        fileinput = FileLoad(self.filepath + "empty.md")
        parser = Parser(fileinput.ReturnContent())
        parser.Parse()

        parsedfile = parser.ReturnOutput()

        fileoutput = FileOutput(parsedfile, fileinput.filename)
        fileoutput.WriteFile()
        self.addCleanup(os.remove, fileoutput.filename)

        with open(fileoutput.filename, "r", encoding="utf-8") as f:
            actual = f.read()

        with open(self.filepath + "exampleempty.html", "r", encoding="utf-8") as f:
            expected = f.read()

        self.assertEqual(actual, expected)

    # test that an invalid filename raises a ValueError
    # and does not make a new html file
    def testinvalidfilename(self):
        with self.assertRaises(ValueError):
            fileinput = FileLoad(self.filepath + "invalid.txt")
            parser = Parser(fileinput.ReturnContent())
            parser.Parse()

            parsedfile = parser.ReturnOutput()

            fileoutput = FileOutput(parsedfile, fileinput.filename)
            fileoutput.WriteFile()

        self.assertFalse(os.path.exists(self.filepath + "invalid.txt.html"))

    # test that a blank input raises a ValueError
    # and does not make a new html file
    def testblankinput(self):
        with self.assertRaises(ValueError):
            fileinput = FileLoad("")
            parser = Parser(fileinput.ReturnContent())
            parser.Parse()

            parsedfile = parser.ReturnOutput()

            fileoutput = FileOutput(parsedfile, fileinput.filename)
            fileoutput.WriteFile()

        self.assertFalse(os.path.exists(".html"))

        # test that the program fully rewrites an html file with
        # a given name if that file already exists
    def testreplace(self):
        fileinput = FileLoad(self.filepath + "expectedintegrationreprint.md")
        parser = Parser(fileinput.ReturnContent())
        parser.Parse()

        parsedfile = parser.ReturnOutput()

        fileoutput = FileOutput(parsedfile, fileinput.filename)
        fileoutput.WriteFile()
        self.addCleanup(os.remove, fileoutput.filename)

        with open(fileoutput.filename, "r", encoding="utf-8") as f:
            actual = f.read()

        with open(self.filepath + "expectedintegrationreprintcopy.html", "r", encoding="utf-8") as f:
            expected = f.read()

        self.assertEqual(actual, expected)