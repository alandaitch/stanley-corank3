# Revisión de Centros cerca de múltiplos de un peso común

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente en papel, sin consultar programas ni registros. No hay prueba general.

## Ronda 1. Hipótesis y reducción

Dictamen favorable para [Centros cerca de múltiplos de un peso común](MULTIPLOS_APROXIMADOS.md) en la versión con $U\ge100M^2(4E+12K)$. Comprobé además la mejora lineal del final.

La masa $K$ es positiva y acota la contribución inferior de cada bloque. La separación $L-\sigma>1$ da longitudes enteras inequívocas y no decrecientes, aunque haya pesos iguales. Todo bloque de longitud menor que $c$ mide a lo sumo $(c-1)L+\sigma+1<W$. Un bloque de longitud $c$ mide a lo sumo $W+1$ por el orden de los pesos y puede ser problemático solo si recibe aporte de la base. Por ausencia de tres centros colineales, el grupo correspondiente al centro incorporado era ordinario en la fila anterior. La misma propiedad garantiza que la reserva para el paso siguiente no se ha agregado ya a otro centro. Ninguna de estas afirmaciones usa el peso del último centro. Para un único centro basta la entrada postulada.

La reflexión de ambas listas sustituye el avance por $W$ menos el avance. La zona de un bloque en la nueva lectura se comprueba entonces sobre todos los cortes de la lectura antigua reflejada, sin suponer que se alcanza todo índice auxiliar. El corte total antiguo se sirve del total nuevo. Si hay intervalos simétricos, se tiene $c(U-F)\le cU-F$ y $c(U-F)+(M+1)F\ge cU+F$ para $1\le c\le M$.

## Ronda 2. Primeras filas y enlace

El cambio de promedio multiplicado por $C_m$ es exactamente $W-c\mu_{m-1}$. Sus valores absolutos se acotan por $M\sigma$ incluso cuando cambia su signo. En el sector alto de una fila las letras desde el borde son las de índices $m-1,m-3,\ldots$ y en el bajo las de índices $m,m-2,\ldots$. Emparejándolas en ese orden se obtiene $H\le C_m/2$.

La separación de objetivos menos la masa del bloque ya colocado es al menos $c_i d-\sigma-1>0$. Por ello la necesidad acumulada de ordinarios no decrece en cada sector. La suma de los dos últimos objetivos más los dos últimos bloques tiene exceso sobre $C_m(\mu_m+d)$ a lo sumo $A+2(\sigma+1)\le p$. La reserva alta se integra en el primer relleno y los demás bloques ordinarios son de masa a lo sumo uno. Si $m=1$, basta que la reserva esté en el extremo libre. En todo primer bloque bajo la zona es exactamente la del grupo reservado en el mismo extremo de la fila anterior si existe.

De bajo a alto el desplazamiento no es menor que $A-M\sigma-2>0$ ni mayor que $A+M\sigma+2<L-1$. De alto a bajo la única posición de interés tiene longitud propia $c$ y se precede de $c$ unidades más. La diferencia mínima es al menos $cL+cd-A-M\sigma-2>0$. La máxima menos $cL$ no supera $M(d+2\sigma)-A+2\le-1$. La zona entera cabe en el correspondiente bloque antiguo.

En el enlace, la primera fila no inicial da $\tau<p+c_{m+1}d\le8Md$. Para $0<k\le H$ el error inferior respecto de $A+ku$ al terminar el último bloque es a lo sumo $M(d+\sigma)+2$. El margen $A-M(d+\sigma)-2$ es mayor o igual que $1+4Md$ ya para $M=1,d=12$. Cubre $r_m+k(\tau-r_m)/C$. Para $k=0$ la reserva da directamente el lado inferior. Con $k<H$ el inicio siguiente da el lado superior. Con $k\ge H$, mirando desde abajo, si $l>0$ el último bloque proporciona la cota superior del error porque $M(d+\sigma)+2+\tau<30Md$. Con $l=0$ alcanza el total. Para $k>H$ el inicio bajo siguiente cubre la desigualdad inferior restante. Esto incluye $H=0$ y todos los cortes de ordinarios entre los sectores con $k=H$.

## Ronda 3. Filas finales y mejora de la constante

El extremo de la primera fila posterior si $m=1$ coincide con la reserva de la fila cero y su error de corte está acotado por $D<8Md$. Para $m\ge2$ la identidad $S_m-r_m-(W+r_{m-1})=C'x_{m-1}-r_m$ comprueba el ajuste de la media con dos reservas. Sin reserva final se usa directamente $S_m-r_m=Cx_m$. La ordenación por signos aplica a bloques reales centrados de suma cero. Si se termina un signo, los restantes vuelven monótonamente a cero.

Se tiene $D/C\le8Md$ y $D/C'\le9Md$ incluso con $C'=1,c=M$. Por tanto las cotas del borrador son válidas. Hay una mejora. Si $\lambda=x_m$, todo bloque centrado con longitud $c_i$ verifica
$$
 c_i(\lambda-L)\le M\sigma+c_i D/C\le M\sigma+Md+p\le9Md.
$$
Si $\lambda>x_m$, todo bloque que todavía se debe ordenar tiene $c_i\le C'$ porque ya se apartó el último. Por ello
$$
 c_i(\lambda-L)\le M\sigma+c_i D/C'
 \le M\sigma+Md+cd+p\le10Md.
$$
La cota positiva sigue siendo $\sigma+1$, así que el error por la regla de ordenación no excede $11Md$. Cuando se aparta el último,
$$
 C'(\lambda-x_m)=cx_m-W-r_{m-1}
 \le c\sigma+cD/C\le M\sigma+Md+p\le9Md.
$$
Los cortes hasta ese bloque tienen $k\le C'$, y el total tiene error cero. Así basta $R=30Md$ en (4).

Para (5) cualquier inicio con zona tiene $k\le C-c=C'$, aunque el bloque que entra no se haya apartado. Esto asegura $r_m+k\lambda\ge kx_{m-1}$. Por el otro lado, $C(x_m-x_{m-1})=W+r_{m-1}-r_m-cx_{m-1}\le\sigma+1$. Se obtiene un exceso máximo $1+11Md+\sigma+1<R$ tanto con reserva como sin ella. Si el inicio es cero, se tiene $k=0$ y (5) es automática. Al reflejar la lectura, la separación mínima de un índice viejo mayor que $k$ respecto del inicio es $L-2R>1$. Para los índices viejos menores o iguales sirve la desigualdad opuesta. No se exige que exista un corte viejo de longitud $k+1$.

Todas las verificaciones anteriores funcionan con $U\ge100M(4E+12K)$ y $R=30Md$. Comunicada esta mejora al autor.
