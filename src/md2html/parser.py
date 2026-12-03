class Parser:
    def __init__(self, inputfile):
        self.lines = inputfile.splitlines()
        self.outputcontent = ""

    # awful long function of doom and despair
    # in hindsight it mightve been smarter to separate
    # the code blocks into multiple functions but
    # i dont want to refactor
    def Parse(self):
        firstpass = ""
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
                firstpass += f"<h{hashes}>{text}</h{hashes}>\n"
                i += 1
                continue

            # handles alternate headings (=== for h1, --- for h2 on the next line)
            if stripped != "" and i + 1 < len(self.lines):
                next_stripped = self.lines[i + 1].strip()
                if next_stripped != "" and next_stripped == "=" * len(next_stripped):
                    firstpass += f"<h1>{stripped}</h1>\n"
                    i += 2
                    continue
                if next_stripped != "" and next_stripped == "-" * len(next_stripped):
                    firstpass += f"<h2>{stripped}</h2>\n"
                    i += 2
                    continue

            #---- PARAGRAPHS ----#
            # groups consecutive non-blank lines into a single paragraph
            if stripped != "":
                paragraph_lines = []
                while i < len(self.lines) and self.lines[i].strip() != "":
                    paragraph_lines.append(self.lines[i].strip())
                    i += 1
                firstpass += "<p>" + " ".join(paragraph_lines) + "</p>\n"
                continue

            i += 1

        #---- SECOND PASS FOR BOLD AND ITALICS ----#
        # setting up how text should be replaced
        # for example, bold is represented with ***, so replace
        # the first instance of *** with <strong>, and the second with </strong>
        markers = [
            ("***", "<strong><em>", "</em></strong>"),
            ("___", "<strong><em>", "</em></strong>"),
            ("**", "<strong>", "</strong>"),
            ("__", "<strong>", "</strong>"),
            ("*", "<em>", "</em>"),
            ("_", "<em>", "</em>"),
        ]

        text = firstpass
        i = 0
        # iterates through the text once for each tag
        # so it checks for *** first, then ___, and so on
        # it does this until the last tag is checked
        for marker, open_tag, close_tag in markers:
            mlen = len(marker)
            result = ""
            i = 0
            in_code = False
            while i < len(text):
                # checks if the text, starting at the current index, immediately matchres with "<code"
                if text.startswith("<code", i):
                    # searches for the end of the opening tag
                    tag_end = text.find(">", i)
                    # if the code block isnt properly formatted this may be an issue
                    # but theoretically that shouldnt happen so its probably fine
                    if tag_end != -1:
                        in_code = True
                        result += text[i:tag_end + 1]
                        i = tag_end + 1
                        continue
                if text.startswith("</code>", i):
                    in_code = False
                    result += "</code>"
                    i += 7
                    continue
                if in_code:
                    result += text[i]
                    i += 1
                    continue

                # skip over HTML tags (including <img ...>) so their attributes are not changed
                if text[i] == "<":
                    tag_end = text.find(">", i)
                    if tag_end != -1:
                        result += text[i:tag_end + 1]
                        i = tag_end + 1
                        continue

                if text.startswith(marker, i):
                    # checks if the previous character was a letter or number
                    # does not assume it was meant to be a bold tag if it is
                    if marker[0] == "_" and i > 0 and text[i - 1].isalnum():
                        result += text[i]
                        i += 1
                        continue
                    # start checking for the next marker, starting at the end of the first one
                    # also rejects cases where the end marker is on the next line
                    # or in another tag already
                    end = text.find(marker, i + mlen)
                    line_end = text.find("\n", i + mlen)
                    code_start = text.find("<code", i + mlen)
                    img_start = text.find("<img", i + mlen)
                    if end != -1 and end > i + mlen and text[i + mlen] != " " and text[end - 1] != " ":
                        if (
                            (line_end == -1 or end < line_end)
                            and (code_start == -1 or end < code_start)
                            and (img_start == -1 or end < img_start)
                        ):
                            if marker[0] == "_" and end + mlen < len(text) and text[end + mlen].isalnum():
                                result += text[i]
                                i += 1
                                continue
                            inner = text[i + mlen:end]
                            result += open_tag + inner + close_tag
                            i = end + mlen
                            continue

                result += text[i]
                i += 1
            text = result

        self.outputcontent += text