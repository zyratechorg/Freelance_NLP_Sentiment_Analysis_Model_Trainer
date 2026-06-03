import os
import re

workspace_dir = r"c:\Users\sriva\OneDrive\Desktop\may websites\Freelance_NLP_Sentiment_Analysis_Model_Trainer"

html_files = []
css_files = []

for root, dirs, files in os.walk(workspace_dir):
    if ".git" in root or "node_modules" in root:
        continue
    for file in files:
        if file.endswith(".html"):
            html_files.append(os.path.join(root, file))
        elif file.endswith(".css"):
            css_files.append(os.path.join(root, file))

print(f"Found {len(html_files)} HTML files and {len(css_files)} CSS files.\n")

# 1. Search for Google Fonts in HTML files
print("--- Google Fonts Links ---")
font_pattern = re.compile(r'href="https://fonts\.googleapis\.com/css2\?[^"]+"')
for file_path in html_files:
    rel_path = os.path.relpath(file_path, workspace_dir)
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        matches = font_pattern.findall(content)
        if matches:
            for match in matches:
                print(f"{rel_path}: {match}")

# 2. Search for explicit inline styles with font-weight in HTML files
print("\n--- Inline font-weight in HTML ---")
inline_weight_pattern = re.compile(r'style="[^"]*font-weight\s*:\s*([^;"]+)[^"]*"')
for file_path in html_files:
    rel_path = os.path.relpath(file_path, workspace_dir)
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        for i, line in enumerate(f, 1):
            match = inline_weight_pattern.search(line)
            if match:
                print(f"{rel_path}:{i}: {line.strip()} (matches: {match.group(1)})")

# 3. Search for font-weight in CSS files
print("\n--- font-weight in CSS ---")
css_weight_pattern = re.compile(r'font-weight\s*:\s*([^;]+)')
for file_path in css_files:
    rel_path = os.path.relpath(file_path, workspace_dir)
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        for i, line in enumerate(f, 1):
            match = css_weight_pattern.search(line)
            if match:
                print(f"{rel_path}:{i}: {line.strip()}")
