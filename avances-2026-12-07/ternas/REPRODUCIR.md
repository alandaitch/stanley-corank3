# Reproducir el cierre de ternas

7 de diciembre de 2026. Ningún humano revisó este texto.
`R` es la raíz del repositorio, `W` el directorio de trabajo y `COLA` la
ubicación de `cola.py`. Se requiere Python con Z3; los registros finales
usaron Z3 5.4.1. Cada comando de cómputo pasa por la cola.

## Integridad

```sh
cd "$R/avances-2026-12-07/ternas"
shasum -a 256 -c huellas.txt
cd "$R/avances-2026-12-07/revision"
shasum -a 256 -c huellas.txt
```

El paquete c3b/c4 contiene cuatro `.json.gz` y un `metadata.json`, con hashes
de esos archivos. No contiene rutas absolutas ni enlaces.

```sh
mkdir -p "$W/ternas/reproduccion/cbc4"
tar -xJf "$R/avances-2026-12-07/ternas/certificados_c3b_c4.tar.xz" -C "$W/ternas/reproduccion/cbc4"
```

## Coberturas con el código de revisión

Una ejecución por certificado, sin trabajadores paralelos. Tope de 300 s por
consulta y 600 s por certificado. Las comprobaciones ya registradas no se
repitieron al empaquetar; esta es la instrucción para rehacerlas.

```sh
for cert in "$R/avances-2026-12-07/ternas"/cert_c3a_*.json.gz "$W/ternas/reproduccion/cbc4"/c3b_*.json.gz "$W/ternas/reproduccion/cbc4/c4_9_libre.json.gz"
do
  nombre="${cert##*/}"
  python3 "$COLA" --gb 1 --nombre ternas -- python3 -B "$R/avances-2026-12-07/revision/verificar_sec9.py" archivo "$cert" --extensible --por-camaras --timeout 300 --tope-total 600 > "$W/ternas/reproduccion/${nombre%.json.gz}.jsonl" || exit $?
done
```

Se esperan `unsat` en los catorce archivos y en todas sus cámaras. Un `sat`,
`unknown` o corte por tiempo impide contar ese control como concluido. Las
etiquetas `parcial` de 141 y `fusion` de 148 pertenecen al buscador; sus
coberturas universales están en los registros del verificador.

## Recuento y control de procedencia

```sh
python3 "$COLA" --gb 1 --nombre ternas -- python3 -B "$R/avances-2026-12-07/ternas/recuento.py" "$W/ternas/reproduccion/recuento.json" 96 127 128 129 141 142 143 147 148 149
cmp "$W/ternas/reproduccion/recuento.json" "$R/avances-2026-12-07/ternas/recuento_historico.json"
python3 "$COLA" --gb 1 --nombre ternas -- python3 -B "$R/avances-2026-12-07/ternas/control_cierre.py" "$W/ternas/reproduccion/control_cierre.json"
```

Se esperan 9.900/9.900 cámaras c3a, 1.500/1.500 c3b y 160/160 c4,
14 patrones, 50.300 construcciones y cero errores de procedencia.
El recuento usa las incidencias y simetrías del código de revisión.
`censo.py` y `inventario_L5.py` conservan los inventarios auxiliares del autor.

El control de procedencia compara archivos, familias y registros. Las
respuestas universales provienen del verificador de cobertura; las
implicaciones hacia puntos libres y ausentes usan los lemas citados en
`RESULTADO.md`. Ejecutar ese código no constituye por sí solo una revisión
independiente nueva del autor del buscador.
