# Portfolio hub

Índice editorial de los diplomas y repositorios de onpux. El sitio usa
`projects.json` como fuente de datos y no presenta métricas ni estados como
verificados sin evidencia.

## Contenido

- Mapa diploma -> repositorio -> demo -> README/SECURITY.
- Filtros por teclado para áreas de front-end, algoritmos, datos y diseño.
- Manifiesto y esquema JSON con validación HTTPS.
- Evidencias de CI, pruebas, commits o revisión manual.

## Alcance editorial

El manifiesto muestra ocho diplomas principales. Los repositorios duplicados o
experimentales se tratan como registro separado: el nuevo `vacio`/base segura
es `template`; `skills-getting-started-with-github-copilot` es `exercise`;
`evidencia-git-sena` y las variantes antiguas de Front-End/JavaScript son
`archive` hasta que se verifiquen diferencias únicas y se tome una decisión de
consolidación. Aún no se marcan como verificados ni se agregan demoliciones
sin evidencia.

## Validación local

```bash
python3 -m unittest discover -s tests -v
python3 validate_manifest.py
python3 -m json.tool projects.json >/dev/null
node --check designer_cv.js
```

## Seguridad

La página incluye una CSP mediante `<meta>`:

```text
default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self';
object-src 'none'; base-uri 'self'; form-action 'self'
```

`<meta>` ayuda a bloquear recursos externos, scripts inline, objetos y la carga
de URLs no relativas a este origen. GitHub Pages no permite configurar
cabeceras arbitrarias desde el repositorio: no se puede añadir
`frame-ancestors` ni garantías HSTS desde el `<meta>`. Estas protecciones
dependen de la configuración del alojamiento o de una plataforma que entregue
cabeceras HTTP. Consulta `SECURITY.md`.

## Licencia

MIT. Consulta [LICENSE](LICENSE).
