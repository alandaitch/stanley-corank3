# Intentos y caminos descartados

Fecha: 29 de noviembre de 2026. Carpeta: `avances-2026-11-29/colas/`.
`DG` abrevia `avances-2026-11-28/dprima-grueso/RESULTADO.md`. `REV` abrevia `revision/continuacion/dprima-grueso-2/INFORME.md`.
Los programas `explora*.py` guardan cada exploración. No son controles.

## Primera etapa: intento de probar las conjeturas

| Intento | Qué pasó |
|---|---|
| Reproducir la evidencia de 10.2 y medir holguras (`explora1.py`, `explora7.py`, `explora9.py`). | La holgura cero aparece sólo con $u_0=1$ y término $C$. Son subconjuntos de $\mathrm{PG}(2,7)$ con 27 o 28 puntos. |
| Leer los casos justos. | La cola es positiva hasta la fila libre más larga. Arriba alterna $1,0,1,0$ y $\min(r_j,r_{j-1})$ vale cero. De ahí salió el Teorema A. |
| Probar $N_1\ge\min(\lfloor x/2\rfloor,b_{\mathrm{ext}})$ con la cuenta de área. | La cuenta da $g\approx\sqrt{2(b-W)}$ para la fila libre más larga. Haría falta $b_{\mathrm{ext}}\lesssim\sqrt{2b}$ en el régimen denso. Eso es falso. |
| Buscar espacios densos con muchas rectas exteriores (`explora11.py`). | $\mathrm{PG}(2,11)$ menos cinco rectas refuta 10.2 con $u_0=1$. Lo hallé antes del aviso de la revisión. |
| Cambiar $b_{\mathrm{ext}}$ por $b^2_{\mathrm{ext}}$ (`explora12.py`). | También es falso: plano de orden 5 más un punto. Las rectas exteriores forman una estrella. |
| Cambiar $b_{\mathrm{ext}}$ por el mayor emparejamiento de rectas exteriores de dos puntos. | Es lo que pide el Teorema 9.1 con $u_0=1$. Falla en la red de 11 clases de $\mathrm{AG}(2,11)$. |
| Perfiles de diseños resolubles con grupos de tamaño dos (`perfil_rgdd.py`). | Con bloques de cuatro y $x=32$, D′ da $N_1=15<16$. No construí el diseño. Las redes dan el mismo fenómeno con geometría explícita. |
| Probar 10.9 por conteo de cadenas y coincidencias. | La pérdida es $T_<$ más el costo de cada unidad del medio. El costo crece con los pasos de un solo perdedor. |
| Versión numérica de 10.9 con (1) y (2) (`explora4.py`). | Falsa: $K=12$, $x=4$, rectas $5,4^7$. No es geométrica. |
| Versión numérica con $b\ge(K-1)(J+1)+1$ (`explora5.py`, `explora6.py`, `num_azar.py`). | Sin fallas hasta área 110. Falla con área mayor: $K=21$, $x=27$, rectas $21,5,4^{12},3^{11}$. Ese perfil tiene la forma «dos rectas largas más pocos puntos». De ahí salió el contraejemplo geométrico. |
| Achicar el contraejemplo a 10.9 (`busca_109.py`). | En la familia «dos rectas largas más $z$ puntos» el mínimo es 24 puntos. No busqué otras familias. |

## Segunda etapa: la cota correcta

| Intento | Qué pasó |
|---|---|
| Cota $W\le\lfloor x/2\rfloor+\binom J2$. | La cuenta de cargos da $\binom{J+1}2$ cuando hay $J+1$ reservas. Con datos numéricos la cota chica es falsa. En espacios reales no falló. No hallé la prueba geométrica. |
| Cota $W\le\beta_1$, la cantidad de rectas de tres o más puntos (`explora13.py`). | Falsa: dos casos del catálogo de 10 puntos, con $W=5$ y $\beta_1=4$. |
| Acotar las colas truncadas por piso. | No hizo falta. $r_j\ge\varphi_j$ ya da la suma de las filas libres más largas. La cota superior $\Lambda(u_0)+W$ muestra que no hay más para ganar, salvo el desperdicio. |
| Teorema 10.8 con $u_0\in\{2,3\}$ y reparto voraz. | El redondeo de $\lfloor(2c_j+\varepsilon)/3\rfloor$ pierde hasta $2/3$ por piso. El Lema S evita el residuo malo. Cuesta una unidad de área libre por piso corregido. |
| Caso $u_0=2$ y $E=x$. | Queda un piso malo y la cuenta falla por un tercio. La congruencia módulo tres de la suma lo salva. |
| $u_0=1$. | No hay puntos virtuales. El criterio es $E\le$ largo de la fila libre más larga. Falla en redes densas. Sin resolver. |
| Quitar (H4) del Teorema C (`explora14.py`, `explora15.py`). | Busqué $N$ chicas con $N_{\mathrm{par}}<W^\circ$. No hallé ninguna en 60.712 casos. Conjeturé $N_{\mathrm{par}}\ge W^\circ$. |
| Probar esa conjetura con $a_0=0$ (`explora16.py`). | Es falsa: una recta larga más pocos puntos da $W^\circ=29$ con 9 rectas pares. Pero ahí la pérdida es 2. |
| Conjeturar pérdida $\le\beta_1$, la cantidad de rectas largas (`explora17.py`). | Falsa en la familia de dos rectas largas: pérdida 47 con $\beta_1=30$. |
| Conjeturar pérdida$^\circ\le N_{\mathrm{par}}$ (`explora18.py`, `contra_107.py`). | Falsa: $N$ de masa 100 con 30 rectas pares y pérdida 31. De ahí salió la sección 8.3. |

## Tercera etapa: el orden de los ladrillos

| Intento | Qué pasó |
|---|---|
| Salvar 10.9 con otro orden inicial de ladrillos (`orden.py`, `explora19.py`). | La regla inversa arregla el ejemplo de 24 puntos y toda su familia. |
| Probar que la regla inversa da pérdida $\le x-1$ (`explora20.py`). | Falsa: espacio de 30 puntos con pérdida 20 y $x-1=19$. Un orden no monótono pierde 14. |
| Tomar el mínimo sobre todos los órdenes (`explora21.py`, `contra_109_orden.py`). | Tampoco alcanza: espacio de 76 puntos con pérdida 43 en los seis órdenes. Dos ladrillos permanentes con dos etiquetas comunes bastan. |
| Salvar el criterio 10.7 en la $N$ de masa 100 con la regla inversa (`contra_107.py`). | Funciona: pérdida 16, criterio cumplido, ideal verificado. No sé si siempre hay un orden que sirva. |
| Buscar una regla de orden óptima. | No la hallé. El óptimo depende de qué ladrillos pierden juntos y de cuándo se disuelven. |
| Probar que algún orden cumple siempre el criterio 10.7 (`explora22.py`, `contra_107_orden.py`). | Falso: $N$ de masa 216, una recta larga más $\mathrm{AG}(2,4)$ alargado. Los dos órdenes fallan. |
| Lo mismo con $x-1$ rectas pares. | Sólo perfiles: masa 262, pérdida mínima 76 con 75 rectas pares. No construí el espacio. El cierre llegó antes. |
| Rehacer todos los registros al final (`reproducir.sh`). | Lo detuve por orden de cierre. `control_A_num12_recorte.log` quedó vacío. |

## Hallazgo lateral

El D′ del autor (`avances-2026-11-28/pesos-uno-y-dos/dprima.py`) no es el D′ literal del informe.
Antes de cada ronda baja $p$ mientras el nivel $p$ tiene necesidad cero.
El informe deja ese nivel activo una ronda más. Las ofertas $u_i=f_p+p-i$ cambian si hay un hueco entre $f_p$ y $f_{p-1}$.
`cruce_autor.py` halla 3 diferencias en 3.235 corridas (`cruce_autor.log`). REV no vio diferencias en su muestra.
Los resultados de este informe valen para las dos variantes. Los controles corrieron con ambas.
