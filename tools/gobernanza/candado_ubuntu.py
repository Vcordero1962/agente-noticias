#!/usr/bin/env python3
"""
candado_ubuntu.py -- gancho UserPromptSubmit y PreToolUse. Parte de claude-governance-template.

Regla del dueno: se trabaja UNICAMENTE en el Ubuntu de su PC (WSL2). Fuera de ahi
(Windows, git-bash, la nube, otra distribucion, o un repo abierto desde /mnt/)
este gancho sale con codigo 2: Claude Code rechaza el mensaje o la herramienta y
muestra el motivo. Solo biblioteca estandar.
"""
import os
import platform
import sys
from pathlib import Path


def _leer(ruta: str) -> str:
    try:
        return Path(ruta).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def motivo_de_bloqueo(sistema: str, os_release: str, kernel: str,
                      entorno: dict, ruta: str) -> "str | None":
    """None si se puede trabajar; si no, la razon en una frase."""
    if sistema != "Linux":
        return f"esto es {sistema or 'un sistema desconocido'}, no Ubuntu"
    if "ID=ubuntu" not in [l.strip().replace('"', "") for l in os_release.splitlines()]:
        return "este Linux no es Ubuntu"
    if entorno.get("CLAUDE_CODE_REMOTE") == "true":
        return "esta sesion esta en la nube, no en tu PC"
    if not (entorno.get("WSL_DISTRO_NAME") or "microsoft" in kernel.lower()):
        return "este Ubuntu no es el de tu PC (no es WSL)"
    if ruta.startswith("/mnt/"):
        return f"el repositorio esta abierto desde un disco de Windows ({ruta})"
    return None


def main() -> int:
    repo = Path(__file__).resolve().parents[2]
    motivo = motivo_de_bloqueo(
        platform.system(), _leer("/etc/os-release"),
        _leer("/proc/sys/kernel/osrelease"), dict(os.environ), repo.as_posix(),
    )
    if motivo is None:
        return 0
    print(
        f"BLOQUEADO: {motivo}.\n"
        "Cierra esta sesion y abrela desde Ubuntu:\n"
        f"    wsl -d Ubuntu --cd ~/repos/{repo.name} -- claude",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
