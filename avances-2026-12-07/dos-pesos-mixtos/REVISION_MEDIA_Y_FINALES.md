# Revisión de Media y finales

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura de la construcción

Revisé [Media y finales](MEDIA_Y_FINALES.md) con la convención de [Anfitriones en dos extremos](ANFITRIONES_EN_DOS_EXTREMOS.md), abreviado AE. El ancho máximo $A$ se mantiene incluso al permutar los dos primeros centros. El grupo que está en la recta de ambos ya era ordinario en la fila cero y los otros grupos no cambian su carácter de ordinarios. El texto de la segunda lectura incluye esta precisión.

En la fase inicial, la masa restante tras reservar los bloques de centro del lado alto y su reserva es al menos $lU$. En la posición de índice $j$ del lado bajo, al apartar el bloque actual y los posteriores de ese lado, queda masa suficiente para llegar a $(j-1)U$. La regla se detiene al alcanzar $(j-1)U-A+1$ y el último salto mide a lo sumo $A$. Así, al cerrar el sector bajo queda por lo menos $hU+p$ para el alto. La misma resta de los centros aún no colocados a la derecha deja para el final $j$ la cota inferior $jU+p$. El exceso del redondeo en un final no se acumula, pues el bloque que sigue mide a lo sumo $U$ y la nueva meta aumenta en $U$. Los dos sentidos de transición dan un avance del final entre $K$ y $W$. El cambio del aporte es a lo sumo $K$, por lo que el inicio no retrocede. Cuando la fila tiene un solo bloque, la lista de cortes propios es vacía y no interviene en una inclusión desde un ideal no vacío.

En el enlace del §3 usé $p\le\tau_m<p+d$ y $r_m\le K$ para obtener $r_m+\tau_m\le2p$. Esto da la cota inferior de (3) hasta la mitad alta, incluida la igualdad $k=h$. Después de ella se usa el primer inicio bajo no contado en sentido inverso. El caso $m=1$ permite $h=0$. Antes del único centro la cota inferior viene de la reserva, y el extremo total está sobre la media.

## 2. Medias, ventanas y entrada

En el §4, al multiplicar por $m(m-1)$ se obtiene
$$
 m(m-1)z=\max((m-1)(S_m-r_m),\ m(S_{m-1}-r_{m-1}-r_m)).
$$
La diferencia con el primer término es $(S_m-r_m-m\omega)_+$. Por tanto la suma ajustada es cero con ambas elecciones del bloque final. La regla de signos mantiene los dos extremos declarados para las sumas parciales. Al terminar un centro y para $z>U$, el último sumando es a lo sumo $U-z<0$, lo cual reduce el límite hasta $U-b+A=d+A$. Para $z\le U$ se obtiene directamente la misma cota. El bloque final apartado se comprueba en el corte total. En la cota superior de (3) para $k\le m-2$ se puede usar $(m-1)(z-x_m)\le x_m-b$, y después $2(x_m-b)+A<2d+p+A=R$. Con $k=m-1$ basta el corte inmediatamente anterior al apartado.

Al pasar de una lectura a la opuesta, (3) antigua se convierte en un intervalo cuyo extremo superior es $jx$. El bloque nuevo después de $k$ centros empieza a partir de $kx$. Para su final, si $z\ge x$, el extremo en $k+1=m$ recorta el exceso hasta $r_{m-1}$ gracias a (4). Si $z<x$, basta $r_m+x-W\le K+x-b$. La cuenta final usa $b\ge d+A+K+R$, exactamente (1). La zona abierta prohibida no contiene un corte antiguo.

El §6 usa solo la región de AE, §5. Cuando la fila dos es posterior, $D<p+2d$ y basta colocar los dos bloques de centro tras todos los ordinarios, del mayor al menor. El segundo pesa a lo sumo $a'+h_2$ y por lo menos $b$. Esto brinda a la vez las dos condiciones para la región y el control de la media. En una fila dos inicial son las desigualdades de (2) las que sirven. En el §7 el centro libre de una franja se usa como primer centro de la siguiente. Antes de incorporarlo su palabra ya cubre la proyección anterior y mantiene la reserva para el próximo paso, que no puede contener un centro adicional. Por ello el paso se realiza una sola vez.

## 3. Controles y segunda vuelta

Escribí [prueba.py](revision_media_y_finales/prueba.py) antes de consultar el programa del autor. El [registro](revision_media_y_finales/prueba.log) se reproduce desde su carpeta con

~~~sh
python3 -B prueba.py
~~~

Se prueban 3660 sistemas de tres centros y otros 2100 mayores. Se incluyen valores $A<K$, reservas finales, 317 filas sin cortes y masas elegidas a una unidad de la transición entre fases o exactamente sobre ella. Los aportes en distintas filas se prueban como datos numéricos de la construcción. No se afirma su realización simultánea en una geometría.

El programa usa solo enteros. Prueba las dos entradas para cada sistema y comprueba 542 942 cortes respecto de la media, 195 684 zonas entre lecturas, 1 128 008 ventanas y 476 518 puntos de la frontera del §6. En la comprobación de las ventanas invierte las filas impares para volver al orden físico y busca por bisección el primer corte nuevo que no quede antes del viejo.

Después releí la nota actualizada, comparé con las fracciones exactas del control del autor y reproduje el registro original sin diferencias. No quedan objeciones pendientes. Esta revisión no repite los cómputos de Tres colas.
