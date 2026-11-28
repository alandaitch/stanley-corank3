# Mapa de métodos para el corrango tres ponderado

Fecha: 28 de noviembre de 2026.
Rutas relativas a esta carpeta.
`CP` abrevia `../../continuacion-ponderada`.
`C27` abrevia `../../continuacion-2026-11-27`.

## 0. Lenguaje común

Toda construcción del corpus produce un ideal en tres variables.
Casi todas lo arman con dos piezas:

- La identidad (14) de `C27/informe.md`: $H_N=y^aH_{N-p}+[a]_yH_{N/p}$.
- El pegado (15): una losa $E\times[0,a)$ más el certificado de $N-p$ trasladado.

El pegado exige una sola condición: la pared del certificado superior cabe en $E$.
Para escaleras sucesivas, la condición es la ventana del Lema 4 de `../../RESULTADO.md`.
Cada corte nuevo $l'$ necesita un corte anterior $l$ con $l'\le l\le l'+\tau$.
Aquí $\tau$ es el espesor del piso nuevo.

El numerador $(1-y)^3H_N$ sólo depende de dos listas.
La primera es $\lambda_\mu$: rectas de masa $\mu$.
La segunda es $\pi_\mu=\sum_{a_p=\mu}(d_p-1)$.
Ver `CP/hall/PANALES_GENERICOS.md`, fórmula (1).
Los métodos difieren en cómo reparten esas dos listas entre pisos.

## 1. Familias de método

### F1. Pilas reales en un eje

- Idea: borrar puntos uno por uno; cada piso es la contracción real, con su espesor.
- Idea: los pisos se anidan por ventanas; el ideal es la unión de losas.
- Idea: la elección libre es el orden de borrado y el orden de los grupos.
- Alcance probado: hasta nueve clases con pesos arbitrarios (Teorema 2 de `../../RESULTADO.md`, más `CP/local/NUEVE_CON_CUATRO_COLINEALES.md`).
- Alcance probado: C1, C2, C5 de `C27/informe.md`; pesos de crecimiento rápido (`CP/raiz/CONO_PARA_TODA_GEOMETRIA.md`); un punto doble o triple (`CP/raiz/UNA_CLASE_DOBLE.md`, `CP/geometry/UNA_CLASE_TRIPLE.md`).
- Obstrucción más fuerte: ninguna regla fija de orden sobrevive.
- Dominancia: `CP/raiz/OBSTRUCCION_DOMINANCIA.md` (diez puntos de PG(2,3)).
- Recta final prescrita: `CP/local/RESTO_FANO.md` (Fano, pesos 11, 22, 44 y 1, 2, 3, 4; fallan los 24 órdenes).
- Orden por un centro: `CP/hall/BANDAS.md`. Orden uniforme de ápices: `CP/hall/PESOS_SEPARADOS.md`.

### F2. Pilas en tres ejes

- Idea: cada piso elige el eje de su espesor (Teorema 1′ de `../../RESULTADO.md`).
- Idea: la pared que debe caber es la proyección del resto sobre ese eje.
- Idea: más libertad geométrica a cambio de condiciones entre pisos lejanos.
- Alcance probado: dos rectas (`CP/raiz/DOS_RECTAS_COMPLETO.md`), cubos y paredes (`CP/raiz/CUBO.md`, `CP/raiz/PAREDES_PONDERADAS.md`).
- Obstrucción más fuerte: orden prescrito imposible con tres ejes.
- Prueba sin computadora: `CP/local/PALOMAR_CONJETURA_C.md`. Enumeración: `CP/raiz/OBSTRUCCION_C.md`.
- Extremos fijados por incidencia: `CP/raiz/PAREDES_PONDERADAS.md`. Rejilla en dos rectas: `CP/raiz/REJILLA_DOS_RECTAS.md`.

### F3. Tablero y cadenas (pilas virtuales de espesor uno)

- Idea: los pisos ya no son contracciones; son composiciones libres de $n-s$.
- Idea: basta contar partes: $t_c=\#\{L\ne L_0:|L|\ge c+1\}$; el tablero D′ las produce.
- Idea: las ventanas se cumplen porque cada etiqueta baja a lo sumo uno por piso.
- Alcance probado: todo dual simple (Teorema A de `C27/informe.md`); pesos uno y dos con presupuesto (C6).
- Alcance probado: variantes con rayos y costuras (`CP/raiz/TABLERO_DE_RAYOS.md`, `CP/raiz/COSTURAS_EN_UNA_RECTA.md`).
- Obstrucción más fuerte: la demanda firmada $t_c$ puede ser negativa.
- Cuatro puntos pesados genéricos: `CP/raiz/UNIDADES_EN_POSICION_GENERAL.md`; ver también `../../CONTINUATION.md` §3.11.
- Dos dobles genéricos: `CP/local/sonda_dos_dobles.py`.

### F4. Tablero firmado y ampliaciones

- Idea: compensar demandas negativas agregando puntos genéricos unitarios.
- Idea: cada punto agregado suma demanda positiva $v_i$ en todos los niveles.
- Idea: con suficientes puntos, el tablero vuelve a tener signo correcto.
- Alcance probado: toda geometría ponderada es restricción de otra certificada (`CP/raiz/EXTENSION_DE_CUALQUIER_GEOMETRIA.md`).
- Alcance probado: umbrales explícitos (`CP/raiz/UMBRAL_UNIFORME_PARA_MUCHOS_PESOS.md`, `CP/raiz/DISENOS_Y_RESTRICCIONES_FIRMADAS.md`).
- Obstrucción más fuerte: no hay forma conocida de quitar los puntos agregados.
- El propio documento lo declara pendiente: `CP/raiz/EXTENSION_DE_CUALQUIER_GEOMETRIA.md`.

### F5. Dilatación y reducción a un caso simple

- Idea: multiplicar todo por $b$ dilata un certificado (6.1 de `C27/informe.md`).
- Idea: intentar llevar pesos desiguales a un espacio simple con iguales conteos.
- Idea: redondear certificados dilatados racionales.
- Alcance probado: todo peso común; criterio numérico de levantamiento (`CP/raiz/LEVANTAR_A_UN_ESPACIO_SIMPLE.md`).
- Obstrucción más fuerte: Fano duplicado pide 105 parejas y sólo hay 91 (`CP/raiz/LEVANTAR_A_UN_ESPACIO_SIMPLE.md`).
- Otras: once cajas para diez ternas (`CP/geometry/DESCENSO.md`); 38 estiramientos (`CP/local/LIMITES_DE_REDUCCION.md`); molde único (`CP/local/MOLDE_FANO.md`).

### F6. Pegado de certificados

- Idea: unir certificados de bloques por sus proyecciones (`CP/raiz/UNIR_IDEALES.md`).
- Idea: agregar una clase con (15) si existe una sección compatible (C3, C4).
- Idea: núcleos comunes con varios brazos (`CP/hall/NUCLEO_COMUN_DE_TRES_BRAZOS.md`).
- Alcance probado: bloques con rectas ordinarias entre sí (`CP/raiz/COMPONENTES_CON_FONDO_COMUN.md`).
- Obstrucción más fuerte: un certificado fijo puede no tener sección compatible.
- Ejemplo de seis permutaciones: `C27/informe.md` §7. Ventana vacía entre 28 y 43: `CP/raiz/DOS_GRUPOS_EXTREMOS.md`.
- Dos grillas de 40 puntos: `CP/local/OBSTRUCCION_MASA_SIETE.md`.

### F7. Placas, paredes y panales

- Idea: marcar rectángulos o hexágonos de monomios prohibidos con histogramas dados.
- Idea: cada marca realiza las distancias de una recta; los grupos se reparten en columnas.
- Idea: muchos puntos genéricos dan un rectángulo maximal disponible (`CP/hall/PISOS_INTACTOS.md`).
- Alcance probado: rayos con longitudes hasta cuatro (`CP/local/PLACAS_DE_CUATRO_LONGITUDES.md`); suficientes genéricos (`CP/hall/PANALES_GENERICOS.md`).
- Obstrucción más fuerte: la placa de una grilla 5×7 pide 36 filas y tiene 35 (`CP/hall/RECTANGULO_DE_DOS_COLUMNAS.md`).
- Otras: `CP/local/DOS_TAMANOS_EN_DOS_COLUMNAS.md`; `CP/raiz/GENERADORES_Y_RECTAS.md` (16 generadores, 13 rectas).

### F8. Selección dentro del uniforme y certificados finitos

- Idea: partir del ideal uniforme truncado y quitar monomios de grado máximo (C4).
- Idea: o bien certificar familias finitas por búsqueda (z3, autómatas, enumeración).
- Idea: el autómata de `CP/raiz/DECIDIR_CON_MASA_EXTERIOR_FIJA.md` decide familias infinitas.
- Alcance probado: C4; nueve clases; diez clases con cinco colineales (`CP/local/CINCO_ANCLAS_EFECTIVAS.md`).
- Obstrucción más fuerte: en Fano ninguna de 16.216.200 selecciones ordenadas sirve (`CP/hall/PRIVADAS.md`).
- Otra: recortar una coordenada por caja falla en 177.147 asignaciones (`CP/local/RECORTE.md`).

## 2. Estructura común

Las ocho familias son casos de un mismo objeto.
Es una sucesión de pisos con espesores $\tau_s$ y escaleras $E_s$ anidadas.
F1 fija las escaleras por la geometría.
F3 libera las escaleras pero fija $\tau_s=1$.
F2 cambia el eje y pierde la linealidad de las ventanas.
F4 y F7 agregan masa para crear holgura.
F5 cambia la escala; F6 y F8 trabajan con un piso por vez.

Las obstrucciones también se agrupan.

- Rigidez geométrica: los cortes reales tienen sumas de subconjuntos (F1, F2). Los pesos $2^i$ obligan igualdades.
- Signo: con espesor uno, $\pi_\mu$ produce demandas negativas (F3).
- Holgura prestada: los puntos agregados no se pueden quitar (F4, F7).

`PROPUESTA.md` estudia la relajación que libera las escaleras y conserva los espesores reales.
Esquiva el signo y parte de la rigidez. No alcanza si el orden queda fijo (sección 2.2 de ese archivo).

## 3. Conjeturas auxiliares de la primera investigación

| Conjetura | Enunciado corto | Estado |
|---|---|---|
| A | Toda $N$ admite una pila real anidada en un eje. | Viva. Probada hasta nueve clases. Sin fallas en mis pruebas (secciones 2 y 4 de `PROPUESTA.md`). Reducida a espacios cíclicos (`CP/raiz/RESTRICCION_CICLICA.md`). |
| B | Todo orden de pesos admite un tipo anidado por dominancia. | Refutada: diez puntos de PG(2,3) (`CP/raiz/OBSTRUCCION_DOMINANCIA.md`). |
| C | Todo orden de borrado admite pila en tres ejes. | Refutada: `CP/raiz/OBSTRUCCION_C.md`, `CP/local/PALOMAR_CONJETURA_C.md`. |
| S | Pesos uno: pila anidada con grupos decrecientes. | Viva para pesos uno. No la ensayé con pesos uno. Ya no hace falta: D′ resuelve ese caso. Su extensión ponderada es falsa: ver abajo. |

Compatibles con toda la evidencia: A y S (sólo con pesos uno).
A es la única que implica el caso general.

Mis experimentos agregan refutaciones de reglas para A (detalle en `PROPUESTA.md`, sección 2):

- Grupos decrecientes con pesos (S ponderada): falla en 10 y 11 puntos de PG(2,3) y en 9 puntos del catálogo (`registros/adv_gdesc_pg3.json`, `registros/adv_gdesc_cat9.json`).
- Grupos crecientes: falla en 10 y 11 puntos de PG(2,3) (`registros/adv_gasc_pg3.json`).
- Primer centro libre y después el más pesado: falla en 7 y 8 puntos (`registros/adv_desc1_cat7.json`, `registros/adv_desc1_cat8.json`).
- Recta final de masa máxima y borrado decreciente fuera de ella: falla en 7 y 8 puntos (`registros/adv_l0desc_cat8.json`) y en la familia de `RESTO_FANO`.

- Alguna recta final y borrado decreciente fuera de ella (regla R): 0 fallas en 496.449 instancias exhaustivas; falla en Fano con masa 71 (`registros/adv_p4_cat7.json`).

En todos esos ejemplos existe una pila de A con otra elección.
Ninguna regla ensayada para elegir la pila de A sobrevive.
La subclase de A que sobrevive a todo lo ensayado es $A_L$: el resto final es una recta completa.
Ver `PROPUESTA.md`, secciones 3 y 4.
