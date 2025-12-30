# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

from html.parser import HTMLParser

class HtmlToMarkdownConverter(HTMLParser):
    def __init__(self):
        super().__init__()
        self.output = []
        self.links = []
        self.in_link = False
        self.href = ""
        self.list_depth = 0
        self.in_header = False
        self.header_level = 0
        self.in_pre = False
        self.in_code = False
        self.in_bold = False
        self.in_italic = False

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        
        if tag in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            self.in_header = True
            self.header_level = int(tag[1])
            self.output.append('\n' + '#' * self.header_level + ' ')
        
        elif tag == 'p':
            self.output.append('\n\n')
        
        elif tag == 'br':
            self.output.append('  \n')

        elif tag == 'a':
            self.in_link = True
            self.href = attrs_dict.get('href', '')
            self.output.append('[')
        
        elif tag == 'strong' or tag == 'b':
            self.in_bold = True
            self.output.append('**')
        
        elif tag == 'em' or tag == 'i':
            self.in_italic = True
            self.output.append('*')
        
        elif tag == 'code':
            self.in_code = True
            self.output.append('`')
            
        elif tag == 'pre':
            self.in_pre = True
            self.output.append('\n```\n')
            
        elif tag == 'ul':
            self.list_depth += 1
            if self.list_depth == 1:
                self.output.append('\n')
        
        elif tag == 'li':
            indent = "  " * (self.list_depth - 1)
            self.output.append(f'\n{indent}* ')

    def handle_endtag(self, tag):
        if tag in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            self.in_header = False
            self.output.append('\n')
        
        elif tag == 'p':
            pass # Markdown handles P by newlines, which we added at start
            
        elif tag == 'a':
            self.in_link = False
            self.output.append(f']({self.href})')
            
        elif tag == 'strong' or tag == 'b':
            self.in_bold = False
            self.output.append('**')
            
        elif tag == 'em' or tag == 'i':
            self.in_italic = False
            self.output.append('*')
            
        elif tag == 'code':
            self.in_code = False
            self.output.append('`')
            
        elif tag == 'pre':
            self.in_pre = False
            self.output.append('\n```\n')
            
        elif tag == 'ul':
            self.list_depth -= 1
            if self.list_depth == 0:
                self.output.append('\n')
        
    def handle_data(self, data):
        if self.in_pre:
            self.output.append(data)
        else:
            text = data.replace('\n', ' ')
            # If not in code, maybe collapse spaces? keeping simple for now
            self.output.append(text)

    def get_markdown(self):
        return "".join(self.output).strip()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
