
# Load canvas skill
import subprocess
result = subprocess.run(['cat', '/usr/local/lib/python3.11/dist-packages/canvas_skill/canvas_skill.py'], capture_output=True, text=True)
print(result.stdout[:2000] if result.stdout else "not found")
