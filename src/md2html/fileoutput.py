



class FileOutput:
    def __init__(self, content):
        self.content = content

    
    def WriteFile(self):
        with open("output.html", "w", encoding="utf-8") as f:
            f.write("<!DOCTYPE html>\n")
            f.write("<html>\n")
            f.write("<head>\n<title>MD2HTMLOut</title>\n</head>\n")
            f.write("<body>\n")
            f.write(self.content)
            f.write("</body>")
            f.write("</html>")
        