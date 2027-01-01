# Revisión de «El recorrido reducido de la Pregunta W»

*23 de diciembre de 2026. Claude Opus 5.6 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Nota revisada: [RECORRIDO_REDUCIDO_W.md](RECORRIDO_REDUCIDO_W.md). Programas y registro del revisor: [revision_recorrido_reducido_w](revision_recorrido_reducido_w/).

## 1. Veredicto

- No hallé errores graves ni contraejemplos.
- **Proposición RW.** A mi juicio está probada, dadas U y las citas. Solo el Paso 7 usa U.
- **Teorema RW.** Sale de la Proposición RW, del caso $g=0$, de la inversión y del recorrido.
- **Recorrido.** Lo repetí entero con programas propios. Son 206 870 056 candidatas y ninguna falla.
- Cada candidata tiene un certificado: una $B$ y una $E$. Lo comprobé con la definición literal.
- **Corolarios RW1 y RW2.** Salen de lo citado. No dicen de más.
- Todo sigue condicional a U. U es candidata. No la volví a revisar.
- Hallazgos: uno medio y cinco menores. Ninguno cambia un enunciado.

## 2. Hallazgos

1. **Medio. El registro no respalda todo el §4.**
   - *Lugar:* §4, «Dos versiones del programa» y «Control por inserción»; `recorrido_w.log`.
   - *Qué pasa.* El registro no tiene ningún renglón del modo `x`. Tampoco tiene la repetición de la versión publicada.
   - El encabezado atribuye las corridas a `control_recorrido_w`. La nota dice que salieron de una versión anterior.
   - La versión publicada no decidió las candidatas con $c_F=13$ y 14. Son 202 934 888 de 206 870 056.
   - *Por qué no es grave.* Mi recorrido decide todas y da las mismas cifras.
   - *Corrección.* Agregar esos renglones al registro. Corregir su encabezado. Citar este recorrido.
2. **Menor. «De qué depende» está incompleto.**
   - *Lugar:* §5.
   - Remite a «los resultados citados en el §1». Los corolarios usan otros resultados.
   - Faltan las Consecuencias 13, 15 y 22, el Lema P, la inversión y el Corolario R.
   - La Consecuencia 22 usa además las Consecuencias 19 y 20 y el Lema U. El Lema U no es la Hipótesis U.
   - *Corrección.* Listarlos ahí.
3. **Menor. «Más chica» no siempre es cierto.**
   - *Lugar:* Resumen, «da otra falla más chica»; §2, «hay otra ventana».
   - Si $C$ no tiene letras fuera de $M$, $C'=C$.
   - *Corrección.* Escribir «una falla, quizás la misma».
4. **Menor. El Paso 5 no dice por qué toda letra insertada es suelta en $C''$.**
   - *Lugar:* §2, Paso 5.
   - La razón: una reducción quita solo letras sueltas. Una letra quitada de una pareja pide antes partir la pareja.
   - Las parejas no partidas quedan enteras en $C_0$.
   - *Corrección.* Agregar ese renglón.
5. **Menor. El Paso 7 no aclara un conteo.**
   - *Lugar:* §2, Paso 7.
   - Las letras de más de $C_0$ incluyen $u$, $v$, $x$, $y$ y letras de parejas partidas.
   - Eso solo baja $g$. La cota vale igual.
   - *Corrección.* Decir «$g$ cuenta solo una parte de las letras de más».
6. **Menor. La completitud de las listas pide una cita más.**
   - *Lugar:* §3, «Las cerradas finales».
   - Con $c_F=13$ y 14 el programa usa un filtro. El filtro sale del Teorema L1.
   - La nota lo dice. No dice que ningún recorrido sin filtro llega a esas cimas.
   - *Corrección.* Agregar: «sin filtro, hasta $c=12$».

## 3. Qué rehice a mano

**La Proposición RW, paso por paso.**

- *Paso 1.* L3 da a lo sumo dos parejas, con cualquier $W_{c-2}$. Tres parejas o más no dan cerradas. Entonces no hay letras de una tercera pareja.
- L1 excluye $\{r,r'\}$. El régimen excluye $\{p,h\}$. $C$ es un origen válido, porque $p<h<r<r'$ y $n$ es suelta.
- *Paso 2.* El descenso termina. Conserva $p$, $h$, $r$, $r'$ y su orden. $C_0$ queda en el régimen.
- «El paso $C\to B$» es el paso abstracto con letra nueva $n$. No depende de $W_c$.
- *Paso 3.* Una letra fuera de $M$ es suelta en las tres palabras. Es genérica en el sentido del esqueleto.
- *Paso 4.* El Lema D dice «cerrada da cerrada». Es lo que se usa. (K1), (K2) y el tipo se conservan.
- *Paso 5.* El Lema H admite prefijos vacíos y totales. Pide un peso menor que $n$. Las letras insertadas lo cumplen y son sueltas en $W_{c-1}$.
- El Hecho 3 pasa la continuación de $C''$ a $C'$. Es «unir dos letras vecinas».
- $C'$ es cerrada y tiene continuación. Es exactamente la definición de falla.
- *Paso 6.* Una genérica de $C'$ está en $M$, y no es especial ni de una pareja. Entonces está en $C_0$.
- *Paso 7.* Una reducción no crea parejas. Toda pareja de $C_0$ es una pareja de $C$.
- En el régimen, una pareja tiene a lo sumo una letra de $\{p,h,r,r'\}$. Le queda una letra de más, no genérica. Con $k\le 4$ sale $g\le 3$.
- Sin parejas, $k\le 3$ por U₀. Con dos parejas en $C_0$, la cuenta vale igual. El Corolario D1 no hace falta.
- Una letra de más puede ser $u$, $v$, $x$, $y$ o de una pareja partida. Entonces no es genérica, y $g$ baja.
- *Paso 8.* Quitar las genéricas da una cerrada, por la Proposición R. No queda ninguna genérica: es un caso final.
- *Paso 9.* $c'-2\le 8+4+3$. Entonces $c'\le 17$.
- *Paso 10.* El orden de peso se conserva.

**La inversión.** Cambia (i) por (ii). Conserva las palabras, las parejas y los pesos. Un lado alcanza.

**Del recorrido al teorema.**

- «Tiene cadena» niega «cerrada». Entonces ninguna candidata es una falla.
- Toda $C'$ con $g\ge 1$ y $p$ anterior a $h$ es una candidata. La definición de candidata es el punto 4.
- $C_0$ tiene $k\le 4$, por U, y a lo sumo dos parejas. La lista de 298 cubre hasta tres parejas. No necesita D1.
- El Corolario 1 de la décima nota permite trabajar con palabras. El generador prueba todos los pesos.
- El caso $g=0$ está en la octava nota, §3, hasta $c=14$. Lo repetí.
- Con $c_F=9$ y 10 no hay cerradas finales con dos parejas. Lo repetí sin filtro.

**Los corolarios.**

- RW1 usa la Consecuencia 22. Da el tipo L. Su prueba da (K1) y (K2). Es correcto.
- RW2 usa las Consecuencias 13 y 15 y el Lema P. Es correcto.
- La versión con separadas usa la Consecuencia 23. La Proposición RW conserva «separadas». Es correcta.
- La nota marca la condición U y el modelo en cada enunciado.

## 4. Qué rehice por cómputo

*Independencia.* No reutilicé el núcleo del autor ni el de otro revisor. La nota ya da las cifras del recorrido: las conocía al programar. Leí el código y el registro del autor al final. Leí antes el encabezado de `tipo_l.cpp` y partes de `literal.h` y `ejemplos.cpp`.

**El decisor.** Tiene dos métodos para «tiene cadena».

- Lo crucé con una fuerza bruta literal en 9330 casos, con $c=6$ a 9. Sin diferencias. Ahí hay 1651 fallas.
- Con $c=11$ y una pareja recorrí todo el régimen de un lado: 20 321 280 disposiciones. Halla 112 fallas. Es la mitad de 224.
- Con $c=12$, una pareja y una genérica halla 2724 fallas. Es la mitad de 5448.

**Las cerradas finales.**

- Regeneré las cuatro listas con las órdenes de LEEME. Las cantidades y las sumas SHA-256 coinciden.
- Escribí otro enumerador. Da 288, 5264, 35 360 y 86 352. Son los mismos conjuntos, elemento por elemento.
- Con $c=9$ a 12 lo corrí sin filtro. Las cantidades de cerradas no cambian.
- Rehíce la base de L1: una pareja, $c=9$ a 12, un lado, todo el régimen.
- Rehíce los esqueletos de tipo L: 221 760 disposiciones. Ninguna cerrada está fuera del régimen.

**Las palabras mínimas.** Mi programa da las mismas 298: 36, 142, 112 y 8. Con $k=5$ no hay ninguna.

**El recorrido completo.** Un lado. Las doce combinaciones.

| $c_F$ | $g$ | Candidatas | Separadas | Con cadena y certificado | Fallas |
|---|---|---|---|---|---|
| 11 | 1 | 10 496 | 0 | 10 496 | 0 |
| 11 | 2 | 57 224 | 0 | 57 224 | 0 |
| 11 | 3 | 56 784 | 0 | 56 784 | 0 |
| 12 | 1 | 227 472 | 17 888 | 227 472 | 0 |
| 12 | 2 | 1 615 912 | 140 416 | 1 615 912 | 0 |
| 12 | 3 | 1 967 280 | 162 688 | 1 967 280 | 0 |
| 13 | 1 | 1 786 048 | 237 120 | 1 786 048 | 0 |
| 13 | 2 | 15 990 064 | 2 341 704 | 15 990 064 | 0 |
| 13 | 3 | 23 908 824 | 3 410 184 | 23 908 824 | 0 |
| 14 | 1 | 5 046 552 | 872 472 | 5 046 552 | 0 |
| 14 | 2 | 55 389 576 | 10 518 264 | 55 389 576 | 0 |
| 14 | 3 | 100 813 824 | 18 825 600 | 100 813 824 | 0 |
| | **Total** | **206 870 056** | **36 526 336** | **206 870 056** | **0** |

Costó 1379 segundos de procesador.

**Inserción completa.** Probé todo lugar y todo peso. Decidí la contención bajando por todas las reducciones.

| $c_F$ | $g$ | Cerradas finales | Inserciones | Con continuación | Usan toda genérica | Diferencias |
|---|---|---|---|---|---|---|
| 11 | 1 | 288 de 288 | 23 040 | 10 496 | 10 496 | 0 |
| 11 | 2 | 288 de 288 | 1 140 480 | 787 952 | 57 224 | 0 |
| 11 | 3 | 4 de 288 | 633 600 | 511 514 | 828 | 0 |
| 12 | 1 | 5264 de 5264 | 521 136 | 227 472 | 227 472 | 0 |
| 12 | 2 | 27 de 5264 | 160 380 | 109 462 | 7971 | 0 |
| 13 | 1 | 884 de 35 360 | 106 080 | 45 264 | 45 264 | 0 |
| 14 | 1 | 288 de 86 352 | 41 184 | 17 261 | 17 261 | 0 |

- «Contiene una palabra mínima» coincide con «tiene continuación» en cada inserción.
- «Usa toda genérica» coincide con el generador, inserción por inserción.

**Un control que ve fallas.** Corrí el mismo generador sobre cerradas finales con *una* pareja. Halla 40 fallas con $c'=11$ y 464 con $c'=12$. El circuito completo detecta fallas cuando existen.

**Ensayo de la reducción.** Hice descensos al azar sobre disposiciones concretas.

- Usé las 2836 fallas con una pareja, veinte veces cada una. $C'$ siempre es una falla.
- Usé 29 000 disposiciones al azar con continuación, con dos a cinco parejas y $c$ de 14 a 17.
- $C'$ siempre tiene continuación. Nunca hay $g>3$, $k>4$ ni dos parejas en $C_0$.
- Es un ensayo. No prueba nada.

## 5. Comparación con el registro del autor

- Las doce combinaciones coinciden con `recorrido_w.log`: candidatas, con cadena y fallas.
- Las nueve combinaciones separadas coinciden en la cantidad de candidatas.
- Leí el programa del autor. El generador hace lo que la nota dice. No hallé errores.
- El núcleo ampliado cambia tamaños y tipos. La búsqueda es la misma.
- Corrí tres partes del programa publicado: 981 624 candidatas, todas con cadena. Son $c_F=12$, 13 y 14.
- Las tres filas enteras de la tabla del modo `x` coinciden con mis cifras.
- Las cifras citadas del revisor de la octava nota salen de sus tablas: inserciones menos cerradas.

## 6. Qué no cubrí

- La Hipótesis U, los Teoremas U₀ y U₁ y el Corolario D1.
- Las pruebas de las citas. Leí sus enunciados y, en parte, sus pruebas. Rehíce el cómputo de L1, de L2 y del esqueleto de tipo L.
- El Lema U, los tipos T y F y las Consecuencias 9 a 23: solo comprobé que dicen lo que se usa.
- Las cerradas finales sin filtro con $c=13$ y 14.
- El otro lado. Usé la inversión.
- El modo `x` completo con $c_F=12$, $g=2$, y más arriba. Son muestras regulares.
- Las dos muestras del modo `x` del autor. Tomé otras.

*Límites.* El autor y el revisor son instancias de modelos de la misma empresa. Sus errores pueden coincidir. Usé unos 35 minutos de procesador, por estimación. Por momentos corrieron más de cuatro procesos: hice ensayos cortos durante el recorrido.
