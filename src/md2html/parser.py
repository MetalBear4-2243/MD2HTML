class Parser:
    def __init__(self, inputfile):
        self.lines = inputfile.splitlines()
        self.outputcontent = ""

    # awful function of doom and despair
    def Parse(self):
        i = 0
        while i < len(self.lines):
            line = self.lines[i]
            stripped = line.strip()
            
            #---- HEADINGS ----#

            # handles headings, changing the type based on the amount of "#" symbols
            hashes = 0

            # Keeps iterating while the first character is a hash to count for headings
            while hashes < len(stripped) and stripped[hashes] == "#":
                hashes += 1

            #prevents instances like #3 at the start of a line becoming a heading. Headings require a space after the hashes
            if 1 <= hashes <= 6 and hashes < len(stripped) and stripped[hashes] == " ":
                text = stripped[hashes + 1:].strip()
                self.outputcontent += f"<h{hashes}>{text}</h{hashes}>\n"
                i += 1
                continue

            # handles alternate headings (=== for h1, --- for h2 on the next line)
            if stripped != "" and i + 1 < len(self.lines):
                next_stripped = self.lines[i + 1].strip()
                if next_stripped != "" and next_stripped == "=" * len(next_stripped):
                    self.outputcontent += f"<h1>{stripped}</h1>\n"
                    i += 2
                    continue
                if next_stripped != "" and next_stripped == "-" * len(next_stripped):
                    self.outputcontent += f"<h2>{stripped}</h2>\n"
                    i += 2
                    continue

            #---- BOLD/ITALICS ----#
            

            #---- PARAGRAPHS ----#
            # groups consecutive non-blank lines into a single paragraph
            if stripped != "":
                paragraph_lines = []
                while i < len(self.lines) and self.lines[i].strip() != "":
                    paragraph_lines.append(self.lines[i].strip())
                    i += 1
                self.outputcontent += "<p>" + " ".join(paragraph_lines) + "</p>\n"
                continue

            i += 1