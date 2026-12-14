"""Standard-library checks for public community defaults."""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
assert (ROOT / "AGENTS.md").read_bytes() == (ROOT / "CLAUDE.md").read_bytes()
files = subprocess.check_output(
    ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"], cwd=ROOT
).decode().split("\0")
pattern = re.compile(r"/Users/|orca_session_id:|gh[pousr]_[A-Za-z0-9]{20,}|-----BEGIN .*PRIVATE KEY")
for filename in filter(None, files):
    path = ROOT / filename
    if filename == "scripts/check_community.py" or not path.is_file():
        continue
    content = path.read_text()
    assert not pattern.search(content), f"Potential private content in {filename}"
    if path.suffix == ".md":
        for link in re.findall(r"\]\(([^ )]+)\)", content):
            if ":" not in link and not link.startswith("#"):
                assert (path.parent / link.split("#")[0]).exists(), f"Broken link in {filename}"
print("Community defaults, document links, public patterns and instruction parity passed")
