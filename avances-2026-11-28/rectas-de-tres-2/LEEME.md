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
| `exh9.py`, `resumen9.py` | Teorema D9: catálogo de 9 puntos, primer centro libre, modelo D. |
| `colinas_dom.py` | Ascenso de colinas sobre los rangos contra T3-D, de 10 a 15 puntos. |
| `regla_rango.py` | Qué rango de primer centro sirve, por catálogo o por muestras. |
| `fano_rangos.py` | Fano: primeros centros con pila uniforme y con pila D, por estructura de rangos. |
| `exp_sts_pa.py` | Pa en STS(13) y STS(15), modelo D. No se corrió: la cola estaba llena. |
| `uniforme.py` | Certificados uniformes para todo el cono general de rangos. |
| `exh_unif.py` | Certificados de una hoja en catálogos y Fano (corrida de 5 a 7 puntos). |
| `verif_unif.py` | Control del Teorema U contra `h`, con pesos generales. |
| `cono.py` | Subconos del cono general y árboles de certificados (Lema U3). |
| `exh_cono.py` | Teorema U con árboles: catálogos por órbitas, AG(2,3) por órbitas, muestras. |
| `unif_ag23_orbitas.py` | Los 840 representantes de órbitas de AG(2,3) y sus certificados de una hoja. |
| `verif_arboles.py` | Control contra `h` de los 17 árboles de AG(2,3). |
| `segundo_unif.py`, `segundo_ag23.py` | Segundo programa para el Teorema U, sin reusar los módulos del primero. |
| `colinas_unif.py` | Ascenso de colinas contra T3 general, con certificados y control numérico. |
| `certificados_fano.py` | Los 30 certificados explícitos de Fano, con testigos. |
| `verif_h9.py` | Control del Teorema D9 contra `h`. |
| `resumen_aut9.py` | Resumen del Teorema U9. |
| `orbitas9.py` | Grupos de automorfismos del catálogo de 9 puntos y número de órbitas. |
| `tipo_general.py` | Tipo común en el cono general, por muestreo, con primer centro libre. |
| `tipo_puente.py` | Puente casi igual a general: pilas D que sirven en todo el cono. |
| `catalogo9_cruce.py` | Cruce del catálogo con el generador del revisor. Corrió para 7 y 8 puntos; para 9 no entró en la cola. |
| `correr_dom.sh` | Lanzador de corridas largas. La variable `COLA` puede traer el prefijo de la cola. |
| `registros/` | Salidas JSON y registros. Las líneas "Cola de la Mac" son mensajes de la cola. |

Requisitos: Python 3.9 o posterior. No hace falta ningún paquete externo.
