# Reglas para agentes de IA

## Solo se trabaja en el Ubuntu de la PC (obligatorio)

Toda sesion se arranca y se realiza en el Ubuntu (WSL2) de la PC del dueno, con el
repositorio clonado en `~/repos/<repo>`. Nunca desde Windows, desde `M:` o `/mnt/`,
ni desde la nube.

```bash
wsl -d Ubuntu --cd ~/repos/<repo> -- claude
```

Lo hace cumplir `tools/gobernanza/candado_ubuntu.py` (ganchos `UserPromptSubmit` y
`PreToolUse` de `.claude/settings.json`): fuera de ese entorno rechaza el mensaje o
la herramienta. No se desactiva ni se rodea sin orden expresa del dueno. Solo actua
dentro de Claude Code: otros programas y el CI no pasan por el.
