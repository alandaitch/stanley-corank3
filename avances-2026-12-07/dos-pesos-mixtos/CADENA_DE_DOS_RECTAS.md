# Certificados para las dos rectas pesadas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Qué pesos se admiten

En un plano proyectivo de orden $q\ge5$ tome dos rectas $r,s$ con cruce $o$.
Conserve todos los puntos exteriores a $r\cup s$ con peso uno.
Sea $d=q-1$ y $m=qd$.
Enumere $r$ fuera de $o$ como $R_1,\ldots,R_q$ y $s$ fuera de $o$ como $S_1,\ldots,S_q$.
Sus pesos son $a_i,b_j$, respectivamente, y el del cruce es $c$.
Se admite peso cero en estas dos rectas.
Esto significa suprimir el punto correspondiente.

**Teorema candidato a mano.**
Suponga que $a_1>0$.
Ponga
$$
                        P_i=id+\sum_{j=1}^i a_j.
$$
Si para cada $k=1,\ldots,q$ se tiene
$$
                 kd\le P_i\le kd+a_1\quad\text{para algún }1\le i\le q,       \tag{1}
$$
entonces hay un certificado de Stanley para el dual de la expansión.
No hay restricciones adicionales sobre los $b_j$ ni sobre $c$.
Se puede elegir el orden sobre $r$ e intercambiar las dos rectas.
La condición (1) se puede omitir si todos los $b_j$ son cero.

Cualquiera de estas tres condiciones basta para (1).

- $a_1\ge d+\max_{j>1}a_j$.
- $a_1\ge d^2$.
- Todos los $a_i$ son múltiplos de $d$ y $a_1$ es máximo.

En efecto, tome el primer $P_i\ge kd$, que existe por $P_q\ge qd$.
Si $i=1$ sirve porque $P_1=d+a_1$.
En el primer caso cada paso posterior aumenta a lo sumo $a_1$.
En el segundo caso $P_1\ge qd$.
En el tercero, si $i>1$, se tiene $P_{i-1}\le kd-d$ y el incremento es a lo sumo $d+a_1$.

En particular, se cubren ambos ejemplos de [Dos rectas pesadas](DOS_RECTAS_PESADAS.md), §§3 y 6, para todos sus parámetros.
Use como $R_1$ la marca $x$.
En el plano completo $a_1=(q+1)^2$ y $c=q+1$.
En la restricción $a_1=4q$, los demás $a_i$ valen cuatro o cero y $c=0$.
Esto proporciona certificados en los ejemplos de masas 182 y 84.
El argumento no se aplica automáticamente a la perturbación del §7 de esa nota.

## 2. Pegado con una base

Para una lista de masas positivas de suma $W$ use la escalera de [Resultado](../../RESULTADO.md), §§2–4.
Tiene un rectángulo de lados $W-b,b$ por cada suma $b$ de un prefijo propio no vacío.
Al hablar de listas de masas se descartan las partes nulas.

Borre centros hasta dejar la base elegida, que incluye los $m$ exteriores.
En cada paso usamos la escalera de las masas de las clases reales en el centro.
Dos escaleras sucesivas están anidadas si cada corte $b$ de la segunda tiene un corte de la primera en $[b,b+t]$, donde $t$ es el peso del segundo centro.
Al examinar la primera lista podemos admitir también su masa total como candidato.
Nunca se elegirá para un corte propio de la segunda, pues supera $b+t$.

Como último paso use un ideal puro para los puntos restantes.
Basta que su proyección en $xy$ quepa en la última escalera.
Para verlo, reponga los centros en orden inverso.
Al reponer un centro de peso $t$ tome su escalera en $xy$ a alturas $0,\ldots,t-1$ y el ideal ya obtenido trasladado $t$ unidades en $z$.
La inclusión de las proyecciones da cierre por divisores.
Si antes de reponer el centro la masa es $W$, la nueva parte tiene todos sus máximos de grado $(W-2)+(t-1)$.
Los máximos del ideal trasladado tienen grado $(W-3)+t$, el mismo.
La serie es la requerida por el lema de borrado de un punto de la referencia.
Este razonamiento solo exige la inclusión de la proyección del ideal usado como base.

## 3. Órdenes de centros y clases

La cadena que comienza por los $S_j$ y luego borra $R_1$ es un aporte del agente de investigación tropical de Codex.

**Primera recta.**
Borre los $S_j$ presentes en orden de índice creciente, después de enumerarlos arbitrariamente.
En cada paso use la lista
$$
                     d+a_1,\ldots,d+a_q,\quad
                     c+\sum_{h>j} b_h.                \tag{2}
$$
En efecto, una recta entre el centro y $R_i$ tiene $d$ exteriores.
El último término recoge los puntos restantes de $s$.
De un paso al siguiente solo puede disminuir o desaparecer la última parte.
Todo corte nuevo ya estaba presente.

**Segunda recta.**
Borre los $R_i$ presentes en orden de índice creciente.
Use la lista
$$
                 \underbrace{d,\ldots,d}_{q\ \mathrm{partes}},\quad
                     c+\sum_{h>i} a_h.                \tag{3}
$$
Los $S_j$ ya no están.
La última parte vuelve a ser la única que cambia.
Para pasar de la última lista (2) a la primera lista (3), cada nuevo corte tiene forma $kd$.
Su testigo está dado por (1), pues se borra $R_1$.
Aunque $P_q$ pueda coincidir con el total de la lista anterior, eso no puede suceder para el testigo de un corte propio, por el §2.

**Cruce en el mismo eje si $c\ge d-1$.**
En este caso se puede borrar ahora $o$.
Las dos rectas elegidas ya no dan clases.
Las $d$ restantes dan partes de tamaño $q$.
Para cada corte $jq$, con $1\le j\le d-1$, el siguiente múltiplo de $d$ dista a lo sumo $d-1\le c$.
Es un corte de la última lista (3) porque $jq<m$ y esa lista termina en la parte positiva $c$ después de sus $q$ partes de tamaño $d$.

**Base para $c=0$ o $c\ge d-1$.**
Use [Base del exterior de dos rectas](BASE_DE_DOS_RECTAS.md).
Si se borró $o$, la última escalera tiene $d$ partes de tamaño $q$.
La proyección $xy$ de la base ya cabe allí.
Si $c=0$, la última escalera tiene $q$ partes de tamaño $d$.
En la base intercambie $y,z$ antes de pegarla.
La proyección pedida es entonces la antigua proyección $xz$.
El §2 concluye la construcción.

## 4. El cruce en otro eje para cualquier peso

El paso siguiente permite pegar la cadena (2)–(3) para todo $c$.
Use de nuevo la base de los $m$ exteriores.
Esta vez intercambie $x,z$.
Ahora la proyección $yz$ cabe en la escalera de $d$ partes iguales a $q$ y la proyección $xy$ en la de $q$ partes iguales a $d$.

Si $c>0$, reponga $o$ usando el eje $x$ en el §2.
Use en $yz$ la escalera de $d$ partes de tamaño $q$.
La base se traslada $c$ unidades en $x$.
Si $c=0$ conserve la base sin trasladar.

En ambos casos, la nueva proyección $xy$ cabe en la escalera de la última lista (3), con $q$ partes $d$ y la parte final $c$ si es positiva.

- Con $x<c$ se tiene $y<m$ por la escalera de $yz$.
  Sirve el corte $m$ de la lista (3), que da un rectángulo de lados $c,m$.
- Un punto de la base sin trasladar satisface $x<m-jd$ e $y<jd$ para algún $1\le j<q$.
  Al trasladarlo se obtiene $x<c+m-jd$ e $y<jd$.
  Sirve el corte $jd$.

Entonces se reponen los centros de (3) y (2) en orden inverso, siempre por el eje $z$.
Esto concluye el teorema.

## 5. Generador de los certificados

El [programa](control_cadena_de_dos_rectas.py) usa el [generador de la base](control_base_de_dos_rectas.py).
Guarde ambos en un mismo directorio.
Para obtener las ternas de exponentes ordinarios de todos los máximos de los ejemplos de masas 182 y 84, respectivamente, use Python 3.12.

~~~sh
python3 -B control_cadena_de_dos_rectas.py 5 plano
python3 -B control_cadena_de_dos_rectas.py 5 restriccion
~~~

El primer argumento es el orden del plano.
Estas órdenes usan el procedimiento del §4.
La función llamada certificado recibe las listas de pesos de $r,s$ fuera del cruce y el peso del cruce.
Con un cuarto argumento verdadero usa el procedimiento del §3 cuando su condición sobre $c$ lo permite.

Sin argumentos el programa reproduce el [registro](cadena_de_dos_rectas.log).
El control no interviene en la demostración.
Para $q=5,7,8$ se generan ambos certificados por los dos procedimientos.
Se comprueba la serie completa por divisibilidad y se contrasta su numerador con el obtenido de las rectas y los puntos.
Para $q=5$ se tienen los recuentos siguientes.

| Puntos | Masa | Grado | Máximos | Monomios |
|---|---:|---:|---:|---:|
| 31 | 182 | 179 | 125 | 593860 |
| 26 | 84 | 81 | 100 | 56040 |

También se comprobaron las identidades numéricas del §4 en 108 combinaciones adicionales.
Se usaron $q=5,6,7$, sin suponer la existencia de planos de los tres órdenes.
En cada orden se combinaron las listas $a$ constantes de valor $d$, las de primer término $d^2$ y restantes $d^2+1$, y las de primer término $d$ y restantes nulos.
Para $b$ se tomaron las listas constantes de ceros o unos y la lista $0,\ldots,q-1$.
Los pesos del cruce fueron $0,1,2,2q$.
