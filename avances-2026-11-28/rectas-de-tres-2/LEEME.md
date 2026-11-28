# Rectas de tres puntos, segunda parte

Abrí primero `RESULTADO.md`. Después `INTENTOS.md`.
Los programas importan `../rectas-de-tres` y `../estrategia`.

| Archivo | Qué hace |
|---|---|
| `RESULTADO.md` | Enunciados, pruebas, contraejemplos y evidencia. |
| `INTENTOS.md` | Lo que falló y por qué. |
| `vivos.py` | Órdenes vivos por piso con pesos numéricos. Búsqueda numérica `pila_num`. |
| `dominio.py` | Anidamiento por dominancia de rangos. Búsqueda `pila_dom`. |
| `exh_dom.py` | Teorema D en Fano y AG(2,3): todos los órdenes de rangos. |
| `exh_cat.py` | Teorema D en el catálogo de 5 a 8 puntos. |
| `exp_dom.py` | Conjetura D y cierre por dominancia en sistemas de Steiner y restricciones. |
| `exp_cat_azar.py` | Conjetura D en los catálogos de 9 y 10 puntos, con muestras. |
| `caso9.py` | Control numérico de las fallas por dominancia de 9 puntos. |
| `contraejemplo_T3a.py` | Contraejemplo a T3a, por tres programas. |
| `contraejemplo_A.py` | Contraejemplo a la variante A de Pa, por tres programas. |
| `contraejemplo_AB.py` | Falla de A y de B a la vez, por dos programas. |
| `verif_h.py` | Control del Teorema D contra `h`. |
| `tipo_comun.py` | Tipo común por cono de rangos, por muestreo numérico. |
| `exp_cierre.py` | Cierre de la clase "admite" con pesos numéricos. |
| `exp_clases.py` | Clases por posición de `G`. |
| `exp_canonica.py` | Reglas fijas para elegir el orden superior. |
| `correr_dom.sh` | Lanzador de corridas largas. La variable `COLA` puede traer el prefijo de la cola. |
| `registros/` | Salidas JSON y registros. Las líneas "Cola de la Mac" son mensajes de la cola. |

Requisitos: Python 3.9 o posterior. No hace falta ningún paquete externo.
