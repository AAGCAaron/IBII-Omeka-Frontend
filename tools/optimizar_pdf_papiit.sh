#!/usr/bin/env bash
# ==========================================================================
# Crea la copia web de un PDF propio de PAPIIT (assets/vendor/papiit-pdf/).
#
#   - Recomprime con Ghostscript: imágenes a 150 ppi, JPEG calidad 75,
#     imágenes repetidas una sola vez y PDF linealizado ("Fast Web View").
#   - Solo trabaja en local: no sube nada a ningún servidor.
#   - Si el resultado no es válido, cambia el número de páginas o no pesa
#     menos, se copia el original sin cambios.
#   - El original se guarda en design/pdf-originales/ (fuera de git).
#
# Requisitos: gs (Ghostscript >= 10), pdfinfo (poppler).
# Uso:        tools/optimizar_pdf_papiit.sh entrada.pdf assets/vendor/papiit-pdf/salida.pdf
# ==========================================================================
set -euo pipefail

if [ $# -ne 2 ]; then
  echo "Uso: $0 entrada.pdf salida.pdf" >&2
  exit 1
fi

SRC="$1"
OUT="$2"
PPI=150
JPEGQ=75

[ -f "$SRC" ] || { echo "No existe: $SRC" >&2; exit 1; }
mkdir -p "$(dirname "$OUT")"
TMP="$(mktemp --suffix=.pdf)"
trap 'rm -f "$TMP"' EXIT

gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pdfwrite -dCompatibilityLevel=1.6 \
   -dFastWebView=true -dDetectDuplicateImages=true \
   -dDownsampleColorImages=true -dColorImageDownsampleType=/Bicubic \
   -dColorImageResolution=$PPI -dColorImageDownsampleThreshold=1.0 \
   -dDownsampleGrayImages=true -dGrayImageDownsampleType=/Bicubic \
   -dGrayImageResolution=$PPI -dGrayImageDownsampleThreshold=1.0 \
   -dAutoFilterColorImages=false -dColorImageFilter=/DCTEncode \
   -dAutoFilterGrayImages=false -dGrayImageFilter=/DCTEncode -dJPEGQ=$JPEGQ \
   -sOutputFile="$TMP" "$SRC" >/dev/null 2>&1 || true

pages_src=$(pdfinfo "$SRC" 2>/dev/null | awk '/^Pages:/{print $2}')
pages_out=$(pdfinfo "$TMP" 2>/dev/null | awk '/^Pages:/{print $2}' || true)
size_src=$(stat -c %s "$SRC")
size_out=$(stat -c %s "$TMP" 2>/dev/null || echo 0)

if [ -n "$pages_out" ] && [ "$pages_out" = "$pages_src" ] && [ "$size_out" -gt 0 ] && [ "$size_out" -lt "$size_src" ]; then
  cp "$TMP" "$OUT"
  accion="optimizado"
else
  cp "$SRC" "$OUT"
  accion="original sin cambios"
fi

printf '%s → %s (%s): %.1f MB → %.1f MB, %s páginas\n' \
  "$SRC" "$OUT" "$accion" \
  "$(echo "$size_src / 1048576" | bc -l)" "$(echo "$(stat -c %s "$OUT") / 1048576" | bc -l)" "$pages_src"
