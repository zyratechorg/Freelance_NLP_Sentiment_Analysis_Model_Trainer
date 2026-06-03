import os
import re

workspace_dir = r"c:\Users\sriva\OneDrive\Desktop\may websites\Freelance_NLP_Sentiment_Analysis_Model_Trainer"
words = [r"we", r"our", r"team", r"us", r"we're", r"we've", r"we'll", r"ourselves"]
patterns = [re.compile(rf"\b{word}\b", re.IGNORECASE) for word in words]

results = []

for root, dirs, files in os.walk(workspace_dir):
    if ".git" in root or "scratch" in root:
        continue
    for file in files:
        if file.endswith(".html"):
            path = os.path.join(root, file)
            with open(path, "r", encoding="utf-8") as f:
                lines = f.readlines()
            for idx, line in enumerate(lines):
                matched = []
                for p in patterns:
                    if p.search(line):
                        matched.append(p.pattern)
                if matched:
                    results.append({
                        "file": os.path.relpath(path, workspace_dir),
                        "line": idx + 1,
                        "content": line.strip(),
                        "matched": matched
                    })

print(f"Found {len(results)} matches:")
for r in results:
    print(f"{r['file']}:{r['line']} [{','.join(r['matched'])}] -> {r['content']}")
