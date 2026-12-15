# Configuración de Claude

- `skills/`: instrucciones que Claude sigue para un trabajo. Las tuyas también van aquí.
- `rules/`: reglas que Claude lee al trabajar en la carpeta que cada una indica.
- `hooks/`: el control. Bloquea claves y contraseñas; ante datos personales avisa y deja seguir.
  Es una red de apoyo y puede dejar pasar cosas. Se prueba con `python3 .claude/hooks/probar_control.py`.
- `settings.json`: enciende el control y apaga la memoria propia de Claude, para que todo quede aquí.
