"""Standard-library checks for public community defaults."""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
assert (ROOT / "AGENTS.md").read_bytes() == (ROOT / "CLAUDE.md").read_bytes()
workflow = (ROOT / ".github/workflows/community.yml").read_text()
events = workflow.split("\non:\n", 1)[1].split("\npermissions:", 1)[0]
assert re.findall(r"^  ([a-z_]+):", events, re.M) == ["pull_request"], "Checks must be PR-only"
assert "cancel-in-progress: true" in workflow, "Cancel superseded checks"
assert "github.workflow" in workflow and "github.event.pull_request.number" in workflow
assert "name: Community content checks" in workflow, "Preserve the check name"
assert "runs-on: ubuntu-26.04" in workflow, "Use an explicit supported runner release"
assert "python scripts/check_authorship.py" in workflow, "Preserve authorship enforcement"
actions = re.findall(r"uses: (\S+)", workflow)
assert actions and all(
    re.fullmatch(r"[\w-]+/[\w-]+@v\d+\.\d+\.\d+", action) for action in actions
), "Actions must use stable release tags"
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
