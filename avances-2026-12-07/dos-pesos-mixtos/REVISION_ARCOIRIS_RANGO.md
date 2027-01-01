# Revisión independiente del caso arcoíris con clase mayor de rango tres

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a [ARCOIRIS_RANGO](ARCOIRIS_RANGO.md). Revisé la reducción a desigualdades y rehice el cálculo entero. La conclusión mantiene las hipótesis sobre las rectas mixtas y el rango de la clase mayor.

## 1. Reducción

En la hipótesis de fallo, [ARCOIRIS_TAMANOS](ARCOIRIS_TAMANOS.md) permite imponer $s\ge3$, $w>2v$ y $d<15s^2$. Las dos clases inferiores tienen rango tres. El primer piso libre en la menor serviría por el lema de esa nota. En la mayor serviría por [GIRO_EXTERIORES](GIRO_EXTERIORES.md). Por eso podemos usar las cotas de [ARCOIRIS_UMBRAL](ARCOIRIS_UMBRAL.md) en ambas clases.

La resta $B-J(J+1)\ge K$ usa el mínimo de $(K-1-J)(J+1)+1$ en los dos extremos de $0\le J\le K-2$. Aplicándola a la primera cota de (2) se obtiene $B<3x-2K-3$. El cociente $K^2(x-K)/(x-1)$ es cóncavo en $x>1$. En $2K$ supera $K^2/2$. En $K(K-2)/3$ la pérdida respecto de $K^2$ es $3K^2(K-1)/(K^2-2K-3)$, que no supera $4K$ para $K\ge8$. Esto prueba la segunda cota de (3), también para $K=8$ donde coinciden los extremos.

En la comparación de los pesos extremos, $v/u>s-1$ y $w/v>2$ dan $1+2\lfloor w/u\rfloor\ge4s-3$. Al fallar [TABLERO_DOS](TABLERO_DOS.md) resulta $K_w\ge4s-1$. La función $h-4/h$ crece para $h>0$. En $h=4s-2$ ya supera $4s-3$. Así sale la cota (4) de $d$. Para $s=3$ y $K_w=11$, las cotas inferiores de Cauchy en $n=34,35$ son $2783/33$ y $2904/34$, mayores que $77$ y $80$ respectivamente. Con $n\ge36$ queda $d\ge32$. Para $K_w\ge12$ basta $d>3(11-4/11)$.

En la clase inferior $R_s<d-K$ por GIRO_EXTERIORES aplicado a $u,v$. Verifiqué ambas cuentas de pares de (5). La primera implica $d-1<3s(s+1)+K+s$ al usar $B<3d$. De (3) se tiene $K<1+\sqrt{3d+1}<2+\sqrt{3d}$. La contradicción para $s\ge7$ sale de $7s^2/3-16s+3$, que es positiva en siete y creciente desde allí.

## 2. Comprobación finita

Para $3\le s\le6$ el coste del primer prefijo se puede acotar por $q(K-2)-\binom q2$ con $q=\min(s,K-2)$. El límite sobre $s$ proviene del descenso estricto de las demandas positivas y de $R_s\le k-1$. Al sumar $d-1$ y $\lfloor(k-1)/2\rfloor$ y pasar de una desigualdad estricta al límite entero se obtiene el segundo término de $B_*$.

Recalculé la tabla con racionales exactos. Para cada $s$ recorrí $d$ desde $15s^2-1$ hacia abajo y $K$ desde $\lfloor d/2\rfloor$ hasta dos. Comparé el máximo
$$
 \max\left(
 \frac{K^2(d-K)}{d-1},
 \frac{d(d-1)-K(K-1)-(K+s)(d-K-1)}{s(s+1)},
 \frac{K(d-K)-d+K+1}{s}
 \right)
$$
con el mínimo de $3d-2K-4$ y
$$
 d-2+\lfloor(d-K-1)/2\rfloor+\sum_{i=0}^{q-1}(K-2-i).
$$
El primer valor de $d$ que admite algún $K$ y la lista de todos los $K$ en ese máximo fueron los siguientes.

| $s$ | $d$ | $K$ |
|---:|---:|---:|
| 3 | 31 | 8 |
| 4 | 51 | 10 |
| 5 | 74 | 12, 13 |
| 6 | 104 | 15 |

Los cuatro máximos son menores que $32,57,97,148$, los mínimos exigidos. Esta comprobación es de cotas aritméticas. La reducción anterior justifica por qué basta.
