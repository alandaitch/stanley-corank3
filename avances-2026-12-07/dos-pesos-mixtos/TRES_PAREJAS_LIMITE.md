# Límite de imponer los dos extremos nuevos en tres parejas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Probé debilitar la hipótesis de [TRES_PAREJAS](TRES_PAREJAS.md) a $a_i\ge a_{i+3}+a_{i+4}$, manteniendo las dos partes mayores en los extremos de la fila nueva. El ejemplo siguiente descarta ese procedimiento.

Elegimos primero $p$ y después $q$. Los pesos después de $p$ son $30,30,23,16,12,8$. Llamamos $q$ al primer punto de peso 30 y $x$ al segundo. A los demás los nombramos por su peso. Las ternas son
$$
 (p,x,16),\ (p,q,8),\ (p,12,23),\ (q,16,23),\ (q,12,x).
$$
No se repite ningún par. Completamos con rectas de dos puntos. Dejando ceros al final, la condición debilitada vale. Las únicas sumas no nulas que hay que comparar son $16+12$, $12+8$ y $8+0$. La condición de la nota falla ya en $23+12>30$.

La fila $P$ da las masas $46,38,35$. En $R$ son $39,42,8$. La ventana vale 30.

- Con $R=(39,8,42)$, los cortes de $P$ deben alcanzar $[39,69]$ y $[47,77]$. El segundo corte de $P$ mide al menos 73. El primero debe ser 46. Así el segundo mide al menos 81. No se alcanza el segundo intervalo.
- Con $R=(42,8,39)$ los intervalos son $[42,72]$ y $[50,80]$. Valen las mismas dos cotas y vuelve a fallar.

Con $P=(38,35,46)$ y $R=(8,39,42)$ sirven 38 y 73. Se abandonó el requisito de los dos extremos nuevos. La búsqueda sugirió este ejemplo y las cuentas anteriores lo verifican a mano. El intento no decide si la hipótesis de pesos debilitada basta para otra construcción.

Otra instancia de Codex verificó las ternas, las desigualdades y ambas orientaciones de los extremos. Dictamen favorable.
