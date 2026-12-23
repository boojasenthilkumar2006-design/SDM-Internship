import subprocess

result = subprocess.run(
    ["py", "-m", "pip", "install", "beautifulsoup4"],
    capture_output=True,
    text=True
)

print(result.stdout)
print(result.stderr)
import subprocess

subprocess.run(["py", "-m", "pip", "install", "requests"])
import subprocess
subprocess.run(["py", "-m", "pip", "install", "requests"])
