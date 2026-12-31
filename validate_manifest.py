import json
import re
import sys
from pathlib import Path

HTTPS_URL = re.compile(r"^https://")
SHA = re.compile(r"^[0-9a-fA-F]{7,64}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
AREAS = {"frontend", "algorithms", "data", "design"}
LIFECYCLES = {"flagship", "active", "archive", "template", "exercise"}
EVIDENCE_TYPES = {"ci", "test", "commit", "manual"}


def require_https(value, where):
    if not isinstance(value, str) or not HTTPS_URL.match(value):
        raise ValueError(f"{where} debe comenzar con https://")


def require_object(value, where):
    if not isinstance(value, dict):
        raise ValueError(f"{where} debe ser un objeto")
    return value


def validate(path):
    document = json.loads(path.read_text(encoding="utf-8"))
    require_object(document, "manifest")
    if document.get("$schema") != "./projects.schema.json":
        raise ValueError("$schema debe ser ./projects.schema.json")
    if document.get("schemaVersion") != 1:
        raise ValueError("schemaVersion debe ser 1")
    projects = document.get("projects")
    if not isinstance(projects, list) or not projects:
        raise ValueError("projects debe ser una lista no vacía")
    seen = set()
    for index, project in enumerate(projects):
        where = f"projects[{index}]"
        project = require_object(project, where)
        if not re.fullmatch(r"[a-z0-9-]+", project.get("id", "")):
            raise ValueError(f"{where}.id debe ser slug de minúsculas")
        if project["id"] in seen:
            raise ValueError(f"id duplicado: {project['id']}")
        seen.add(project["id"])
        if project.get("area") not in AREAS:
            raise ValueError(f"{where}.area no es válida")
        if project.get("lifecycle") not in LIFECYCLES:
            raise ValueError(f"{where}.lifecycle no es válido")
        for part in ("diploma", "repository", "demo", "documentation"):
            require_object(project.get(part), f"{where}.{part}")
        require_https(project["diploma"]["url"], f"{where}.diploma.url")
        require_https(project["repository"]["url"], f"{where}.repository.url")
        require_https(project["demo"]["url"], f"{where}.demo.url")
        require_https(project["documentation"]["readmeUrl"], f"{where}.documentation.readmeUrl")
        require_https(project["documentation"]["securityUrl"], f"{where}.documentation.securityUrl")

        controls = project.get("securityControls")
        if not isinstance(controls, list):
            raise ValueError(f"{where}.securityControls debe ser una lista")
        for control_index, control in enumerate(controls):
            control_where = f"{where}.securityControls[{control_index}]"
            control = require_object(control, control_where)
            status = control.get("status")
            if status not in {"pending", "verified", "failed"}:
                raise ValueError(f"{control_where}.status no es válido")
            evidence = control.get("evidence")
            if not isinstance(evidence, list):
                raise ValueError(f"{control_where}.evidence debe ser una lista")
            if status == "verified" and not evidence:
                raise ValueError(f"{control_where} está verified sin evidence")
            for evidence_index, item in enumerate(evidence):
                evidence_where = f"{control_where}.evidence[{evidence_index}]"
                item = require_object(item, evidence_where)
                if item.get("type") not in EVIDENCE_TYPES:
                    raise ValueError(f"{evidence_where}.type no es válido")
                sha = item.get("sha")
                if not isinstance(sha, str) or not SHA.match(sha):
                    raise ValueError(f"{evidence_where}.sha debe ser un SHA hexadecimal real")
                if len(set(sha.lower())) == 1:
                    raise ValueError(f"{evidence_where}.sha no puede ser un marcador repetido")
                require_https(item.get("url"), f"{evidence_where}.url")
                checked_at = item.get("checkedAt")
                if not isinstance(checked_at, str) or not DATE.match(checked_at):
                    raise ValueError(f"{evidence_where}.checkedAt debe usar YYYY-MM-DD")
    return len(projects)


if __name__ == "__main__":
    try:
        count = validate(Path(__file__).with_name("projects.json"))
        print(f"projects.json: {count} project(s) valid")
    except (ValueError, json.JSONDecodeError) as error:
        print(f"projects.json: invalid: {error}", file=sys.stderr)
        sys.exit(1)
