# Intercambios en el cociente de las fases

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

Fijemos $c\ge2$ y $p=c+1<b\le t$.
Usemos la terna de anchos $b,p,t$ y la separación $c$.
La edad máxima permitida es $B=c+t-2$.
Sigamos la convención de [Dos mínimos](DOS_MINIMOS.md), DMPX, §2.
Tomemos un funcional $w$ no positivo en los cambios de histograma.
Pongamos $[n]=1+\cdots+z^{n-1}$ y $[0]=0$.
Normalicemos por área para tener $w([c]([b]+[p]+[t]))=0$.

Para cada residuo $r$ módulo $c$, usemos el representante $0\le\bar r<c$.
Escribamos
$$
 U_r=[\bar r]-\frac{\bar r}{c}[c],\qquad
 F_{LY}(r)=w\bigl(([Y]-[L])U_r\bigr).
$$

**Lema candidato CDFX1.** Todas las funciones $F_{LY}$ de esta terna son nulas.
En orden $b,p,t$ se alcanza cualquier terna de fases con la misma suma.
Los ajustes tienen error de valor cero.

No se exige coprimalidad.
El lema trata los ajustes en el orden indicado.
Para la hipótesis del cono de AETE1 faltan además operaciones que cambien la suma.

## 2. Pasar a un módulo menor

Pongamos
$$
        D=\gcd(t,c),\qquad f=F_{bp},\qquad g=F_{pt}.
$$
Por [Período de las fases](PERIODO_DE_LAS_FASES.md), PTFX1,
ambas funciones tienen período $D$.
Considerémoslas sobre $\mathbb Z/D$.
Son impares por los dos órdenes de cada pareja terminal, como en DMPX, §2.
Si $D=1$ ya se anulan.
Admitamos también $D=c$ en lo que sigue.

En la pareja terminal $p,t$ los intercambios de etiquetas y de alturas
se denotan por IFC e IAL.
IFC seguida de IAL resta $t$ a la segunda fase y añade $t$ a la tercera.
El error total de esos dos pasos tiene valor cero.
En efecto, para diferencia inicial $r$ los montos son $r-t$ y $2t-r$.
La suma $g(r-t)+g(2t-r)$ es cero por periodicidad e imparidad.
Podemos ajustar la segunda fase por cualquier múltiplo de $D$ a coste cero.
La tercera fase absorbe el cambio opuesto.

Consideremos ahora las fases $(a,u,d)$ módulo $D$.
Permitamos las tres operaciones siguientes sin restricciones.
La columna del valor indica el valor del error.

| Paso | Nuevas fases | Valor |
|---|---|---|
| IAL inicial | $(u,a,d)$ | $f(a-u)$ |
| IFC inicial | $(u+1,a-1,d)$ | $f(a-u-1)$ |
| IAL terminal | $(a,d,u)$ | $g(u-d)$ |

Cada paso de la tabla admite una realización desde cualquier levantamiento módulo $c$.
IAL terminal sirve directamente.
Antes de un intercambio inicial, ajustemos la segunda fase por múltiplos de $D$.
Elijamos el monto efectivo $m$ entre cero y $D-1$.
El valor es el indicado por periodicidad.
El monto cero da la identidad.
Para $m>0$ la desigualdad de contacto de DMPX, (1), pide $t+h\ge c+m$.
Se cumple porque $t-c$ es múltiplo positivo de $D$.
Así las traslaciones auxiliares no imponen ninguna restricción en el cociente.

Todo circuito de la tabla tiene valor cero.
Para verlo, repitamos el circuito realizando cada paso módulo $c$.
Solo hay finitos estados módulo $c$.
En dos finales de vuelta se repite el mismo estado.
El tramo intermedio es un ciclo real de fases.
Su valor es un múltiplo positivo del valor del circuito.
Por la inserción periódica de DMPX, §2, ese valor es no positivo.
En el cociente cada fila es una involución cuyo regreso tiene valor opuesto.
Repitamos el argumento para el recorrido inverso.
La otra desigualdad prueba la afirmación.

## 3. Dos traslaciones que conmutan

Definamos $\Delta v(n)=v(n)-v(n-1)$ y $\Delta^2v=\Delta(\Delta v)$.
Pongamos $x=a-u$ e $y=u-d$ módulo $D$.

Llamemos $T_{12}$ a IFC inicial seguida de IAL inicial.
Las fases pasan a $(a-1,u+1,d)$.
El valor es
$$
                f(x-1)+f(2-x)=\Delta f(x-1).
$$
Conjuguemos esta operación por IAL terminal para obtener $T_{13}$.
Las fases pasan a $(a-1,u,d+1)$.
El valor es
$$
          g(y)+\Delta f(x+y-1)+g(1-y)
          =\Delta f(x+y-1)+\Delta g(y).
$$
Comparemos ambos órdenes de estas traslaciones.
Tienen el mismo estado final y por tanto el mismo valor.
El orden $T_{12},T_{13}$ da
$$
             \Delta f(x-1)+\Delta f(x+y-2)+\Delta g(y+1).
$$
El orden $T_{13},T_{12}$ da
$$
             \Delta f(x+y-1)+\Delta g(y)+\Delta f(x-2).
$$
Resulta
$$
            \Delta^2 f(x-1)-\Delta^2 f(x+y-1)+\Delta^2 g(y+1)=0 .
$$
Para $y$ fijo sumemos sobre todos los $x$.
Los dos primeros términos se compensan.
Así $\Delta^2 g=0$.
La periodicidad da $\Delta g=0$ y luego $g=g(0)=0$.
Ahora $\Delta^2 f$ es constante y su suma cíclica vale cero.
Así también $\Delta^2 f=0$ y $f=f(0)=0$.
Como $F_{bt}=f+g$, todas las parejas tienen valor cero.

## 4. Ajustes en el orden $b,p,t$

Volvamos al módulo $c$.
El argumento de DMPX, §3, para el orden $p,p,t$ vale aquí.
El ancho izquierdo $b$ no interviene en la condición de contacto.
La pareja terminal permite intercambiar sus dos fases.
En la pareja inicial basta $h\ge\bar r$ para cada monto $r$.
Los rodeos de DMPX usan solamente esas dos propiedades.
Por tanto podemos permutar fases y enviar una unidad entre cualesquiera dos posiciones.
Todos los intercambios tienen valor cero por el §3.
Esto prueba CDFX1. $\square$

## 5. Control auxiliar

El [programa](cociente_fases.py) verifica los levantamientos y las identidades de las traslaciones.
El [registro](cociente_fases.log) se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B cociente_fases.py | diff - cociente_fases.log
~~~
