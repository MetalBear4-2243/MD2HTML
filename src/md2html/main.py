from md2html.parser import Parser
from md2html.fileload import FileLoad




def main() -> None:
    filename = input("Enter the name of the markdown file to read: ").strip()
    fileinput = FileLoad(filename)
    parser = Parser(fileinput.ReturnContent())

    fileoutput = parser.ReturnOutput()
    
    


if __name__ == "__main__":
    main()