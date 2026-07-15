import re
from pathlib import Path
from textwrap import indent

SOURCE_ROOT = Path(r"c:\Users\supadhyay\PyCharmProjects\BOND_SmokeTests\resources")
TARGET_ROOT = Path(r"c:\Users\supadhyay\PyCharmProjects\bond_smoketests_playwright\resources")


SECTION_SETTINGS = "settings"
SECTION_VARIABLES = "variables"
SECTION_KEYWORDS = "keywords"


def pascal_from_stem(stem: str) -> str:
    parts = re.split(r"[^A-Za-z0-9]+", stem)
    return "".join(p[:1].upper() + p[1:] for p in parts if p)


def snake_from_keyword(name: str) -> str:
    normalized = re.sub(r"[^A-Za-z0-9]+", "_", name.strip().lower()).strip("_")
    if not normalized:
        normalized = "keyword"
    if normalized[0].isdigit():
        normalized = f"kw_{normalized}"
    return normalized


def split_cells(line: str) -> list[str]:
    return [part for part in re.split(r"\s{2,}", line.strip()) if part != ""]


def parse_arg_token(token: str) -> tuple[str, str]:
    token = token.strip()
    m = re.match(r"^[${@&]\{([^}]+)\}(?:=(.*))?$", token)
    if not m:
        name = re.sub(r"\W+", "_", token).strip("_") or "arg"
        return name.lower(), "None"

    raw_name = m.group(1)
    default = m.group(2)
    py_name = re.sub(r"\W+", "_", raw_name).strip("_") or "arg"
    py_name = py_name.lower()
    if py_name[0].isdigit():
        py_name = f"arg_{py_name}"

    default_value = "None"
    if default is not None:
        d = default.strip()
        if d in ("${EMPTY}", ""):
            default_value = "\"\""
        elif d == "${TRUE}":
            default_value = "True"
        elif d == "${FALSE}":
            default_value = "False"
        elif re.fullmatch(r"-?\d+", d):
            default_value = d
        elif re.fullmatch(r"-?\d+\.\d+", d):
            default_value = d
        else:
            escaped = d.replace("\\", "\\\\").replace('"', '\\"')
            default_value = f"\"{escaped}\""

    return py_name, default_value


def parse_robot_file(path: Path) -> dict:
    settings_resources: list[str] = []
    settings_libraries: list[str] = []
    variables: list[tuple[str, str]] = []
    keywords: list[dict] = []

    section = None
    current_kw = None

    for raw_line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw_line.rstrip("\n")
        stripped = line.strip()

        if stripped.lower() == "*** settings ***":
            section = SECTION_SETTINGS
            continue
        if stripped.lower() == "*** variables ***":
            section = SECTION_VARIABLES
            continue
        if stripped.lower() == "*** keywords ***":
            section = SECTION_KEYWORDS
            continue

        if section == SECTION_SETTINGS:
            m = re.match(r"^\s*Resource\s{2,}(.+)$", line, re.IGNORECASE)
            if m:
                settings_resources.append(m.group(1).strip())
                continue
            m = re.match(r"^\s*Library\s{2,}(.+)$", line, re.IGNORECASE)
            if m:
                settings_libraries.append(m.group(1).strip())
                continue

        if section == SECTION_VARIABLES:
            m = re.match(r"^\s*([${@&]\{[^}]+\})\s{2,}(.*)$", line)
            if m:
                variables.append((m.group(1), m.group(2).strip()))
                continue

        if section == SECTION_KEYWORDS:
            if stripped == "":
                continue

            if stripped.startswith("#"):
                if current_kw is not None:
                    current_kw["steps"].append(stripped)
                continue

            if not line.startswith((" ", "\t")) and not stripped.startswith("..."):
                current_kw = {
                    "name": stripped,
                    "docs": [],
                    "args": [],
                    "steps": [],
                    "last_kind": None,
                }
                keywords.append(current_kw)
                continue

            if current_kw is None:
                continue

            cells = split_cells(line)
            if not cells:
                continue

            lead = cells[0].lower()
            if lead == "[documentation]":
                current_kw["docs"].append(" ".join(cells[1:]).strip())
                current_kw["last_kind"] = "doc"
                continue
            if lead == "...":
                continuation_text = " ".join(cells[1:]).strip()
                if current_kw.get("last_kind") == "doc":
                    current_kw["docs"].append(continuation_text)
                elif current_kw.get("last_kind") == "args":
                    current_kw["args"].extend(cells[1:])
                elif current_kw.get("last_kind") == "step" and current_kw["steps"]:
                    current_kw["steps"][-1] = current_kw["steps"][-1] + "    " + continuation_text
                else:
                    current_kw["steps"].append(line.strip())
                    current_kw["last_kind"] = "step"
                continue
            if lead == "[arguments]":
                current_kw["args"].extend(cells[1:])
                current_kw["last_kind"] = "args"
                continue

            current_kw["steps"].append(line.strip())
            current_kw["last_kind"] = "step"

    return {
        "resources": settings_resources,
        "libraries": settings_libraries,
        "variables": variables,
        "keywords": keywords,
    }


def py_string(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def render_keyword_method(keyword: dict) -> str:
    kw_name = keyword["name"]
    method_name = snake_from_keyword(kw_name)

    arg_defs: list[str] = []
    arg_names: list[str] = []
    seen = set()
    for token in keyword["args"]:
        name, default_value = parse_arg_token(token)
        candidate = name
        i = 2
        while candidate in seen:
            candidate = f"{name}_{i}"
            i += 1
        seen.add(candidate)
        arg_defs.append(f"{candidate}= {default_value}")
        arg_names.append(candidate)

    signature = "self"
    if arg_defs:
        signature += ", " + ", ".join(arg_defs)

    doc_lines = [kw_name + " - MIGRATED"]
    for d in keyword["docs"]:
        if d:
            doc_lines.append(d)
    doc_text = "\\n".join(doc_lines).replace("'''", "\\'\\'\\'")

    method_lines = [f"def {method_name}({signature}):"]
    body_lines = [f"'''{doc_text}'''"]
    body_lines.append(f"self._log_keyword_start({py_string(kw_name)})")

    for arg in arg_names:
        body_lines.append(f"self.set_var({py_string(arg)}, {arg})")

    if not keyword["steps"]:
        body_lines.append("return None")
        rendered = "\n".join(method_lines + [indent("\n".join(body_lines), "    ")])
        return indent(rendered, "    ")

    for step in keyword["steps"]:
        if step.strip().startswith("#"):
            body_lines.append(f"self._log_step({py_string(step)})")
            continue

        step_cells = split_cells(step)
        if not step_cells:
            continue

        assign_match = re.match(r"^([${@&]\{[^}]+\})\s*=$", step_cells[0])
        call_index = 0
        assign_target = None
        if assign_match and len(step_cells) > 1:
            assign_target = assign_match.group(1)
            call_index = 1
        elif re.match(r"^[${@&]\{[^}]+\}$", step_cells[0]) and len(step_cells) > 1:
            assign_target = step_cells[0]
            call_index = 1

        step_keyword = step_cells[call_index]
        step_args = step_cells[call_index + 1 :]
        args_rendered = ", ".join(py_string(a) for a in step_args)

        body_lines.append(f"self._log_step({py_string(step)})")
        if assign_target:
            var_match = re.match(r"^[${@&]\{([^}]+)\}$", assign_target)
            var_name = var_match.group(1) if var_match else assign_target
            if args_rendered:
                body_lines.append(
                    f"_result = self.run_step({py_string(step_keyword)}, {args_rendered})"
                )
            else:
                body_lines.append(f"_result = self.run_step({py_string(step_keyword)})")
            body_lines.append(f"self.set_var({py_string(var_name)}, _result)")
        else:
            if args_rendered:
                body_lines.append(
                    f"self.run_step({py_string(step_keyword)}, {args_rendered})"
                )
            else:
                body_lines.append(f"self.run_step({py_string(step_keyword)})")

    body_lines.append("return None")
    rendered = "\n".join(method_lines + [indent("\n".join(body_lines), "    ")])
    return indent(rendered, "    ")


def render_python_module(relative_robot_path: Path, parsed: dict) -> str:
    class_name = pascal_from_stem(relative_robot_path.stem)
    if class_name[0].isdigit():
        class_name = f"R{class_name}"

    lines: list[str] = []
    lines.append("from library.robot_resource_base import RobotResourceBase")
    lines.append("")
    lines.append("")
    lines.append(f"class {class_name}(RobotResourceBase):")
    lines.append('    """Auto-migrated from Robot Framework resource file."""')
    lines.append("")
    lines.append("    DEPENDENT_RESOURCES = [")
    for dep in parsed["resources"]:
        lines.append(f"        {py_string(dep)},")
    lines.append("    ]")
    lines.append("    DEPENDENT_LIBRARIES = [")
    for dep in parsed["libraries"]:
        lines.append(f"        {py_string(dep)},")
    lines.append("    ]")
    lines.append("")

    lines.append("    def __init__(self, page, context=None, logger=None):")
    lines.append("        super().__init__(page=page, context=context, logger=logger)")

    for var_name, var_value in parsed["variables"]:
        clean_var = var_name[2:-1]
        attr_name = re.sub(r"\W+", "_", clean_var)
        if attr_name and attr_name[0].isdigit():
            attr_name = f"v_{attr_name}"
        py_val = py_string(var_value)
        if attr_name.lower().startswith("loc"):
            lines.append(f"        self.__{attr_name} = {py_val}")
            lines.append(f"        self._variables[{py_string(clean_var)}] = self.__{attr_name}")
        else:
            lines.append(f"        self._variables[{py_string(clean_var)}] = {py_val}")

    if not parsed["variables"]:
        lines.append("        # No variables defined in source resource.")
        lines.append("        pass")

    if parsed["keywords"]:
        for kw in parsed["keywords"]:
            lines.append("")
            lines.append(render_keyword_method(kw))
    else:
        lines.append("")
        lines.append("    # No keywords in source resource file.")

    lines.append("")
    return "\n".join(lines)


def ensure_package_dirs(path: Path) -> None:
    current = path
    while True:
        current.mkdir(parents=True, exist_ok=True)
        init_file = current / "__init__.py"
        if not init_file.exists():
            init_file.write_text("", encoding="utf-8")
        if current == TARGET_ROOT:
            break
        current = current.parent


def migrate_all() -> tuple[int, list[str]]:
    migrated = 0
    skipped: list[str] = []

    for robot_file in sorted(SOURCE_ROOT.rglob("*.robot")):
        relative = robot_file.relative_to(SOURCE_ROOT)
        destination = (TARGET_ROOT / relative).with_suffix(".py")
        ensure_package_dirs(destination.parent)

        parsed = parse_robot_file(robot_file)
        py_code = render_python_module(relative, parsed)
        destination.write_text(py_code, encoding="utf-8")
        migrated += 1

    for non_robot in sorted(SOURCE_ROOT.rglob("*")):
        if non_robot.is_file() and non_robot.suffix.lower() != ".robot":
            skipped.append(str(non_robot.relative_to(SOURCE_ROOT)).replace("\\", "/"))

    return migrated, skipped


def write_report(migrated: int, skipped: list[str]) -> None:
    report = [
        "# Resource Migration Report",
        "",
        f"- Migrated Robot resource files: {migrated}",
        f"- Skipped non-Robot files: {len(skipped)}",
        "",
        "## Skipped Files",
    ]
    if skipped:
        report.extend([f"- {item}" for item in skipped])
    else:
        report.append("- None")

    (TARGET_ROOT.parent / "MIGRATION_REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")


if __name__ == "__main__":
    TARGET_ROOT.mkdir(parents=True, exist_ok=True)
    migrated_count, skipped_files = migrate_all()
    write_report(migrated_count, skipped_files)
    print(f"Migrated {migrated_count} Robot resource files to {TARGET_ROOT}")
    print(f"Skipped {len(skipped_files)} non-Robot files")
