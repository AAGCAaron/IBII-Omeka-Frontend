#!/usr/bin/env bash
# ==========================================================================
# Optimiza los PDF del Archivo de Bienes Comunales (Tamazola) para la web.
#
#   - Lee las URL de src/MuseoTamazola/coleccionesTamazola/Archivo_LinksPDFs.csv
#   - Descarga cada PDF de s3://omeka-tamazola-media/original/ (solo lectura)
#   - Lo recomprime con Ghostscript:
#       * imágenes a 150 ppi, JPEG calidad 75
#       * imágenes repetidas en cada página se guardan una sola vez
#       * PDF linealizado ("Fast Web View"): la página 1 va al inicio
#   - Si la versión optimizada no pesa menos, se conserva el archivo original.
#   - Sube el resultado a s3://omeka-tamazola-media/web/<mismo nombre>.pdf
#     (público, con Cache-Control de 1 año). Los originales NO se modifican.
#   - Escribe un informe CSV con tamaños, páginas y tiempos.
#
# Requisitos: curl, gs (Ghostscript >= 10), pdfinfo (poppler), s3cmd configurado.
# Uso:        tools/optimizar_pdfs_tamazola.sh [directorio_de_trabajo]
# Reanudable: si se vuelve a ejecutar con el mismo directorio, omite los PDF
#             que ya figuran en el informe.
# ==========================================================================
set -uo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
CSV="$REPO/src/MuseoTamazola/coleccionesTamazola/Archivo_LinksPDFs.csv"
WORK="${1:-$(mktemp -d)}"
BUCKET="s3://omeka-tamazola-media"
PUBLIC="https://omeka-tamazola-media.sfo3.digitaloceanspaces.com"
REPORT="$WORK/informe_optimizacion.csv"
PPI=150
JPEGQ=75

mkdir -p "$WORK"
[ -f "$REPORT" ] || echo "archivo,mb_original,mb_web,reduccion_pct,paginas,linealizado,accion,segundos" > "$REPORT"

grep -o "$PUBLIC/original/[0-9a-f]*\.pdf" "$CSV" | sort -u > "$WORK/urls.txt"
TOTAL=$(wc -l < "$WORK/urls.txt")
echo "PDF únicos en el CSV: $TOTAL  |  trabajo: $WORK"

n=0
while read -r url; do
  n=$((n + 1))
  name="$(basename "$url")"
  if grep -q "^$name," "$REPORT"; then
    echo "[$n/$TOTAL] $name ya procesado, se omite"; continue
  fi
  t0=$(date +%s)
  src="$WORK/src_$name"; out="$WORK/web_$name"

  if ! curl -sf -o "$src" "$url"; then
    echo "[$n/$TOTAL] ERROR al descargar $name"; echo "$name,,,,,,error_descarga," >> "$REPORT"; continue
  fi
  pages_src=$(pdfinfo "$src" 2>/dev/null | awk '/^Pages:/{print $2}')

  gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pdfwrite -dCompatibilityLevel=1.6 \
     -dFastWebView=true -dDetectDuplicateImages=true \
     -dDownsampleColorImages=true -dColorImageDownsampleType=/Bicubic \
     -dColorImageResolution=$PPI -dColorImageDownsampleThreshold=1.0 \
     -dDownsampleGrayImages=true -dGrayImageDownsampleType=/Bicubic \
     -dGrayImageResolution=$PPI -dGrayImageDownsampleThreshold=1.0 \
     -dAutoFilterColorImages=false -dColorImageFilter=/DCTEncode \
     -dAutoFilterGrayImages=false -dGrayImageFilter=/DCTEncode -dJPEGQ=$JPEGQ \
     -sOutputFile="$out" "$src" >/dev/null 2>&1
  gs_ok=$?

  pages_out=$(pdfinfo "$out" 2>/dev/null | awk '/^Pages:/{print $2}')
  size_src=$(stat -c %s "$src")
  size_out=$(stat -c %s "$out" 2>/dev/null || echo 0)

  # Se usa la versión optimizada solo si es válida, conserva las páginas y pesa menos
  if [ $gs_ok -eq 0 ] && [ -n "$pages_out" ] && [ "$pages_out" = "$pages_src" ] && [ "$size_out" -lt "$size_src" ]; then
    final="$out"; accion="optimizado"
  else
    final="$src"; accion="original_sin_cambios"
  fi
  size_final=$(stat -c %s "$final")
  lin=$(head -c 1024 "$final" | grep -ac Linearized)

  if s3cmd put --acl-public --mime-type=application/pdf \
       --add-header="Cache-Control: public, max-age=31536000" \
       "$final" "$BUCKET/web/$name" >/dev/null 2>&1; then
    :
  else
    accion="error_subida"
  fi

  t1=$(date +%s)
  awk -v a="$name" -v s="$size_src" -v f="$size_final" -v p="$pages_src" -v l="$lin" -v ac="$accion" -v t="$((t1 - t0))" \
    'BEGIN{printf "%s,%.2f,%.2f,%.1f,%s,%s,%s,%s\n", a, s/1048576, f/1048576, (1-f/s)*100, p, (l>0?"si":"no"), ac, t}' >> "$REPORT"
  printf "[%d/%d] %s  %.1f MB -> %.1f MB  (%s, %ss)\n" "$n" "$TOTAL" "$name" \
    "$(echo "$size_src/1048576" | bc -l)" "$(echo "$size_final/1048576" | bc -l)" "$accion" "$((t1 - t0))"
  rm -f "$src" "$out"
done < "$WORK/urls.txt"

echo "Informe: $REPORT"
