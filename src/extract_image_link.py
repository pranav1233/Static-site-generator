import re

def extract_markdown_images(text:str) -> list[tuple]:

    imatches= re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)",text)
    return imatches

def extract_markdown_links(text:str) -> list[tuple]:

    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)",text)
    return matches


