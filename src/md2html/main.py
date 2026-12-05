from md2html.parser import Parser
from md2html.fileload import FileLoad
from md2html.fileoutput import FileOutput




def main() -> None:
    filename = input("Enter the name of the markdown file to read: ").strip()
    fileinput = FileLoad(filename)
    parser = Parser(fileinput.ReturnContent())
    parser.Parse()

    parsedfile = parser.ReturnOutput()

    fileoutput = FileOutput(parsedfile)
    fileoutput.WriteFile()

    
    


if __name__ == "__main__":
    main()