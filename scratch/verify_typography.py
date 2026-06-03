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

errors = 0

print("--- Checking Google Fonts in HTML files ---")
expected_pattern = "https://fonts.googleapis.com/css2?family=Inter:wght@400..700&family=Space+Grotesk:wght@400..700&display=swap"
for file_path in html_files:
    rel_path = os.path.relpath(file_path, workspace_dir)
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    if "fonts.googleapis.com" not in content:
        print(f"ERROR: {rel_path} does not load Google Fonts!")
        errors += 1
    elif expected_pattern not in content:
        print(f"ERROR: {rel_path} does not use the expected variable Google Fonts URL!")
        errors += 1
    else:
        print(f"PASS: {rel_path} loaded correct variable Google Fonts URL.")

print("\n--- Checking font-weights in CSS files ---")
css_weight_pattern = re.compile(r'font-weight\s*:\s*([^;]+)')

for file_path in css_files:
    rel_path = os.path.relpath(file_path, workspace_dir)
    print(f"Checking {rel_path}...")
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        for i, line in enumerate(f, 1):
            match = css_weight_pattern.search(line)
            if match:
                weight_str = match.group(1).strip().replace("!important", "").strip()
                try:
                    weight_val = int(weight_str)
                    is_heading_context = "h1" in line or "h2" in line or "h3" in line or "h4" in line or "h5" in line or "h6" in line or "logo" in line or "partner-name" in line
                    
                    if is_heading_context:
                        if weight_val >= 600:
                            print(f"ERROR: {rel_path}:{i}: Heading font weight is >= 600: {line.strip()}")
                            errors += 1
                        else:
                            print(f"PASS: {rel_path}:{i}: Heading font weight is below 600: {line.strip()}")
                    else:
                        if weight_val > 550 or weight_val < 400:
                            print(f"ERROR: {rel_path}:{i}: Text font weight is not between 400-550: {line.strip()}")
                            errors += 1
                        else:
                            print(f"PASS: {rel_path}:{i}: Text font weight is between 400-550: {line.strip()}")
                except ValueError:
                    print(f"INFO: {rel_path}:{i}: Non-numeric font weight: {line.strip()}")

print(f"\nAudit complete. Total errors found: {errors}")
if errors == 0:
    print("SUCCESS: Codebase satisfies all typography requirements!")
else:
    print("FAILURE: Typography requirements are violated.")
