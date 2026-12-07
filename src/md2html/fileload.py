



class FileLoad:
    def __init__(self, filename):
        self.filename = filename

        if self.filename == "":
            raise ValueError("Empty file name")

        if not self.filename.lower().endswith(".md"):
            raise ValueError("Invalid filetype")

        with open(self.filename, "r", encoding="utf-8") as f:
            self.content = f.read()
    
    def ReturnContent(self):
        return self.content