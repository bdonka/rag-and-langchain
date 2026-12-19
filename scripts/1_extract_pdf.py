from markitdown import MarkItDown

md = MarkItDown()
result = md.convert("data/Regulamin przewozu kolei dolnoslaskich.pdf")

with open("data/processed.txt", "w", encoding="utf-8") as file:
    file.write(result.text_content)