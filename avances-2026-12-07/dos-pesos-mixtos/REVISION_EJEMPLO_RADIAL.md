# Revisión independiente del ejemplo radial

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé el [ejemplo radial](EJEMPLO_RADIAL.md), §§1 a 4.
Uso sus símbolos $D=r+24$, $d=D-3$, $\alpha=(8,8,8)$ y $C=\alpha+\mathbb N^3$.
Escribo $C_j=C\cap\Delta_j$.
Llame $X$ a las 18 ausencias exteriores de grado $d$.
Para un conjunto $V$ de caras, $\partial V$ denota sus divisores inmediatos.

En cada grupo de cinco ausencias, la suma transversal es como máximo 14.
Una transferencia unitaria no alcanza el cono $C$.
Dos grupos distintos tampoco se tocan.
En grado $d-1$ faltan fuera del cono exactamente las seis permutaciones de $(6,7,r+7)$.
En grados menores ya no falta ninguna posición exterior.
El numerador da exactamente este déficit por las seis rectas de tamaño cuatro.

Hay otra forma de forzar la esquina prohibida del camino.
En grado 24 el perfil plano tiene un único ausente.
En cada grado $j$ desde 24 hasta $d+1$ faltan $j-23$ posiciones.
Los múltiplos del primer ausente agotan esas posiciones.
Por la condición 1 del camino, aquel ausente debe representar $\alpha$.
La esquina anterior de grado $d+1$ requiere entonces una de las seis ausencias intermedias.
Esto vale para cualesquiera ejes y aunque inicialmente se permita un perfil impuro.

Para los tres sectores, cada posición de $X$ tiene un ganador por margen mínimo cuatro.
Los sucesores de cada ausencia exterior intermedia comparten ganador.
Además cada posición de $X$ conserva su ganador al subir por cualquier eje.
Así se aplican los §§3 y 4 de [Sectores radiales](SECTORES_RADIALES.md).

## 2. Comprobación directa del inflado del ejemplo

Sea $\psi$ la aplicación que incrementa una coordenada máxima, con prioridad fija.
Ponga $U=\Delta_{d+1}\setminus C$.
El primer conjunto de caras es $U\setminus\psi(X)$.
Para peso $w$ se toman sus imágenes por $\psi^{w-1}$.

Antes de quitar $\psi(X)$, los divisores en grado $d+1+j$ son exactamente $\psi^j(U)$.
Aquí $0\le j\le w-1$.
Una inclusión resulta de aumentar por el mismo eje.
Para la otra tome $v\le u+(w-1)e_i$ con $u\in U$ y ganador $i$.
En ese grado $v_i\ge u_i+j$ y las otras coordenadas no aumentaron.
El punto $v-je_i$ sigue teniendo ganador $i$.
Como $u$ es exterior, alguna coordenada distinta de $i$ estaba bajo ocho.
Esa deficiencia se conserva y $v-je_i\in U$.
En grados menores que $d+1$ se obtienen todas las posiciones exteriores.
Basta mantener una deficiencia y aumentar otro eje hasta $d+1$.

Quitar las caras de $\psi^w(X)$ resta 18 posiciones arriba.
Entre los divisores inmediatos solo podrían perderse predecesores de esas caras.
Cada predecesor tiene sus tres sucesores dentro del conjunto anterior a la quita.
Al pasar entre dos de ellos la suma transversal llega como máximo a 15.
El margen inicial mínimo es $4+w$ y puede caer en dos unidades.
Después de restar $w-1$ al ganador, sigue ganando.
Por tanto los tres sucesores son imágenes de posiciones de $U$.
La lista transversal del ejemplo muestra que se pierden exactamente seis predecesores.
Son las seis permutaciones de $(6,7,r+7+w)$.

Un grado más abajo tampoco interfieren las posiciones inicialmente ausentes.
Cada predecesor de esas seis posiciones tiene sus tres sucesores en la capa anterior original.
La suma transversal de esos sucesores es como máximo 14.
El mismo margen basta para restar $\max(0,w-2)$ al ganador.
Las seis posiciones forman parejas separadas que no cubren ninguna terna de sucesores.
Ya no se pierde ningún divisor adicional.

En grado $d+1+j$, el conjunto $\psi^j(U)$ tiene $24j$ posiciones menos que el exterior.
En efecto, el exterior crece en 24 por grado.
Este déficit es el de las 24 rectas ordinarias por el punto nuevo.
Su contribución conjunta con la del punto es
$$
             24\,\frac{t^{D-1}-t^D}{(1-t)^3}.
$$
Las 18 ausencias superiores y seis inferiores corresponden a las rectas de cuatro.
El cono corresponde a la recta prolongada.
Esto verifica directamente la serie para todo peso.

## 3. Una firma de dos colores con una cara corregida

**Resultado adicional candidato a mano.**
Desde el mismo certificado previo existe una firma de dos colores para peso uno.
Requiere cambiar una cara del relleno usual de este camino.
El resultado atañe al paso tropical definido sobre las caras.

Escriba $T=\Delta_d\setminus(C\cup X)$.
Ponga $R=r+7$.
Dé color $y$ a las posiciones que cumplan
$$
                 x<8\le y\qquad\text{o}\qquad (x=8\text{ e } y\ge R).
$$
Dé color $x$ a las restantes.
Es una partición monótona del ortante, independiente de $z$.
La región de $y$ se conserva subiendo $y$ o bajando $x$.
La de $x$ cumple las condiciones opuestas.
Llame $\phi$ al aumento por el color.
Es inyectiva y preserva el exterior.
Para entrar al cono aumentando $x$ se necesitaría $x=7$, con $y,z\ge8$.
Pero entonces el color sería $y$.
Para entrar aumentando $y$ se necesitaría $y=7$, cuyo color es $x$.

Traslade las ausencias de $X$ con coordenada mayor $y$ por $e_y$.
Traslade las demás por $e_x$.
Llame $X'$ al resultado y tome
$$
                     V=\Delta_{d+1}\setminus(C\cup X').
$$
Los traslados coinciden con $\phi$ salvo en $q=(6,8,R)$.
Efectivamente, en el grupo de $y$ se tiene $x\le8$ y $y\ge R$.
En el grupo de $x$ se tiene $x\ge R>8$.
En el de $z$, solo $q$ alcanza $y=8$.
Las potencias puras siguen sus colores.

**Serie.**
Las ausencias de $X'$ siguen separadas entre grupos.
Las potencias trasladadas siguen aisladas.
Los grupos de $x,y$ mantienen sus proyecciones transversales.
El grupo de $z$ tiene ahora las proyecciones
$$
                    (7,7),\ (8,6),\ (8,7),\ (7,8),\ (9,6).
$$
Ninguna pertenece al cono.
Algunas son vecinas del cono, por lo cual hay que comprobar la sombra.
Una ausencia exterior inferior que toque ese grupo debe tener $z\ge R-1$.
Su sucesor por $z$ sigue siendo exterior.
Por tanto su proyección debe estar en la lista.
Las dos primeras sirven, pues ambos incrementos planos también figuran.
Para las tres últimas hay respectivamente un sucesor exterior presente con proyección
$(9,7),(7,9),(10,6)$.
Así solo faltan las dos primeras.
En consecuencia
$$
                \partial V=\Delta_d\setminus(C\cup B'),
$$
donde $B'$ son las seis permutaciones de $(6,7,R)$ trasladadas según el eje mayor.
El traslado es el mismo que para los grupos de $X$.
Cada pareja queda separada de las otras y del cono, con suma transversal máxima 14.
En grados menores falta solo el cono.
La contabilidad del §1 con $r$ reemplazado por $r+1$ verifica la serie.

**Regla de la recta.**
El punto $q+e_x=(7,8,R)$ no es imagen de $\phi$.
Sus predecesores por $x,y$ tienen colores $y,x$, respectivamente.
Por tanto $\phi(T)\subseteq V$.
Las caras agregadas son las posiciones exteriores fuera de $\phi(\Delta_d)$, con este cambio.
Retire $q+e_x$ y agregue $q+e_y$.
Por monotonía, una posición fuera de la imagen cumple la regla de la recta.
La nueva posición $q+e_y$ solo podría infringirla por su preimagen $q$.
En efecto, toda infracción daría una preimagen al restar el eje prohibido.
Esa preimagen tendría el color del eje por monotonía.
Se necesitaría, pues, un $t\in T$ de color $y$ con $t_x\ge6$, $t_z\ge R$.
Entonces $t_y\le8$, y el color exige $t_y\ge8$.
Las tres igualdades obligan a $t=q$, ausente.
Esto prueba el paso para peso uno.

**Límite de esta firma.**
No se puede repetir la misma partición para peso dos.
Se tiene
$$
                    \partial\phi(V)\subseteq V\cup\phi(\partial V)
$$
por monotonía al restar otro eje.
Toda posición adicional fuera de $V$ debe pertenecer a $X'$.
La posición $q+e_x$ no es imagen.
De las 17 restantes, seis tienen preimagen en $B'\subset X$.
Ninguna de esas seis preimágenes es $q$.
Por tanto se agregan a lo sumo 11 posiciones.
En peso dos la fórmula del §2 pide $|V|+12$ posiciones en grado $d+1$.
Esto solo excluye esa repetición concreta.

## 4. Control independiente

Preparé el [programa](revision_ejemplo_radial/control.py) y su [registro](revision_ejemplo_radial/control.log) antes de leer el programa original.
Calculé el perfil contando subconjuntos generadores por tamaño.
Desconté los soportados en un solo punto y después los de rango dos por recta.
Calculé los divisores desde los maximales y comparé todas las capas.
Verifiqué las seis elecciones ordenadas de ejes para la esquina prohibida.
También controlé la firma de dos colores y su corrección para peso uno.

Para cada $r$ de la tabla ensayé pesos $1,2,3,4,7,10$ con los tres sectores.

| $r$ | Caras anteriores | Caras finales |
|---:|---:|---:|
| 5 | 354 | 378 |
| 6 | 378 | 402 |
| 7 | 402 | 426 |
| 8 | 426 | 450 |
| 9 | 450 | 474 |
| 10 | 474 | 498 |
| 12 | 522 | 546 |
| 17 | 642 | 666 |

En los 48 casos coincidieron los perfiles y las posiciones esperadas.
En los ocho casos de dos colores obtuve exactamente 11 posiciones adicionales al repetir.

## 5. Segunda lectura

Revisé el texto final del ejemplo, su §5 y el programa del autor.
Reproduje ambos registros sin diferencias.
La comprobación del autor incluye el intervalo completo de cinco a doce para $r$.
Mi comprobación usa otros pesos y calcula los coeficientes por subconjuntos.
El alcance general del ejemplo se deduce de la prueba a mano.

Sin objeciones pendientes.
