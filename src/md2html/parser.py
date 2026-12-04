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

            #---- BLOCKQUOTES ----#
            # checks if the first character of the line is ">", then continues
            # checking subsequent lines until a line no longer starts with ">",
            # and places all collected blockquote lines into one blockquote tag
            if stripped != "" and stripped[0] == ">":
                blockquoteLines = []
                while (
                    i < len(self.lines)
                    and self.lines[i].strip() != ""
                    and self.lines[i].strip()[0] == ">"
                ):
                    quoteLine = self.lines[i].lstrip()[1:].removeprefix(" ")
                    blockquoteLines.append(quoteLine)
                    i += 1
                    # recurses on the blockquote lines to place all of the
                    # blockquote lines into a single blockquote tag
                innerParser = Parser("\n".join(blockquoteLines))
                innerParser.Parse()
                firstpass += f"<blockquote>\n{innerParser.outputcontent}</blockquote>\n"
                continue

            #---- ORDERED LISTS ----#
            # starts an ordered list when a line begins with "1. ", then checks
            # following lines while they match "#. " (any number followed by ". ").
            # indented lines matching "#. " create nested ordered lists.
            if stripped.startswith("1. "):
                expandedFirst = line.expandtabs(4)
                baseIndent = len(expandedFirst) - len(expandedFirst.lstrip(" "))
                indentStack = [baseIndent]
                listHtml = "<ol>\n"
                firstItem = True

                while i < len(self.lines):
                    curLine = self.lines[i]
                    curStripped = curLine.strip()

                    # check if line matches "#. " where # is any number
                    digits = 0
                    while digits < len(curStripped) and curStripped[digits].isdigit():
                        digits += 1
                    if digits == 0 or curStripped[digits:digits + 2] != ". ":
                        break

                    expanded = curLine.expandtabs(4)
                    curIndent = len(expanded) - len(expanded.lstrip(" "))
                    itemText = curStripped[digits + 2:].strip()

                    if firstItem:
                        listHtml += f"<li>{itemText}"
                        firstItem = False
                    elif curIndent > indentStack[-1]:
                        indentStack.append(curIndent)
                        listHtml += f"\n<ol>\n<li>{itemText}"
                    else:
                        while len(indentStack) > 1 and curIndent < indentStack[-1]:
                            listHtml += "</li>\n</ol>\n"
                            indentStack.pop()
                        listHtml += f"</li>\n<li>{itemText}"

                    i += 1

                while indentStack:
                    listHtml += "</li>\n</ol>\n"
                    indentStack.pop()

                firstpass += listHtml
                continue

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
                nextStripped = self.lines[i + 1].strip()
                if nextStripped != "" and nextStripped == "=" * len(nextStripped):
                    firstpass += f"<h1>{stripped}</h1>\n"
                    i += 2
                    continue
                if nextStripped != "" and nextStripped == "-" * len(nextStripped):
                    firstpass += f"<h2>{stripped}</h2>\n"
                    i += 2
                    continue

            #---- PARAGRAPHS ----#
            # groups consecutive non-blank lines into a single paragraph
            if stripped != "":
                paragraphLines = []
                while (
                    i < len(self.lines)
                    and self.lines[i].strip() != ""
                    and self.lines[i].strip()[0] != ">"
                    and not self.lines[i].strip().startswith("1. ")
                ):
                    paragraphLines.append(self.lines[i].strip())
                    i += 1
                firstpass += "<p>" + " ".join(paragraphLines) + "</p>\n"
                continue

            i += 1

        #---- SECOND PASS FOR BOLD AND ITALICS ----#
        # setting up how text should be replaced
        # for example, bold is represented with ***, so replace
        # the first instance of *** with <strong>, and the second with </strong>

        # this MUST be done last since it requires all the other
        # formatting changes to be done already

        # in the case of block quotes, i think this is fine?
        # any text in the blockquote sections is gonna be a 
        # paragraph anyway, and those might need formatting.
        # only those lines should be affected so this should leave
        # code blocks and such alone
        markers = [
            ("***", "<strong><em>", "</em></strong>"),
            ("___", "<strong><em>", "</em></strong>"),
            ("**", "<strong>", "</strong>"),
            ("__", "<strong>", "</strong>"),
            ("*", "<em>", "</em>"),
            ("_", "<em>", "</em>"),
        ]

        secondpass = firstpass
        i = 0
        # iterates through the text once for each tag
        # so it checks for *** first, then ___, and so on
        # it does this until the last tag is checked
        for marker, openTag, closeTag in markers:
            mlen = len(marker)
            result = ""
            i = 0
            inCode = False
            while i < len(secondpass):
                # checks if the text, starting at the current index, immediately matchres with "<code"
                if secondpass.startswith("<code", i):
                    # searches for the end of the opening tag
                    tagEnd = secondpass.find(">", i)
                    # if the code block isnt properly formatted this may be an issue
                    # but theoretically that shouldnt happen so its probably fine
                    if tagEnd != -1:
                        inCode = True
                        result += secondpass[i:tagEnd + 1]
                        i = tagEnd + 1
                        continue
                if secondpass.startswith("</code>", i):
                    inCode = False
                    result += "</code>"
                    i += 7
                    continue
                if inCode:
                    result += secondpass[i]
                    i += 1
                    continue

                # skip over HTML tags (including <img ...>) so their attributes are not changed
                if secondpass[i] == "<":
                    tagEnd = secondpass.find(">", i)
                    if tagEnd != -1:
                        result += secondpass[i:tagEnd + 1]
                        i = tagEnd + 1
                        continue

                if secondpass.startswith(marker, i):
                    # checks if the previous character was a letter or number
                    # does not assume it was meant to be a bold tag if it is
                    if marker[0] == "_" and i > 0 and secondpass[i - 1].isalnum():
                        result += secondpass[i]
                        i += 1
                        continue
                    # start checking for the next marker, starting at the end of the first one
                    # also rejects cases where the end marker is on the next line
                    # or in another tag already
                    end = secondpass.find(marker, i + mlen)
                    lineEnd = secondpass.find("\n", i + mlen)
                    codeStart = secondpass.find("<code", i + mlen)
                    imgStart = secondpass.find("<img", i + mlen)
                    if end != -1 and end > i + mlen and secondpass[i + mlen] != " " and secondpass[end - 1] != " ":
                        if (
                            (lineEnd == -1 or end < lineEnd)
                            and (codeStart == -1 or end < codeStart)
                            and (imgStart == -1 or end < imgStart)
                        ):
                            if marker[0] == "_" and end + mlen < len(secondpass) and secondpass[end + mlen].isalnum():
                                result += secondpass[i]
                                i += 1
                                continue
                            inner = secondpass[i + mlen:end]
                            result += openTag + inner + closeTag
                            i = end + mlen
                            continue

                result += secondpass[i]
                i += 1
            secondpass = result

        self.outputcontent += secondpass