# Investigación sobre Stanley en corrango tres

El informe contiene los enunciados, las demostraciones y sus límites.
La sección 5 resuelve la Conjetura D mediante un certificado finito.
Las secciones 1 a 4 prueban el caso simple sin cómputo.
La sección 6 trata familias ponderadas. Los pesos generales quedan abiertos.
Falta una revisión humana.

## Archivos

- `informe.md` contiene el texto editable, con fórmulas en LaTeX.
- `Stanley-corrango-tres.pdf` contiene la versión para lectura.
- `intentos-y-limites.md` reúne los caminos insuficientes y sus testigos.
- `controles/` contiene los programas, las incidencias y sus registros.
- `dictamenes/` contiene revisiones matemáticas de instancias independientes.
- `reproducir.py` reejecuta los programas y compara sus salidas con los registros.

## Reproducción

Usá Python 3.10 o posterior, con su biblioteca estándar.
El segundo certificado exhaustivo requiere además un compilador C++17 llamado `g++`.
Desde esta carpeta ejecutá ambos certificados de D original con:

```sh
python3 reproducir.py certificado
```

Para ejecutar también la batería de incidencias, etiquetas, ideales y pesos:

```sh
python3 reproducir.py todo
```

El controlador crea una copia temporal y compila allí. Conserva los archivos del paquete.
Las comparaciones admiten solamente diferencias de espacios finales o saltos finales.
Los códigos de salida indican discrepancias o fallos.
La suite completa necesita algunos minutos.

## Controles iniciales del repositorio

Los dos registros originales están en `controles/base/`.
Para reproducirlos, usá un clon de la revisión indicada y un entorno virtual.
En esta investigación funcionaron Python 3.12, NumPy 2.5.5 y SciPy 1.18.1.

```sh
git clone https://github.com/alandaitch/stanley-corank3.git stanley-corank3
cd stanley-corank3
git switch --detach b2724c11b219bb4fb085828dbe42a077cd58499a
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install numpy==2.5.5 scipy==1.18.1
python3 virtual_d.py casos
python3 virtual_d_hip.py azar 1 20000
```

Los datos numéricos aleatorios pueden incumplir las restricciones geométricas.
Los ensayos de incidencia construyen rectas o comprueban sus intersecciones.
Los conteos finitos de la sección 5.5 enumeran parámetros necesarios para un fallo.
Cada implementación aplica su propia relajación y obtiene un total diferente.

## Correspondencia

| Resultado | Programa principal | Control independiente |
|---|---|---|
| D original, prueba finita | `raiz/decidir_d.py` | `geometria/verificador_global.cpp` |
| D original, ejecución en espacios | `local/revision_d.py` | `hall/control_incidencias.py` |
| D′ y desperdicio | `hall/d_prima.py` | `local/revision_prima.py`, `raiz/comprimido.py` |
| Paso de etiquetas a monomios | `geometria/revision_simple.py` | `local/revision_prima.py` |
| Incidencia y límites del bloque completo | `raiz/sondeo.py`, `raiz/testigo.json` | `local/incidence.py`, `geometria/geometry.py` |
| Diferencia entre D y D′ | `hall/separa_reglas.py` | Trazas completas en `hall/ejemplo_reglas.json` |
| Dilatación | `local/pesos.py` | `hall/revision_escala.py` |
| Rectas triples con puntos pesados | `geometria/weights.py` | `hall/revision_ponderada.py` |
| Haces con pesos arbitrarios | `geometria/haz_ponderado.py` | `raiz/haz.py` |
| Una clase excepcional, dos grupos grandes | `geometria/doslargas.py` | `hall/revision_pegado.py` |
| Eliminación con rectas triples | `local/triples_peso.py` | `hall/revision_una_clase.py`, `geometria/revision_paridad.py` |
| Rectas colgantes ponderadas | `geometria/bosque.py` | `local/revision_bosque.py` |
| D′ sobre pesos uno y dos | `geometria/binarios.py` | `hall/revision_binaria.py` |
| Pegado incompatible con un ideal fijo | `local/obstaculo_peso.py` | `geometria/treslargas.py` |

Todas las rutas de la tabla parten de `controles/`.
El dictamen combinatorio sobre D también describe una versión preliminar con más filtros.
El informe y los dos certificados entregados usan las cotas finales.
