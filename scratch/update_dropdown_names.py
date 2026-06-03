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

# Regex patterns to replace Layout 1 and Layout 2 inside anchor tags
pattern_l1_dropdown = re.compile(r'(class="dropdown-item"[^>]*>\s*)Layout 1(\s*</a>)', re.IGNORECASE)
pattern_l2_dropdown = re.compile(r'(class="dropdown-item"[^>]*>\s*)Layout 2(\s*</a>)', re.IGNORECASE)

pattern_l1_mobile = re.compile(r'(href="index.html"[^>]*>\s*)Layout 1(\s*</a>)', re.IGNORECASE)
pattern_l2_mobile = re.compile(r'(href="home-2.html"[^>]*>\s*)Layout 2(\s*</a>)', re.IGNORECASE)

modified_files = []

for file_path in html_files:
    rel_path = os.path.relpath(file_path, workspace_dir)
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    original = content
    
    # Apply replacements
    content = pattern_l1_dropdown.sub(r'\1Consulting Overview\2', content)
    content = pattern_l2_dropdown.sub(r'\1Model Showcase\2', content)
    content = pattern_l1_mobile.sub(r'\1Consulting Overview\2', content)
    content = pattern_l2_mobile.sub(r'\1Model Showcase\2', content)

    if content != original:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated dropdown names in: {rel_path}")
        modified_files.append(rel_path)

print(f"\nDone. Updated {len(modified_files)} files.")
