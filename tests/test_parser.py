from md2html.fileload import FileLoad
from md2html.fileoutput import FileOutput
from md2html.parser import Parser

# this is needed specifically to ensure the generated
# html files dont clig up the directory
# i did check and it works fine if i dont do that but it was
# upsetting me
import os

import unittest


class TestParser(unittest.TestCase):
    filepath = "MD2HTML/tests/testfiles/parsertestfiles/"

    def testblockquotes(self):
        fileinput = FileLoad(self.filepath + "blockquotes.md")
        parser = Parser(fileinput.ReturnContent())
        parser.Parse()

        parsedfile = parser.ReturnOutput()

        fileoutput = FileOutput(parsedfile, fileinput.filename)
        fileoutput.WriteFile()
        self.addCleanup(os.remove, fileoutput.filename)

        with open(fileoutput.filename, "r", encoding="utf-8") as f:
            actual = f.read()

        with open(self.filepath + "exampleblockquotes.html", "r", encoding="utf-8") as f:
            expected = f.read()

        self.assertEqual(actual, expected)

    def testbold_and_italics(self):
        fileinput = FileLoad(self.filepath + "bold_and_italics.md")
        parser = Parser(fileinput.ReturnContent())
        parser.Parse()

        parsedfile = parser.ReturnOutput()

        fileoutput = FileOutput(parsedfile, fileinput.filename)
        fileoutput.WriteFile()
        self.addCleanup(os.remove, fileoutput.filename)

        with open(fileoutput.filename, "r", encoding="utf-8") as f:
            actual = f.read()

        with open(self.filepath + "examplebold_and_italics.html", "r", encoding="utf-8") as f:
            expected = f.read()

        self.assertEqual(actual, expected)

    def testheadings(self):
        fileinput = FileLoad(self.filepath + "headings.md")
        parser = Parser(fileinput.ReturnContent())
        parser.Parse()

        parsedfile = parser.ReturnOutput()

        fileoutput = FileOutput(parsedfile, fileinput.filename)
        fileoutput.WriteFile()
        self.addCleanup(os.remove, fileoutput.filename)

        with open(fileoutput.filename, "r", encoding="utf-8") as f:
            actual = f.read()

        with open(self.filepath + "exampleheadings.html", "r", encoding="utf-8") as f:
            expected = f.read()

        self.assertEqual(actual, expected)

    def testhorizontal_rules(self):
        fileinput = FileLoad(self.filepath + "horizontal_rules.md")
        parser = Parser(fileinput.ReturnContent())
        parser.Parse()

        parsedfile = parser.ReturnOutput()

        fileoutput = FileOutput(parsedfile, fileinput.filename)
        fileoutput.WriteFile()
        self.addCleanup(os.remove, fileoutput.filename)

        with open(fileoutput.filename, "r", encoding="utf-8") as f:
            actual = f.read()

        with open(self.filepath + "examplehorizontal_rules.html", "r", encoding="utf-8") as f:
            expected = f.read()

        self.assertEqual(actual, expected)

    def testinline_code(self):
        fileinput = FileLoad(self.filepath + "inline_code.md")
        parser = Parser(fileinput.ReturnContent())
        parser.Parse()

        parsedfile = parser.ReturnOutput()

        fileoutput = FileOutput(parsedfile, fileinput.filename)
        fileoutput.WriteFile()
        self.addCleanup(os.remove, fileoutput.filename)

        with open(fileoutput.filename, "r", encoding="utf-8") as f:
            actual = f.read()

        with open(self.filepath + "exampleinline_code.html", "r", encoding="utf-8") as f:
            expected = f.read()

        self.assertEqual(actual, expected)

    def testordered_lists(self):
        fileinput = FileLoad(self.filepath + "ordered_lists.md")
        parser = Parser(fileinput.ReturnContent())
        parser.Parse()

        parsedfile = parser.ReturnOutput()

        fileoutput = FileOutput(parsedfile, fileinput.filename)
        fileoutput.WriteFile()
        self.addCleanup(os.remove, fileoutput.filename)

        with open(fileoutput.filename, "r", encoding="utf-8") as f:
            actual = f.read()

        with open(self.filepath + "exampleordered_lists.html", "r", encoding="utf-8") as f:
            expected = f.read()

        self.assertEqual(actual, expected)

    def testparagraphs(self):
        fileinput = FileLoad(self.filepath + "paragraphs.md")
        parser = Parser(fileinput.ReturnContent())
        parser.Parse()

        parsedfile = parser.ReturnOutput()

        fileoutput = FileOutput(parsedfile, fileinput.filename)
        fileoutput.WriteFile()
        self.addCleanup(os.remove, fileoutput.filename)

        with open(fileoutput.filename, "r", encoding="utf-8") as f:
            actual = f.read()

        with open(self.filepath + "exampleparagraphs.html", "r", encoding="utf-8") as f:
            expected = f.read()

        self.assertEqual(actual, expected)

    def testunordered_lists(self):
        fileinput = FileLoad(self.filepath + "unordered_lists.md")
        parser = Parser(fileinput.ReturnContent())
        parser.Parse()

        parsedfile = parser.ReturnOutput()

        fileoutput = FileOutput(parsedfile, fileinput.filename)
        fileoutput.WriteFile()
        self.addCleanup(os.remove, fileoutput.filename)

        with open(fileoutput.filename, "r", encoding="utf-8") as f:
            actual = f.read()

        with open(self.filepath + "exampleunordered_lists.html", "r", encoding="utf-8") as f:
            expected = f.read()

        self.assertEqual(actual, expected)
