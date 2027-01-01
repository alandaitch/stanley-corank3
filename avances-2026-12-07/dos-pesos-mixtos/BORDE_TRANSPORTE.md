# El último peso antes del transporte en corrango tres

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Use la notación de [Transporte exacto](TRANSPORTE_EXACTO.md) con $c=3$.
El peso variable es $f$.
Los demás pesos suman $T$.
Ponga $D=T-2$.
Cada monomio maximal define su caja de divisores.
Sus lados son los exponentes más uno.

**Resultado candidato a mano.**
Para $f=T-1$, cada caja de cualquier certificado tiene algún lado de longitud al menos $f$.
Puede haber empates.
El transporte directo puede fallar incluso sin empates.
Para $f=T-2$, puede existir una caja cuyos tres lados sean menores que $f$.

## 2. Un hecho sobre las primeras diferencias

Sea $I$ un ideal de orden puro en tres variables con grado final $d$.
Escriba $H_I$ para su serie por grados y $G=(1-t)H_I$.
Suponga $k\ge1$ y $2k<d$.
Entonces los coeficientes $G_k,G_{k+1}$ son no negativos.
Además, si $G_k\le1$, entonces $G_{k+1}\le G_k$.

En efecto, tome sobre los racionales el cociente por todos los monomios ajenos a $I$.
La multiplicación por $x+y+z$ es inyectiva desde los grados $k-1$ y $k$.
Use la bajada de [Transporte exacto](TRANSPORTE_EXACTO.md), §3.
Es sobreyectiva desde los grados $k$ y $k+1$.
Su matriz traspuesta representa la multiplicación indicada en la base monomial.
Como sus entradas son enteras, el rango sobre los racionales coincide con el rango real.
El cociente adicional por $x+y+z$ tiene dimensiones $G_k,G_{k+1}$ en esos dos grados finales.
Tome monomios estándar para cualquier orden monomial.
Sus divisores siguen siendo estándar.
Si queda un solo monomio en grado $k$, puede quedar a lo sumo uno en grado $k+1$.
En efecto, tendría que ser una potencia pura del mismo soporte, pues $k\ge1$.
Si no queda ninguno, tampoco puede quedar alguno en el grado siguiente.

## 3. Prueba del límite

Tome $f=T-1$.
Tenemos $r=2T-4$.
Suponga que alguna caja tiene lados $X_1,X_2,X_3\le T-2$.
Como suman $2T-1$, se cumple
$$
 X_i\ge3,\quad T\ge5,\quad X_i+X_j\ge T+1\quad(i\ne j).
$$

Para cada $i$, tome todos los monomios originales cuyo exponente $v_i$ satisface $v_i\ge X_i$.
Estos grupos cubren el complemento de la caja dentro del certificado.
Hasta el grado $T$, los grupos son disjuntos dos a dos.
En grados superiores admitimos repeticiones entre los grupos.
Traslade cada grupo entero restando $X_i$ en su coordenada.
Se obtiene un ideal de orden $I_i$, vacío o puro de grado $d_i=2T-4-X_i$.
En efecto, cada maximal trasladado procede de un maximal del certificado dentro del grupo.
Ponga $G_i=(1-t)H_{I_i}$ y $k_i=T-1-X_i$.
Vale $k_i\ge1$ y $2k_i<d_i$.

Para la caja quitada, la serie multiplicada por $1-t$ es
$$
 \frac{(1-t^{X_1})(1-t^{X_2})(1-t^{X_3})}{(1-t)^2}.
$$
En grados $T-1,T$ sus coeficientes valen $-1,-3$.
En efecto, los productos de dos potencias empiezan después.
Reste los tres coeficientes individuales usando $\sum X_i=2T-1$.

Por eliminación y contracción, la serie objetivo satisface
$$
 (1-t)H_f=R+t^{T-1}((1-t)S-R).
$$
Aquí $R$ corresponde a la contracción y $S$ a la eliminación.
Ponga $S=0$ si se pierde rango.
Como $\deg R=T-2$ y $R_0=1$, obtenemos
$$
 \sum_i (G_i)_{k_i}=S_0,\qquad
 \sum_i (G_i)_{k_i+1}=3+S_1-S_0-R_1.
$$
La primera suma vale cero o uno.
Por el §2, la segunda no puede superarla.

Siempre $R_1\le2$, pues la contracción tiene rango dos.
Si $S=0$, la segunda suma sería positiva y la primera nula.
Así $S_0=1$ y la desigualdad exige $S_1\le1$.
El coeficiente $S_1$ es tres menos los colazos de la eliminación.
Esto resulta contando los no lazos del dual y restando su rango.
Entonces quedan al menos dos colazos.
Al quitarlos, los $T-2$ elementos restantes tienen rango uno.
Todos pertenecen a una sola clase paralela.

Esa clase, junto con el punto de peso $f$, genera una recta.
La recta contiene todos los elementos salvo dos como máximo.
En el dual hay entonces un circuito de tamaño a lo sumo dos.
Por tanto $h_2<6$.
En efecto, el rango dual $r\ge2$ permite comparar con el uniforme sobre $r+3$ elementos.
Si hay un lazo, $h_1<3$ ya contradice la caja.
Sin lazos, falta al menos una pareja independiente y el uniforme tiene $h_2=6$.
La caja contiene todos los monomios hasta grado dos porque cada $X_i\ge3$.
Esta contradicción prueba el límite. $\square$

## 4. Ejemplos

**Empates.** Tome tres unitarios colineales y un punto exterior de peso dos.
Tenemos $T=3$ y $f=2$.
La serie es $1+3t+2t^2$.
Sirven los divisores de $xy,yz$.
Las dos cajas presentan empates.

**Fallo sin empates.** Tome la simplificación uniforme $U_{3,4}$ con pesos $(3,2,1,1)$.
El primer peso es variable.
Aquí $T=4$ y $f=3$.
Los maximales
$$
 x^2yz,\qquad yz^3,\qquad z^4
$$
dan $(1,3,5,5,3)$, el vector requerido.
Los mayores exponentes son únicos y corresponden a $x,z,z$.
Al aumentar esos exponentes en uno, el grado tres contiene seis monomios.
Son $x^3,x^2y,x^2z,xyz,yz^2,z^3$.
El vector para los pesos $(4,2,1,1)$ pide solo cinco en ese grado.
Así el umbral $f\ge T$ del transporte directo no puede reducirse uniformemente.

**Cambio de certificado.** El mismo uniforme admite otra familia para todos los pesos positivos $f$.
Tome como maximales
$$
 x^{f-1}y^2,\qquad x^{f-1}z^2,\qquad x^{f+1}.
$$
En las primeras $f$ capas de $x$ aparecen $1,y,z,y^2,z^2$.
Las dos capas restantes contienen únicamente la celda de exponentes transversales nulos.
La serie resulta
$$
 [f](1+2t+2t^2)+t^f(1+t).
$$
En la contracción hay tres clases de pesos dos, uno y uno.
En la eliminación quedan tres clases independientes de esos mismos pesos.
Por tanto las dos series son precisamente $R$ y $S$.
Este cambio repara el fallo para cualquier peso.

**Tres lados cortos.** Numere los puntos de cero a cuatro.
Tome pesos $(5,3,2,1,1)$.
Las rectas de tres puntos son $024$ y $134$.
Complete las demás con pares.
Aquí $T=7$ y $f=T-2=5$.
Use los exponentes maximales
$$
 (3,3,3),\ (0,0,9),\ (1,2,6),\ (1,3,5).
$$
Sus divisores dan el vector requerido $(1,3,6,10,13,15,15,13,9,4)$.
Los lados de la primera caja miden cuatro.
La cota para la existencia de un lado de longitud al menos $f$ es óptima.

## 5. Alcance

El ejemplo sin empates impide transportar todo certificado directamente en el borde.
No impide elegir otro certificado para ese mismo vector.
Queda abierto si la existencia en $f=T-1$ implica la existencia en $f=T$.
Tampoco obtenemos una transformación general que reúna las direcciones largas.

## 6. Control

El [programa](control_borde.py) toma literalmente todos los subconjuntos generadores.
En otro conteo, reúne todos los divisores de los maximales.
El [registro](borde.log) comprueba los ejemplos, incluido el fallo del transporte.
El control no se usa en el argumento del §3.
