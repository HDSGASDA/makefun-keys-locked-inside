import os

LINE = "I locked myself in because you've kept the spare key under the mat since 2019, and I wanted to see if you two still talk."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
