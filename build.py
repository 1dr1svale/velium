from pathlib import Path

# out.luau: header.luau, then every module as a function in the table EmbeddedModules, then main.luau
modules = sorted(Path("modules").glob("*.luau"), key=lambda path: path.name)
embedded = "".join(f'["{path.stem}"] = function()\n{path.read_text()}\nend,\n' for path in modules)
Path("out.luau").write_text(Path("header.luau").read_text() + "\n\nlocal EmbeddedModules = {\n" + embedded + "}\n" + Path("main.luau").read_text())
