# Revisión de «La cima en tres ternas»

*23 de diciembre de 2026. Claude Opus 5.6 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Nota revisada: [CIMA_TRES_TERNAS.md](CIMA_TRES_TERNAS.md). No hay prueba general de la conjetura de Stanley en corrango 3.

## 1. Veredicto

- La nota es correcta en lo que revisé. No hallé errores graves ni medios.
- Las pruebas a mano cierran: Lema de núcleo, Lema P₃ (1 y 2), Proposición L, Lema de reducción y Consecuencia.
- Rehíce completas las bases de S₃, S₄ y S₃′. Todas las listas tienen cadena.
- Todas las cifras que comparé coinciden con el registro del autor.
- Hay nueve hallazgos menores. Ninguno cambia un resultado. El hallazgo 1 permite un enunciado más fuerte.
- Se puede publicar con las correcciones del §2.

## 2. Hallazgos

| N.º | Gravedad | Lugar | Qué pasa | Corrección propuesta |
|---|---|---|---|---|
| 1 | menor | §5.2, S₃′; §5.3 | La hipótesis «compatibles» no hace falta en S₃′. Hay 450 ventanas finales no compatibles, con 126 360 listas. Todas tienen cadena, separadas o cruzadas. | Decirlo como dato del revisor, o quitar la hipótesis tras repetir ese cómputo. |
| 2 | menor | §5.3 y §8 | La falla con parejas cruzadas ya estaba publicada. [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, «El límite de la hipótesis», da 92 fallas con $c=6$ y 1620 con $c=7$. Da también el ejemplo $\{3,4\}$, $\{0,3\}\{1,4\}\{2,5\}$, $C=0\,1\,2\,3$. Su revisión agrega 21 800 con $c=8$. | Citar el antecedente. Explicar la diferencia: 80 de las 92 son listas. Las otras 12 tienen parejas en $W_4$. |
| 3 | menor | §2 | El Lema de núcleo tiene antecedentes sin citar. [Paso por clases](PASO_POR_CLASES.md), §1, dice que «tiene continuación» sube al insertar una suelta y al unir dos letras vecinas. [Varias parejas](VARIAS_PAREJAS.md), §2, tiene el Lema de inserción. Las dos notas tratan dos parejas en $W_c$. | Agregar un renglón «Antecedente». Lo nuevo es el enunciado para todo $j$. |
| 4 | menor | §6, «Lugar entre los resultados previos» | Falta un dato previo más fuerte que la Consecuencia 10. Es la «Consecuencia 10 reforzada» de la [revisión de Tres pasos](REVISION_TRES_PASOS_DOS_PAREJAS.md), §6.1. Dice: $W_{c-1}$ tiene tres parejas o más, o $W_{c-2}$ tiene alguna. | Citarlo como dato de un revisor. |
| 5 | menor | §9, «De qué depende» | La tabla no nombra el cómputo del punto 3 del Lema P₃. Tampoco los cómputos de los §§4, 7 y 8. | Agregar un renglón: «Exactitud de P₃ y datos; cómputo; ningún lema los usa». |
| 6 | menor | Resumen y Alcance | El Resumen omite el punto 3 de la Consecuencia (cuatro ternas). El Alcance dice «exactamente tres parejas. Un lema trata cuatro». El Lema de núcleo vale para todo $j$. La Proposición L vale con tres parejas o más. | Completar las dos frases. |
| 7 | menor | §1 | La cita de «Palabras compatibles» remite a un término que ahí se llama «Caso compatible». «Sin salida» es lo que otras notas llaman «muerta». «Ventana final» es la versión de dos pasos de «caso irreducible». | Poner el nombre viejo entre paréntesis. |
| 8 | menor | §5.1, «Antecedente» | El método aparece antes en [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §3: Proposición R, cota y método. | Citarlo junto con el Esqueleto. |
| 9 | menor | Alcance, §9 y §11 | «Un solo programa» y «ningún revisor» dejan de valer con este informe. Algunas frases pasan las 15 palabras. | Actualizar el estado y partir esas frases. |

Sobre el hallazgo 1: la frase del §5.3 «toda $C$ sin cadena se reduce a una de esas 20 ventanas» vale también sin compatibilidad. Las 20 ventanas son todas las que fallan entre las 4380 posibles.

## 3. Qué rehice a mano

**Lema H (cita).** La cita es literal. Su enunciado admite palabras con parejas y cualquier cantidad de ellas. La nota lo usa bien.

**Complementos (§1).** Resté las cuentas de cada umbral. Las dos equivalencias son correctas. Invertir cambia (i) por (ii).

**Lema de núcleo.** Es correcto.

- Toda letra fuera de $K$ es suelta en $B^*$ y en $W_c$, y pesa menos que $g$.
- El conjunto $Q$ es un prefijo, porque la restricción de $B^*$ es una lista.
- El Lema H aplica en cada inserción. La letra nueva sigue siendo $g$.
- Todo prefijo de $B$ es un prefijo de $B^*$. Eso cierra.

**Lema P₃, puntos 1 y 2.** Son correctos.

- Rehíce cada fila. En la primera tabla, $T\setminus V$ es $\pi'$ para $V$ de 5 letras.
- $B_4$ por (ii) pide $\{b_5,b_6\}\preceq\pi'$. $B_5$ por (i) pide $\pi'\preceq\{b_6,g\}$. Son las dos mitades de «fuerte» en la punta final.
- En la segunda tabla, $T\setminus V$ es $\pi'\cup\{g\}$ para $V$ de 4 letras.
- $B_3$ por (ii) pide $\{b_4,b_5,b_6\}\preceq\pi'\cup\{g\}$. $B_4$ por (i) pide $\pi'\preceq\{b_5,b_6\}$. Son las dos mitades de «débil».
- En el punto 2, una de las parejas puede contener a $g$. La prueba no lo impide.
- La equivalencia de «fuerte» con $\min(b_1,b_2)\le x\le b_1$ y $y\ge\max(b_1,b_2)$ es correcta.

**Proposición L.** Es correcta. $V\preceq B_k\cup\{g\}$ con $k+1$ letras obliga a $V\supseteq B_k$. La segunda pareja de $E$ deja un hueco en $h$, con $3\le h\le c-3$. El prefijo de $h+1$ letras tiene letras de dos parejas solamente.

**Lema de reducción.** Es correcto. Sostiene S₃, S₄ y S₃′ para todo $c$.

- La partición de $C$ hace sueltas a todas sus letras. Entonces «genérica» depende solo de $W_{c-1}$ y $W_c$.
- La definición de «genérica» excluye a $n$ y a $g$. Las dos siguen siendo las letras nuevas.
- El Corolario del Lema H pide que $z$ pese menos que las letras nuevas. Se cumple.
- El hilo $Q$, $Q'$, $Q''$ existe en cada inserción, porque la cadena anterior es una cadena.
- La palabra $W_{c-2}$ no influye. La prueba no pide compatibilidad con ella.
- Las parejas, su separación y la compatibilidad se conservan.

**Cota.** Está probada. En una ventana final, las $c-2$ letras de $C$ caben en $2(i+j)$ lugares. Además $2j\le c$. Da 6 a 8, 8 a 10 y 6 a 10.

**Palabras compatibles.** La definición es exacta para las dos palabras. $\{a,b,c-1\}$ y $\{x,y,c\}$ comparten dos puntos solo en los dos casos excluidos. La Consecuencia la usa bien, porque $M$ es un sistema de ternas.

**Consecuencia.** Es correcta. El prefijo de los puntos $0,\dots,c-2$ es propio, y por eso es bueno. Su pila termina en una $C$ de $W_{c-2}$. Los lemas admiten toda $C$. El punto 2 niega «dos separadas», que es la definición de «cruzadas».

**Alcance.** La nota no afirma de más.

- Declara el modelo: orden por peso puro y pila de un lado.
- Dice que no prueba la cima llena ni «cuatro ternas o más».
- Dice que no prueba la conjetura de Stanley ni la Conjetura A.
- El estado de cada resultado está bien puesto.

**Contradicciones.** No hallé ninguna con las notas que leí ni en la búsqueda por palabras. El ejemplo de ocho parejas de [Dos sueltas](DOS_SUELTAS.md) no choca con S₃ ni con S₄.

## 4. Qué rehice por cómputo

Programa propio: [revisor.cpp](revision_cima_tres_ternas/revisor.cpp). Registro: [registro.txt](revision_cima_tres_ternas/registro.txt). Lo escribí antes de abrir el programa y el registro del autor. Cada cadena hallada pasa por un verificador literal, con conjuntos y umbrales. La búsqueda coincide con la fuerza bruta literal en 6735 casos: todos con hasta 4 letras viejas y una muestra con 5.

**Un paso, toda $B$ y toda $W_c$ compatible.**

- Con cero o una pareja y $c$ de 4 a 8 no hay $B$ sin salida.
- Con dos parejas y $c$ de 5 a 8: 32, 420, 5244 y 65 674 sin salida.
- Con dos parejas cruzadas y $c\le8$ no hay ninguna sin salida.
- Con tres parejas y $c$ de 6 a 9 salen las cuatro filas de la tabla del §3. Con $c=9$: 310 746 240 casos, 31 936 518 sin salida y 108 120 096 de excepción.
- El Lema P₃ no tiene violaciones hasta $c=9$. El Lema de núcleo tampoco, con dos parejas hasta $c=8$ y con tres hasta $c=9$.

**Núcleos.** Con $j=3$: 10 800 y 3306 sin salida; 1800 y 788 sin salida. El criterio coincide en los 12 600. Con $j=2$ cruzadas: 60, ninguno sin salida.

**Proposición L.** El ejemplo de $c=7$ no tiene continuación entre las 24 disposiciones, con la definición literal. La proposición vale en todas las palabras con $c$ de 6 a 10 y tres o cuatro parejas. Las parejas cruzadas dan 86 688 y 18 256 con $c=7$, y 3 576 384 y 455 152 con $c=8$.

**Lema de reducción.** Lo probé en ventanas cualesquiera, con parejas en $W_{c-2}$ y sin pedir compatibilidad. Son todos los casos con $c$ de 4 a 7: 8 068 056. No hay violaciones.

**Bases, completas.**

| Lema | $c$ | Ventanas finales | Listas | Sin cadena |
|---|---|---|---|---|
| S₃ | 6, 7, 8 | 15, 30, 15 | 360, 3600, 10 800 | 0 |
| S₄ | 8, 9, 10 | 105, 210, 105 | 75 600, 1 058 400, 4 233 600 | 0 |
| S₃′ | 6, 7, 8, 9, 10 | 36, 360, 891, 819, 252 | 864, 43 200, 641 520, 4 127 760, 10 160 640 | 0 |

Totales: 60 y 14 760; 420 y 5 367 600; 2358 y 14 973 984.

**Cota, sin usarla.** Conté las ventanas finales hasta $c=13$. No hay ninguna fuera de los valores de la nota.

**Caso cruzado.** Son 1572 ventanas compatibles. Fallan 20, con 1808 listas: 80 con $c=6$, 576 con $c=9$ y 1152 con $c=10$. Son las ventanas de la tabla del §5.3. Confirmé una lista de cada una por fuerza bruta literal.

**No compatibles.** Con una y tres parejas hay 90, 225 y 135 ventanas, con $c=6$, 7 y 8. Ninguna falla.

**Intentos fallidos.** Con cuatro parejas, dos separadas y $c=8$ fallan 58 de 972 ventanas. La lista creciente está sin salida en 18 palabras $W_7$ fuera de la hipótesis. Ninguna $U_i$ continúa en las seis de $\Gamma$ con $c=8$.

**Datos del §7.** Rehíce las dos tablas completas. Coinciden todas las celdas corridas, y el reparto por pares separados.

## 5. Comparación con el registro del autor

- Abrí el registro y el programa del autor después de terminar mis corridas.
- Coinciden las cifras del §4 que el registro también da.
- En las 20 ventanas del §5.3 coinciden las palabras, la cantidad de listas sin cadena y la primera lista.
- En las 58 ventanas con cuatro parejas coincide lo mismo.
- Coincide el reparto de los casos mínimos por parejas de $B$.
- La nota copia bien el registro en las cifras que comparé.
- El programa del autor busca de otra manera: recorre por capas de conjuntos. El mío recorre en profundidad.
- El verificador del autor no usa su tabla ni su búsqueda, como dice la nota.

El registro del autor no tiene las ventanas no compatibles. La nota tampoco.

## 6. Qué no cubrí

- No compilé ni corrí el programa del autor.
- No rehíce los núcleos con cuatro parejas. La nota no los usa.
- No rehíce las celdas «no corrido» del §7.
- No revisé otra vez la prueba del Lema H más allá de leerla. Tiene su propia revisión.
- No repetí las revisiones de la Consecuencia 10 ni del Hecho 8.
- La fuerza bruta literal cubre una lista por ventana con falla. Las demás listas sin cadena salen de mi búsqueda.
- Busqué antecedentes por palabras, y leí las secciones citadas. No leí enteras todas las notas de la carpeta.
- El autor y yo somos modelos de la misma familia. Nuestros errores pueden coincidir.
- El cómputo usó unos 27 minutos de procesador, con a lo sumo 4 procesos.
