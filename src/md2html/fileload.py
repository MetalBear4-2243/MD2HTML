



class FileLoad:
    def __init__(self, filename):
        self.filename = filename
        with open(self.filename, "r", encoding="utf-8") as f:
            self.content = f.read()
    
    def ReturnContent(self):
        return self.content