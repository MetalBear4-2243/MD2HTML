



class FileOutput:
    def __init__(self, content, filename):
        self.content = content
        if filename.lower().endswith(".md"):
            filename = filename[:-3]
        self.filename = f"{filename}.html"

    def WriteFile(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            f.write("<!DOCTYPE html>\n")
            f.write("<html>\n")
            f.write("<head>\n<title>MD2HTMLOut</title>\n</head>\n")
            f.write("<body>\n")
            f.write(self.content)
            f.write("</body>")
            f.write("</html>")
        