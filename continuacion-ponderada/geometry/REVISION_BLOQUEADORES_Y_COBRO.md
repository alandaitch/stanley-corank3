# Revisión de la proyección y del cobro descendente

## Las dos desigualdades de incidencia

Fijemos dos rectas testigo con dos dobles cada una.
Sus pares de dobles deben ser distintos.
Comparten exactamente un doble; ningún unitario pertenece a ambas.
Sus conjuntos unitarios son $A,B$, de tamaños $g,h$.
Los otros $Y$ unitarios quedan fuera de esas rectas.

Cada pareja $a\in A,b\in B$ determina una recta pura.
Ningún doble puede pertenecer a ella, por unicidad de la recta entre puntos.
Todas esas $gh$ rectas son distintas.
Llamemos extras a las puras restantes.
Cada extra toca $A$ en hasta un punto.
Sea limpia una ancla $a\in A$ sin extras incidentes.
Su único bloqueador es la recta entre $a$ y el doble exclusivo de $B$.
Contiene $u-1$ unitarios exteriores si tiene $u$ unitarios.
El bloqueador tiene masa hasta $J+2$, pues difiere de las dos testigo.
Por tanto $u-1\le J-1$.

Para un ancla limpia, cualquier exterior fuera del bloqueador recibe una imagen en $B$.
Es el punto de $B$ situado sobre su recta con el ancla.
Para dos anclas limpias, las imágenes simultáneas son distintas.
La igualdad obligaría a que ambas anclas compartieran una recta con ese punto.
Además, el par ordenado de imágenes determina el exterior.
Es la intersección de las dos rectas correspondientes.
Así, hasta $h(h-1)$ exteriores tienen dos imágenes simultáneas.

Pongamos $G=Y-h(h-1)>0$.
Dos anclas limpias perderían conjuntamente hasta la suma de sus tamaños de bloqueador.
Aquí el tamaño descuenta la propia ancla.
Si ambos tamaños valen hasta $\lfloor(G-1)/2\rfloor$, la suma resulta menor que $G$.
Entonces hay a lo sumo una ancla limpia con bloqueador pequeño.
Toda ancla pequeña adicional requiere su propia extra.

Ahora llamemos pequeño al tamaño que cumple $u-1\le G-1-(J-1)$.
Un ancla limpia pequeña impide que cualquier otra sea limpia.
Se necesitarían al menos $g-1$ extras en total.
Por tanto, la primera desigualdad admite una ancla limpia excepcional.
La segunda admite una solamente cuando $e-gh\ge g-1$.
El conteo usa todas las extras incidentes en $A$, incluyendo cualquier testigo puro reservado.
La implementación suma ese testigo por separado, cuando corresponde.
Las mismas conclusiones valen intercambiando $A$ y $B$.

El [verificador geométrico](rev_bloqueadores_y_proyecciones.py) recortó planos sobre tres cuerpos primos.
Comprobó 621 desigualdades. Alcanzó igualdad en 76.
Reconstruyó 78 tablas completas con variables enteras derivadas de rectas y grados reales.
Cumplieron las 7.292 filas exactas, incluidos los bloqueadores. [Registro](rev_bloqueadores_y_proyecciones.log)

## La proyección del histograma

Cada recta no reservada registra sus cantidades por celdas.
Un testigo intersecta esa recta en hasta un punto.
Por eso la máscara excluye dos elecciones sobre el mismo testigo.
Las parejas ya cubiertas por testigos aportan cero; todas las otras aportan una.
Las variables auxiliares contabilizan $\sum_{x\in C}\binom{d_x}{2}$ en cada celda.
Aquí $d_x$ es el grado puro real de $x$.
Las tangentes inferiores siguen de la convexidad discreta del número triangular.

En la coordenada $i$, cada tipo de masa $w$ aporta $(w-i-1)^+$.
La segunda diferencia en $i=m-2$ recupera exactamente el indicador $w=m$.
Se restauran todos los testigos salvo el principal al cerrar cada proyección.
La cota dual usa cualquier multiplicador no negativo, redondeado con denominador 4096.
Toda discrepancia positiva por variable se paga con su cota superior.
Como los productos posteriores son enteros, el cálculo flotante sólo propone multiplicadores.

## Cobro por niveles descendentes

Fijado el histograma, sus demandas $R_i$ son conocidas.
Una ronda abierta conserva las ofertas y las capacidades de su inicio.
Su nivel más profundo puede consumir la oferta o terminar con un resto menor.
En el primer caso, todos los niveles anteriores deben pagar sus ofertas.
El algoritmo acumula esos pagos; una sobrecarga posterior invalida la rama.
En el segundo caso queda fijada una reserva positiva exacta.
Se pospone su asiento hasta conocer el último nivel regular.
Las reservas pendientes provienen todas de la misma ronda abierta.
El algoritmo las asienta entonces en orden creciente de nivel.
Para cada reserva toma la menor capacidad suficiente.
El primer nivel siempre necesita dos asientos.

Por inducción descendente, cada paso conserva el tablero real tras cada ronda cerrada.
Los niveles terminados con resto cero se suprimen antes de abrir otra ronda.
Un cero interno en una ronda abierta invalida ese intento.
En nivel uno aislado bastan parejas sucesivas de las mayores capacidades disponibles.
La última pareja sólo necesita pagar el saldo restante, posiblemente inferior a su oferta.
Así, cualquier aceptación certifica rondas legales y todos los pagos requeridos.

El [verificador cronológico](rev_cobro_invertido.cpp) reconstruye esas rondas con listas de alturas.
Comparó 1.500.000 histogramas con la implementación descendente.
Incluye 152.619 rechazos concordantes y 1.347.381 aceptaciones concordantes. [Registro](rev_cobro_invertido.log)

El [contador de proyecciones](rev_cajas_proyectadas.cpp) usa los seis intervalos por masa.
Transporta los totales de rectas y el primer momento entre niveles.
Contó 49.734.598 histogramas en siete cajas y 8.143.269.299 en otras 47.
Probó cronológicamente muestras de 99.473 y 4.071.660 histogramas.
Todas las muestras admitieron el cobro.
[Primer registro](rev_proyeccion_diez_alta.log) · [Segundo registro](rev_proyeccion_diez_baja.log)
