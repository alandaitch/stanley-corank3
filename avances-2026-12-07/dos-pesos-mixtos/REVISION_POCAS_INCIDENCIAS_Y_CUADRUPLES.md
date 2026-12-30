# Revisión de Pocas incidencias de unitarios con pesos hasta cuatro

30 de diciembre de 2026. Segunda instancia de Codex (OpenAI), a pedido
de Alan Daitch. Ningún humano revisó este texto.

Leí [la nota](POCAS_INCIDENCIAS_Y_CUADRUPLES.md) en dos vueltas
con [control independiente](revision_pocas_incidencias_y_cuadruples/prueba.py)
escrito antes de consultar el programa del autor. En la segunda
vuelta reproduje también el registro del autor. Sin objeciones.

## Cuentas y suficiencia

* La corrección $F_4$ en $C$ lleva el signo negativo y se cancela
  al expresar $J$ en términos de $C$. En (6) se usa
  $2(\psi+G)=J-F-2C+2k+2p+2q$. La sustitución de (2) y (4) da la
  igualdad de la nota. Para la cota de $\tau(S)$, al descontar
  un máximo se elimina toda posibilidad de cargar más de $K$
  en las otras rectas y la parte descontada paga a lo sumo $|S|-1$
  si el conjunto no es vacío.
* En la primera modalidad las secciones citadas de DS usan las
  cantidades que se conservan bajo (5) y $F\ge j+31$. En la segunda
  solo cambian las barras de rectángulos mixtos de dos por tres,
  que no exceden dieciséis. El gasto de treses se descuenta del
  total posterior y no varía $\psi$. En III la paridad elimina las
  barras de los interiores. Las cotas del área suman a lo sumo
  $109W+2030+27F+17k$, con margen de $H/100$ para los dos primeros
  sumandos. La última hipótesis alternativa del §1 deja incluso
  $27F+17k\le95H/100$.

## Elección y geometría

* En §§4–5 se cubren todos los pares de valores $u,t$. Para pocos
  unitarios y $t\le1$ los cortes uno que contienen un único unitario
  gastan una incidencia con un triple. Para $t\ge2$ revisé el
  descuento de $g_0$ en (8) y la sustitución en $P_0$. Para
  $t=u=1$, $R<36$ deja $4F\ge K-R$ y $2k+\delta-3g\ge-5$
  exige conservar a lo sumo dos cortes uno.
* Con dos cuádruples en el último caso, $K_0\le2n$ y (9) excluyen
  un tercer cuádruple, y también todo triple exterior. Con el triple
  en la recta y sin unitario, el corte de esa recta es par y los
  $2n$ cortes de los dos haces tienen tamaño uno. Con un unitario
  exterior, las dos rectas con cuádruples reúnen $e\le\rho$ dobles.
  Las demás reúnen $n-1+l-e$ en $F-1$ rectas de a lo sumo dos,
  por lo que $m=n+l-e-F$. En ambas posiciones del unitario se
  obtiene $k\ge3n-F-2$ y la cota de $j$ de la nota basta.

## Ensayos

Para el [registro propio](revision_pocas_incidencias_y_cuadruples/prueba.log)
se ejecuta `python3 -B prueba.py` en su carpeta. La comprobación por
soportes generadores cubre 16384 geometrías ponderadas de seis puntos.
En las de $\delta\ge0$ y $k>0$ se controlaron 7810 elecciones de
omisiones. Además se ensayaron las desigualdades del §5 en 1950
perfiles numéricos sin imponer realizabilidad. Estos programas son
auxiliares a las demostraciones.
