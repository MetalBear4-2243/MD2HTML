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
                blockquote_lines = []
                while (
                    i < len(self.lines)
                    and self.lines[i].strip() != ""
                    and self.lines[i].strip()[0] == ">"
                ):
                    quote_line = self.lines[i].lstrip()[1:].removeprefix(" ")
                    blockquote_lines.append(quote_line)
                    i += 1
                    # recurses on the blockquote lines to place all of the
                    # blockquote lines into a single blockquote tag
                inner_parser = Parser("\n".join(blockquote_lines))
                inner_parser.Parse()
                firstpass += f"<blockquote>\n{inner_parser.outputcontent}</blockquote>\n"
                continue

            #---- ORDERED LISTS ----#
            # starts an ordered list when a line begins with "1. ", then checks
            # following lines while they match "#. " (any number followed by ". ").
            # indented lines matching "#. " create nested ordered lists.
            if stripped.startswith("1. "):
                expanded_first = line.expandtabs(4)
                base_indent = len(expanded_first) - len(expanded_first.lstrip(" "))
                indent_stack = [base_indent]
                list_html = "<ol>\n"
                first_item = True

                while i < len(self.lines):
                    cur_line = self.lines[i]
                    cur_stripped = cur_line.strip()

                    # check if line matches "#. " where # is any number
                    digits = 0
                    while digits < len(cur_stripped) and cur_stripped[digits].isdigit():
                        digits += 1
                    if digits == 0 or cur_stripped[digits:digits + 2] != ". ":
                        break

                    expanded = cur_line.expandtabs(4)
                    cur_indent = len(expanded) - len(expanded.lstrip(" "))
                    item_text = cur_stripped[digits + 2:].strip()

                    if first_item:
                        list_html += f"<li>{item_text}"
                        first_item = False
                    elif cur_indent > indent_stack[-1]:
                        indent_stack.append(cur_indent)
                        list_html += f"\n<ol>\n<li>{item_text}"
                    else:
                        while len(indent_stack) > 1 and cur_indent < indent_stack[-1]:
                            list_html += "</li>\n</ol>\n"
                            indent_stack.pop()
                        list_html += f"</li>\n<li>{item_text}"

                    i += 1

                while indent_stack:
                    list_html += "</li>\n</ol>\n"
                    indent_stack.pop()

                firstpass += list_html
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
                while (
                    i < len(self.lines)
                    and self.lines[i].strip() != ""
                    and self.lines[i].strip()[0] != ">"
                    and not self.lines[i].strip().startswith("1. ")
                ):
                    paragraph_lines.append(self.lines[i].strip())
                    i += 1
                firstpass += "<p>" + " ".join(paragraph_lines) + "</p>\n"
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
        for marker, open_tag, close_tag in markers:
            mlen = len(marker)
            result = ""
            i = 0
            in_code = False
            while i < len(secondpass):
                # checks if the text, starting at the current index, immediately matchres with "<code"
                if secondpass.startswith("<code", i):
                    # searches for the end of the opening tag
                    tag_end = secondpass.find(">", i)
                    # if the code block isnt properly formatted this may be an issue
                    # but theoretically that shouldnt happen so its probably fine
                    if tag_end != -1:
                        in_code = True
                        result += secondpass[i:tag_end + 1]
                        i = tag_end + 1
                        continue
                if secondpass.startswith("</code>", i):
                    in_code = False
                    result += "</code>"
                    i += 7
                    continue
                if in_code:
                    result += secondpass[i]
                    i += 1
                    continue

                # skip over HTML tags (including <img ...>) so their attributes are not changed
                if secondpass[i] == "<":
                    tag_end = secondpass.find(">", i)
                    if tag_end != -1:
                        result += secondpass[i:tag_end + 1]
                        i = tag_end + 1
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
                    line_end = secondpass.find("\n", i + mlen)
                    code_start = secondpass.find("<code", i + mlen)
                    img_start = secondpass.find("<img", i + mlen)
                    if end != -1 and end > i + mlen and secondpass[i + mlen] != " " and secondpass[end - 1] != " ":
                        if (
                            (line_end == -1 or end < line_end)
                            and (code_start == -1 or end < code_start)
                            and (img_start == -1 or end < img_start)
                        ):
                            if marker[0] == "_" and end + mlen < len(secondpass) and secondpass[end + mlen].isalnum():
                                result += secondpass[i]
                                i += 1
                                continue
                            inner = secondpass[i + mlen:end]
                            result += open_tag + inner + close_tag
                            i = end + mlen
                            continue

                result += secondpass[i]
                i += 1
            secondpass = result

        self.outputcontent += secondpass