# Tablero de transparencia de Investing AI

Laboratorio 14, Guía 5 (MLOps). Minería de Datos en Python, FISI-UNMSM, 2026-II.
Alumno: Munayco Vivanco Renzo Alexander.

Material educativo. No es asesoría de inversión.

**Tablero en línea:** https://renzoft.github.io/investing-ai-transparencia-lab14/

## Contenido

- `tablero/`: el tablero (un solo archivo HTML) y sus datos (`investing_ai_transparencia.json`).
- `tools/`: validador del contrato y comprobación de que el tablero lleva esos datos.
- `.github/workflows/explicabilidad.yml`: valida y publica en GitHub Pages.

Cada `push` a `main` valida y vuelve a publicar (fuente de Pages: GitHub Actions).

## Créditos

La plantilla y el panel del tablero, la redirección `index.html` y el validador son del material del curso del
Prof. Ernesto D. Cancho-Rodríguez (repositorio `mbaernestocr-tech/interpretabilidad-bursatil-dm-lab13`, licencia CC BY 4.0).
Los datos del tablero, los modelos y el flujo de Actions son de este trabajo, hecho con ayuda de un asistente de IA (Claude).
