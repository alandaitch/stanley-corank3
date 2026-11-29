# Intentos, fallas e ideas (ruta de rayos)

Fecha: 29 de noviembre de 2026. Notación de `RESULTADO.md`.
Cada punto dice qué se intentó, qué pasó y su estado.

## 1. Intentos que no cerraron la prueba general

**1.1. Presupuesto de área para toda geometría.** Estado: falso como método.
El Lema 7 acota los cargos por $J$ por hueco y $J-\ell$ por reserva.
En el plano proyectivo de orden $q$ pide cerca de $2q^2$ y hay $e=q^2$.
En el casi lápiz $e=1$ y el algoritmo no desperdicia nada.
El desperdicio medido en PG(2,q) es $0{,}4\,q^2$. La cota es holgada, no el algoritmo.

**1.2. Conteo de filas con un umbral.** Estado: probado, pero no agrega cobertura.
Si $H_\lambda\ge2\lfloor E_1/\lambda\rfloor+\sum_{i\ge2}\lfloor E_i/\lambda\rfloor+J+1$ para algún $\lambda$, nunca falta $f_p$.
Prueba: antes de la primera ronda con $f_p<\lambda$ toda oferta vale al menos $\lambda$.
En el catálogo y en las familias no cubrió ningún perfil fuera de (B) (`cobertura.py`).
Falla en planos y en el casi lápiz.

**1.3. Simulación pesimista.** Estado: probado, peor que (B).
Si cada nivel paga sólo la cota inferior $f^0_{U+J}$ de su oferta, el proceso domina al real.
Su desperdicio es del orden de $2Jk$. No sirve.

**1.4. Torre no decreciente.** Estado: descartado.
No tiene huecos, pero cada subida necesita una unidad pegada a la torre.
Reservar esas unidades cuesta $\sum_uy_u$ de área. En planos es del orden de $q^3$.
Crear la unidad a tiempo pide otra cadena forzada, de longitud $h$, que puede superar $J$.

**1.5. Torres rayo por rayo con cadenas.** Estado: descartado.
Un ladrillo del modelo de cadenas existe desde el piso 1. No puede nacer tarde.
La torre de un rayo posterior pediría un ladrillo grande durante todos los pisos previos.
El conteo (P3) no lo permite. El buscador exacto sí halla paredes generales (fusionan partes).

**1.6. Inducción por rayos o por puntos con conteo exacto.** Estado: descartado.
Agregar un punto fuerza que el piso nuevo sea la partición real de ese punto.
El paso pide que dos particiones reales consecutivas se entrelacen. No vale en general.
Es el problema de anidamiento de las pilas reales.

**1.7. Monotonía al acortar rectas.** Estado: probado salvo detalles.
Acortar una exterior de $\ell$ a $\ell-1$ quita una sola parte de tamaño $\ell-1$.
Se logra bajando en uno las etiquetas de niveles $1,\dots,\ell-2$ de una cadena.
Existe una cadena con salto al menos 2 entre los niveles $\ell-2$ y $\ell-1$, o sin nivel $\ell-1$.
Falta tratar los empates en $k$ dentro de esa cadena. No se usa en `RESULTADO.md`.

**1.8. Rayo final que no es mayor.** Estado: evidencia.
El algoritmo T terminó con toda recta $L$ por $p$. El Lema 7 vale igual.
El Lema 8 usa $f_j\ge k-j$. Con $D=\max_{i\ne L}g_i-g_L>0$ sólo vale $f_j\ge k-j-D$.
La prueba pide entonces $D\le i\,v(v-1)/2$ en cada nivel. No siempre vale.

**1.9. Dicotomía "pegado o presupuesto".** Estado: falso.
Los criterios probados no cubren todo. Hubo tres rondas de contraejemplos construidos (`hueco.py`).
Una exterior aislada, 48 puntos: fallan (B) y el pegado con recta máxima. Lo cubre el Corolario 22.
Dos exteriores aisladas, 67 puntos: falla también el Corolario 22. Lo cubre el Teorema 24 con $q=1$.
Dos exteriores aisladas, 114 puntos: falla también el Teorema 24. Lo cubre el Teorema 26.
Veinte rayos largos y dos exteriores aisladas, 758 puntos: fallan (B) y (B′). Lo cubre el Corolario 27.
Subconjuntos de planos con rectas enteras por $p$, desde 41 puntos: fallan todos los criterios de esta carpeta. Sigue abierto.
En todos el algoritmo T termina con desperdicio menor que la mitad de $e$.

**1.12. Unión con los criterios de la carpeta `pared`.** Estado: no cubre todo, con la evaluación hecha.
Primera versión: cuatro pares míos de 48 a 67 puntos quedaban fuera. Fue un error de evaluación.
La función `teoremas` prueba el teorema M sólo con cortes por tamaño. Con todos los cortes, M cubre los cuatro.
Lección: una búsqueda parcial de certificados no prueba que un criterio falle.
Quedan dos pares de PG(2,8) hallados por `pared`, de 43 y 48 puntos (`RESULTADO.md`, sección 14).
El de 43 puntos es la unión de seis rectas: tres por $p$ y un triángulo. En esa familia sólo falla $q=8$, hasta $q=16$.
No hay desigualdad que pase de "falla todo aquí" a "vale algo en `pared`": esos dos pares la refutan, con la evaluación hecha.
No evalué el criterio R (baldosas) de `pared`. Su función `teoremas` no lo incluye.

**1.10. Pegado desde $N$ en lugar de $Q$.** Estado: no sirve.
$H_{N(a)}=y^{a-1}H_N+[a-1]_yH_P$. La losa $[0,a-1)\times B$ queda un grado por debajo del zócalo.
Toda esquina de $B$ es defectuosa. Se necesita igualdad exacta. Es el Teorema 3.
El pegado desde $Q$ admite desigualdad porque $E(\pi)$ tiene el grado completo $W-2$.

**1.11. Primera versión del pegado.** Estado: reemplazada.
Torre rayo por rayo pura, con la primera cadena de D′ al final (`pegado.py`).
Falla en $TD(t,g)$ con $t\le g<1{,}7\,t$: los niveles $i\ge H-1$ sólo reciben demanda de los rayos.
Un solo ladrillo no puede cubrir dos dientes en esos niveles.
La torre mixta lo arregla: en esos niveles la primera cadena de D′ ya vale exactamente $z_{i+1}$.

## 2. Ideas siguientes

**2.1. Cadena forzada desde un umbral.** Estado: probado en una forma (Teorema 24).
La forma probada fuerza $k$ en los niveles $1,\dots,q$ y $z_{i+1}$ en los niveles mayores.
Entonces el pegado vale gratis con umbral $q+1$ y sólo queda el presupuesto (R3) y la condición (R2).
Falta la versión con una exterior como recta final (Lema 21 más cadena forzada).
Falta relajar (R2): sólo se usa para que el nivel $q+1$ no alcance al nivel $q$.

**2.2. Presupuesto con el prefijo de la primera ronda.** Estado: probado (Lema 25 y Teorema 26).
Sea $q_1$ el prefijo de la primera ronda y $W_1$ su desperdicio. Después sólo quedan $q_1$ niveles.
Alcanza $e\ge\lfloor k/2\rfloor+\binom{q_1}2+q_1(g_2+J-q_1)+W_1$.
Idea que sigue: iterar. Usar el prefijo y el desperdicio de las primeras rondas, no sólo de la primera.

**2.3. Torres admisibles generales.** Estado: observación probada.
Las condiciones (D) y (E) del Teorema 17 describen todas las torres que sirven para una pila dada.
La torre puede montar sobre $\lambda$, bajar de a uno hasta cero y saltar desde cero.
Sólo puede dejar de bajar cuando vale cero o cuando toca $\lambda$.
El programa prueba pocas torres. Un buscador por camino mínimo probaría todas.
En el ejemplo de 48 puntos con $L_0$ máxima ninguna torre sirve: $\lambda$ repite tres veces el valor 10 y la torre pide dos.

**2.4. Vida de los niveles.** Estado: idea.
Un hueco $z$ recibe a lo sumo tantos cargos como niveles activos hay cuando la ventana lo cruza.
Esos niveles cumplen $E_i>R\,z$, con $R$ las rondas previas. Las rondas previas son al menos (filas usadas)$/(J+2)$.
En PG(2,q) una cuenta continua da cerca de $0{,}45\,q^2$ cargos. Es una prueba posible para familias regulares.

**2.5. Promedio de pilas reales.** Estado: heurística.
El modelo de cadenas es un arreglo $n_i(s)$ con $n_{i+1}(s)\le n_i(s+1)\le n_i(s)$, sumas $E_i$ y capacidad $H_s$.
La pila real da $n_i(s)=\#\{M\ni v_s:|M\cap\text{resto}|\ge i+2\}$. Cumple sumas y capacidad, no la monotonía.
El promedio sobre órdenes al azar dentro de una capa cumple la monotonía en esperanza, por intercambio de $v_s$ y $v_{s+1}$.
Daría una solución fraccionaria. Falta el cruce entre capas y el redondeo.

**2.6. Particiones planas.** Estado: observación.
Con $\sigma=s+i$, el arreglo $m(i,\sigma)=n_i(\sigma-i)$ decrece en $i$ y en $\sigma$.
Es una partición plana sobre un paralelogramo. Las sumas por filas son $E_i$.
Las sumas por diagonales de contenido $\sigma-i$ están acotadas por $H_s$, con peso doble en la primera fila.
No encontré un teorema de existencia para esa combinación.

**2.7. Modo original.** Estado: evidencia.
Pagar $f_i$ en lugar de $u_i$ casi no desperdicia: $3q$ en PG(2,q).
Nunca falló en el catálogo ni en las familias. Su lema de vida vale si $\beta_{J-1}\ge k$.
Cubre sólo estructuras tipo diseño. En `C27` su prueba para el caso simple usa un certificado finito.

## 3. Correcciones a mis observaciones iniciales

- Observaciones 1 y 2 del encargo: correctas (Teorema 2).
- Observación 3: no hace falta. Un tablero sirve para todo $a\ge1$ (Teorema 1).
- "Orden de rayos": toda torre baja de a uno. El orden canónico es por capas, no rayo por rayo.
- El tablero y la ruta "pared" dan certificados de la misma forma: una losa $[0,a)\times B$ más un ideal de $Q$ (Lema 14).
  En la ruta "pared" la losa va debajo del primer piso. Aquí va de costado.
