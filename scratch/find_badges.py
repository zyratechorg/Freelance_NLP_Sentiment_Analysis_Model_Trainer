import os
import re

workspace_dir = r"c:\Users\sriva\OneDrive\Desktop\may websites\Freelance_NLP_Sentiment_Analysis_Model_Trainer"

html_files = []
for root, dirs, files in os.walk(workspace_dir):
    if ".git" in root or "node_modules" in root:
        continue
    for file in files:
        if file.endswith(".html"):
            html_files.append(os.path.join(root, file))

badge_pattern = re.compile(r'class="[^"]*badge[^"]*"')

for file_path in html_files:
    rel_path = os.path.relpath(file_path, workspace_dir)
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        for i, line in enumerate(f, 1):
            if badge_pattern.search(line):
                print(f"{rel_path}:{i}: {line.strip()}")
