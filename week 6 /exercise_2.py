import re

def extract_strings(path):
    with open(path, "rb") as f:
        data = f.read()
    pattern = rb"[ -~]{4,}"  # printable ASCII, length >= 4
    return re.findall(pattern, data)

# Path to the executable we want to analyse
sample = r"/Users/zahirmiah/Desktop/ProcessMonitor/Procmon.exe"

strings = extract_strings(sample)

for s in strings[:20]:  
    print(s.decode(errors="ignore"))
