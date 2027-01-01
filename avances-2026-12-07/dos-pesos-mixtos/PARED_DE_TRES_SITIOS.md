# Una pared de tres sitios exige saltar entre certificados

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Considere el uniforme simple $U_{3,4}$ con pesos reales positivos $x,y,z,w$.
Escriba $n=x+y+z+w$.
Llame perfil pedido a
$$
 P_*=\sum_{j<k}t^{a_j+a_k}-2\sum_j t^{a_j},
 \qquad (a_1,a_2,a_3,a_4)=(x,y,z,w).
$$
Use sumas formales con exponentes reales.
Tome tres sitios $A,B,C$ positivos de suma común $n$.
Pida la identidad de perfiles por inclusión y exclusión del §2.
Esto permite cancelaciones arbitrarias.

**Teorema candidato a mano.**
Fije un vector de referencia $(p,r,s,u)$ con
$$
 p\ne r,\qquad \max(p,r)<s<u=p+r.
$$
Cerca de esos pesos considere la fórmula
$$
 A=(y,z,x+w),\qquad B=(w,y+z,x),\qquad C=(x+y,z,w).                 \tag{1}
$$
Fije como sitios de referencia los de (1) en los pesos de referencia.
Existen entornos de los pesos y de los sitios de referencia con estas propiedades.

- Si $x+y\ge w$, la única solución local es (1).
- Si $x+y<w$, no existe solución local.

Ordene los sitios según los de referencia.
Puede permutar conjuntamente los ejes.

Así queda excluida la prolongación continua de **esta familia** al atravesar la pared.
Tampoco sirve deformar los sitios continuamente dentro de la fibra de referencia.
Su solución inicial es aislada.
La conclusión alcanza cualquier cambio de disco que conserve la continuidad de los sitios.
Otras familias sí pueden cubrir ambos lados.

## 2. Perfil local

Escriba
$$
 A=(a,b,c),\quad B=(d,e,f),\quad C=(g,h,i),
 \qquad v=\min(b,h),\quad l=\min(d,g).
$$
En todo el entorno, achicándolo si hace falta, se cumple
$$
 a<d,g,\qquad b,h<e,\qquad f<i<c.
$$
Para cada terna $X$ ponga
$$
 R(X)=\sum_j t^{n-X_j}-\sum_{j<k}t^{n-X_j-X_k}+t^{n-|X|}.
$$
Use los mínimos coordenada a coordenada, escritos por yuxtaposición.
El perfil de los sitios es
$$
 P=R(A)+R(B)+R(C)-R(AB)-R(AC)-R(BC)+R(ABC)-3.
$$
Para enteros, aplique inclusión y exclusión a las tres cajas de divisores.
La caja de $X$ aporta $\prod_j(1-t^{X_j})$ al numerador.
Invierta $t$ y multiplique por $t^n$.
Resulta $t^n-P-3$.
Por tanto $P=P_*$ equivale al numerador pedido.

Los mínimos dobles son $(a,b,f),(a,v,i),(l,h,f)$.
El mínimo triple es $(a,v,f)$.
Sustituya esos mínimos y cancele términos comunes.
Queda una contribución positiva por cada entrada de la primera lista.
Queda una contribución negativa por cada entrada de la segunda.
$$
\begin{aligned}
 M={}&( n-\max(d,g),\ n-e,\ n-c,\ c,\ n-\max(b,h)-f,\\
     & n-a-i,\ n-v-i,\ n-l-h,\ n-l-f,\ n-a-v-f),\\
 D={}&(a,b,c,d,e,f,g,h,i,\ n-a-b-f,\ n-a-v-i,\ n-l-h-f).
\end{aligned}                                                        \tag{2}
$$
Cuente repeticiones, incluso cuando hay empates.

## 3. Prueba

En la referencia la primera lista vale
$$
 (u+s,\ p+u,\ r+s,\ p+u,\ r+u,\ p+s,\ u,\ u,\ r+s,\ u).
$$
Todas las entradas son al menos $u$.
La mayor, $u+s$, es única.
La segunda lista vale
$$
 (r,s,p+u,u,r+s,p,u,s,u, u,p,r).
$$
Todas las masas positivas pedidas son al menos $u$.
La mayor también es $u+s$.

Separe por intervalos disjuntos todos los valores distintos de referencia.
Por continuidad, restrinja los entornos para conservar esas pertenencias.
En los intervalos de $p,r,s$ faltan contribuciones positivas.
La comparación de coeficientes obliga a
$$
 a=y,\qquad b=h=z,\qquad f=x,\qquad
 n-a-v-i=x,\qquad n-l-h-f=y.
$$
En el intervalo mayor solo hay una contribución por lado.
Entonces $n-\max(d,g)=z+w$.

Se deduce $i=w$, $g=x+y$, $l=w$ y $\max(d,g)=x+y$.
En particular $x+y\ge w$ y $d=w$.
Las sumas de los sitios recuperan (1).

Recíprocamente, use (1) con $x+y\ge w$.
Entonces $v=z$ y $l=w$.
La primera lista contiene las seis masas de parejas.
Sobran $x+w,y+z,x+y,w$.
La segunda contiene dos copias de cada peso.
Sobran las mismas cuatro masas.
Así $P=P_*$ y queda probado el teorema. $\square$

## 4. Salto para pesos enteros

Tome $(p,r,s,u)=(2,3,4,5)$.
Fije $y=3,z=4,w=5$ y pida $|x-2|\le1/10$.
Use distancia máxima coordenada a coordenada de los sitios a la referencia.
Permita distancia hasta $1/10$.
Se mantienen las desigualdades del §2.
Ninguna masa de (2) cambia más de $4/10$.
Sirven intervalos de radio $4/10$ centrados en los valores enteros de referencia.

Multiplique por $k\ge10$ entero.
En pesos $(2k,3k,4k,5k)$ use los sitios de referencia multiplicados por $k$.
Disminuya una unidad el primer peso.
Cualquier solución, aun real, exige algún desplazamiento mayor que $k/10$.
Esto vale tras cualquier permutación de los sitios.

**Una solución distinta.**
Para todos los pesos use
$$
 (x,y,z+w),\qquad (x,y+z,w),\qquad (x+y,z,w).
$$
En esta familia $AC=ABC$.
Por tanto basta sustituir en
$$
 R(A)+R(B)+R(C)-R(x,y,w)-R(x,z,w)-3=P_*.
$$
La obstrucción solo concierne a la continuación local.

## 5. Control

Ejecute `python3 control_pared_de_tres_sitios.py`.
Consulte `pared_de_tres_sitios.log`.
Se comparan los perfiles por las siete cajas y por (2).
Se controla (1) y se examinan entornos enteros completos.
El control no interviene en la demostración.
