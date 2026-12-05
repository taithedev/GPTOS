import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "manifest.json").read_text())
registry = json.loads((root / "registry/commands.json").read_text())
commands = registry["commands"]
names = [c["command"] for c in commands]
assert len(names) > 500
assert len(names) == len(set(names)) == registry["count"] == manifest["command_count"]
assert set(c["app"] for c in commands) == set(manifest["apps"])
assert all(c["command"] == "/" + c["app"] + "." + c["action"] for c in commands)
for key in ("boot", "kernel", "registry"):
    assert (root / manifest[key]).is_file()
catalog = (root / "registry/COMMANDS.md").read_text()
assert all("`" + name + "`" in catalog for name in names)
print(f"Validated {len(names)} commands across {len(manifest['apps'])} apps")
