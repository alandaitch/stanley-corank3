# Ternas arcoíris con la clase de peso máximo de rango tres

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sean tres clases no vacías de un matroide simple de rango tres. Sus pesos enteros positivos son $u\le v\le w$ y sus tamaños son $d,m,n$ en ese orden. Toda recta de al menos tres puntos que toca más de una clase es una terna con un punto de cada clase.

**Teorema.** Si la clase de peso $w$ tiene rango tres, la serie del dual de la expansión se realiza por un ideal puro en tres variables.

La prueba compara dos elecciones de clases. La clase menor puede trabajar con la intermedia y también con la mayor. En el segundo par la razón de pesos es más grande y la capacidad de la pila también.

Supongamos que no han bastado las construcciones. Escribimos $s=\lceil v/u\rceil$. Por [ARCOIRIS_TAMANOS](ARCOIRIS_TAMANOS.md) se tiene
$$
 s\ge3,\qquad w>2v,\qquad d<15s^2.
 \tag{1}
$$
Las tres clases tienen rango tres y en todas fracasa el intento del primer piso libre. Para la menor se usa el lema de §2 de aquella nota.

## 2. Dos cotas de incidencias

En una clase de tamaño $x$ sean $K$ el tamaño de una recta máxima y $k=x-K$. Para las secundarias que quedan al omitir esa recta, sean $B$ su cantidad y $J$ el máximo de $|F|-2$. Por [ARCOIRIS_UMBRAL, §§2 a 4](ARCOIRIS_UMBRAL.md) tenemos $x\ge2K$ y
$$
 B<\frac{3x-K-3}2+\frac{J(J+1)}2,
 \qquad
 B\ge\frac{K^2(x-K)}{x-1},
 \qquad B\ge(K-1)(J+1)+1.
 \tag{2}
$$
La primera desigualdad se obtiene antes de redondear el término $(k-1)/2$. Como $0\le J\le K-2$,
$$
 B-J(J+1)\ge(K-1-J)(J+1)+1\ge K.
$$
Por tanto
$$
 B<3x-2K-3,\qquad x>\frac{K(K-2)}3.
 \tag{3}
$$
Para ver la segunda desigualdad, basta considerar $K\ge8$, pues para valores menores ya alcanza $x\ge2K$. En el intervalo $2K\le x\le K(K-2)/3$, la función
$$
 \frac{K^2(x-K)}{x-1}-(3x-2K-3)
$$
es cóncava. En el extremo izquierdo es mayor que $K^2/2-4K+3>0$. En el derecho su primer término es al menos $K^2-4K$, pues $3(K-1)\le4(K-2-3/K)$. El segundo término en ese extremo es $K^2-4K-3$. Así el intervalo es imposible por (2) y la primera cota de (3).

## 3. La clase mayor exige muchos puntos en la menor

Aplicamos [TABLERO_DOS](TABLERO_DOS.md) con las clases de pesos $u,w$ y dejamos la intermedia como tercera clase. Tenemos $w/u>2(s-1)$ y $t=1+2\lfloor w/u\rfloor\ge4s-3$. Con $K_w$ el tamaño máximo en la clase de peso $w$, deben cumplirse
$$
 K_w\ge4s-1,\qquad d>(4s-3)\frac{n-1}{K_w-1}.
$$
Por (3) para $x=n$ se sigue
$$
 d>\frac{4s-3}3\left(K_w-1-\frac4{K_w-1}\right)>\frac{(4s-3)^2}3.
 \tag{4}
$$
Para $s=3$ precisamos $d\ge32$. Si $K_w\ge12$, la primera cota de (4) ya da $d>3(11-4/11)>31$. Si $K_w=11$, la cota (3) da $n\ge34$. Para $n=34,35$ el término $121(n-11)/(n-1)$ de (2) supera $3n-25$, imposible. Así $n\ge36$ y $d>9\cdot35/10>31$.

## 4. La clase menor no tiene tantos puntos

Ahora $x=d$ y $K,k,J,B$ corresponden a la clase de peso $u$. En esa clase
$$
 R_s=\sum_{F\text{ secundaria}}(|F|-1-s)^+\le d-K-1
$$
por [GIRO_EXTERIORES](GIRO_EXTERIORES.md), tomando las clases de pesos $u,v$. Además de (3) obtenemos
$$
 \begin{aligned}
 d(d-1)-K(K-1)&\le s(s+1)B+(K+s)(d-K-1),\\
 K(d-K)&\le s B+d-K-1.
 \end{aligned}
 \tag{5}
$$
La primera línea es (5) de ARCOIRIS_UMBRAL. La segunda cuenta los pares entre la recta máxima y su exterior. Una secundaria de tamaño $l$ cubre a lo sumo $l-1\le s+(l-1-s)^+$ de esos pares.

En particular, como $B<3d$ y $K<2+\sqrt{3d}$ por (3), se tiene
$$
 d-\sqrt{3d}<3s^2+4s+3.
$$
Con $s\ge7$, la cota (4) y la monotonía de $x-\sqrt{3x}$ para $x\ge1$ implican lo contrario. En efecto,
$$
 \frac{(4s-3)^2}3-(4s-3)-(3s^2+4s+3)
 =\frac73s^2-16s+3>0.
$$

Para $3\le s\le6$ usamos también (2) de ARCOIRIS_UMBRAL. El prefijo regular inicial tiene longitud a lo sumo $s$ porque $R_s\le k-1$. El coste regular se acota por $\lfloor(k-1)/2\rfloor$ como en el Lema 2 de D′. Reemplazando $J$ por $K-2$ y el prefijo por $q=\min(s,K-2)$, se obtiene
$$
 B\le B_*:=\min\left(3d-2K-4,\quad
 \left\lfloor\frac{3d-K-3}{2}\right\rfloor+q(K-2)-\binom q2-1\right).
$$
El reemplazo en el término del prefijo conserva una cota superior porque $p(K-2)-\binom p2$ crece hasta $p=K-2$.

La tabla da el mayor $d$ que sobrevive a las tres desigualdades de (2) y (5) que usan $B$ como cota superior de expresiones en $d,K$, sustituyendo $B$ por $B_*$. Solo se usa de (2) la cota por Cauchy. Para evitar ambigüedad se incluye el cálculo entero completo.

| $s$ | Mayor $d$ permitido por el cálculo | Un $K$ que da ese máximo | Mínimo necesario por §3 |
|---:|---:|---:|---:|
| 3 | 31 | 8 | 32 |
| 4 | 51 | 10 | 57 |
| 5 | 74 | 13 | 97 |
| 6 | 104 | 15 | 148 |

~~~python
for s in range(3, 7):
    candidatos = []
    for d in range(1, 15*s*s):
        for K in range(2, d//2+1):
            q = min(s, K-2)
            B = min(3*d-2*K-4, (3*d-K-3)//2 + q*(K-2)-q*(q-1)//2-1)
            if B*(d-1) < K*K*(d-K):
                continue
            if s*(s+1)*B+(K+s)*(d-K-1) < d*(d-1)-K*(K-1):
                continue
            if s*B+d-K-1 < K*(d-K):
                continue
            candidatos.append((d,K))
    print(s, max(candidatos))
~~~

El intervalo de $d$ viene de (1) y el de $K$ de $d\ge2K$. La última columna usa $d\ge32$ para $s=3$ y el entero mínimo estrictamente mayor que $(4s-3)^2/3$ en los demás casos. Las cotas son incompatibles. Termina la prueba.

## 5. Alcance

No alcanza comparar la clase menor solo con la de peso $v$. Para $s=3$, por ejemplo, la cota de TABLERO_DOS con esa pareja puede llevar apenas $t=5$ en lugar de los nueve que garantiza la pareja extrema. La segunda elección permite separar las dos cotas del tamaño $d$.

Si la clase de peso máximo es colineal, la comparación (2) en esa clase no está disponible. Para esa configuración quedan las condiciones de ARCOIRIS_TAMANOS. El cálculo finito de §4 comprueba desigualdades enteras. No enumera geometrías ni realiza un ensayo de pesos.

[Revisión independiente](REVISION_ARCOIRIS_RANGO.md).
