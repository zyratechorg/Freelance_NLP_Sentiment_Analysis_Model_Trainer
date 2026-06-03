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

old_url = "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap"
new_url = "https://fonts.googleapis.com/css2?family=Inter:wght@400..700&family=Space+Grotesk:wght@400..700&display=swap"

google_fonts_snippet = """    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400..700&family=Space+Grotesk:wght@400..700&display=swap" rel="stylesheet">
"""

updated_count = 0
inserted_count = 0

for file_path in html_files:
    rel_path = os.path.relpath(file_path, workspace_dir)
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Case 1: The old URL exists. Replace it.
    if old_url in content:
        content = content.replace(old_url, new_url)
        print(f"Updated Google Fonts URL in: {rel_path}")
        updated_count += 1
    # Case 2: No Google Fonts URL exists. Insert it into the head.
    elif "fonts.googleapis.com" not in content:
        # Insert right after <head> or similar
        head_match = re.search(r'(<head[^>]*>)', content, re.IGNORECASE)
        if head_match:
            head_tag = head_match.group(1)
            content = content.replace(head_tag, f"{head_tag}\n{google_fonts_snippet}")
            print(f"Inserted Google Fonts snippet in: {rel_path}")
            inserted_count += 1
        else:
            print(f"WARNING: Could not find <head> tag in {rel_path}")
    else:
        # Already has fonts, maybe it has the new url?
        if new_url in content:
            print(f"Already updated: {rel_path}")
        else:
            print(f"Found other fonts.googleapis.com reference in: {rel_path}")

    # Write changes back
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

print(f"\nDone. Updated {updated_count} files, inserted snippet in {inserted_count} files.")
