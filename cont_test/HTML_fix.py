class HtmlHeader:
    def __init__(self, title, description, keywords, author, stylesheet):
        self.title = title
        self.description = description
        self.keywords = keywords
        self.author = author
        self.stylesheet = stylesheet

    def generate(self):
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{self.title}</title>
    <meta name="description" content="{self.description}">
    <meta name="keywords" content="{self.keywords}">
    <meta name="author" content="{self.author}">
    <link rel="stylesheet" href="{self.stylesheet}">
</head>
<body>
"""
