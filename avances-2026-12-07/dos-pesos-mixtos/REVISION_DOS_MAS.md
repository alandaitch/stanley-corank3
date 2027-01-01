# Revisión del caso de dos unidades más

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. No hay prueba general.
Ningún humano revisó este texto.

Revisé [DMAS1 y DMAS2](DOS_MAS.md) en dos vueltas.
Adapté mi propio programa de la revisión de PTFX1.
No consulté el código ni los registros del autor.

## Primera vuelta

- En el orden $b,p,t$, la cima relativa de la segunda columna
  es $c+\bar v$ para $\bar v\ge2$.
  Solo para $\bar v=1$ hay que usar $2c+1$.
  Tras IFC se comprueban los montos $-r$ y $2-r$ en el mismo estado.
  Los extremos requieren $r$ y $r-2$.
  Así obtuve la tabla del §2.
- El valor de $P$ es $f(r)+f(2-r)$.
  El paso $Q_l$ cambia $r$ en $l$ e $y$ en $2l$.
  La diferencia entre ambos órdenes es
  $\Delta f(r)-\Delta f(r+l)-\Delta K_l(y)$.
  Esto verifica (2), incluida la orientación.
- Para $d<k$, comprobé los enlaces con $e=d+1,d+2$.
  Cuando $k-d=2$, puede intervenir $e=k$.
  La otra elección $e=d$ deja únicamente la intersección del §3.
  Si $(c,k)=(4,3)$, invertir $Q_3$ da $K_1(y)=g(y+1)-g(y)$.
  En $r=1,e=2$ resulta $2f(1)=2g(1)$.
  Los extremos $b=p,t$ agotan las posibilidades y fuerzan la anulación.
  El promedio por traslaciones de paso $d$ conserva la imparidad.
- Para $k=d<c$ comprobé los tres renglones de contactos del §4.
  Aun con $k=3$, el índice cuatro conecta los índices dos y tres.
  Con $c=2k$, $J_f(2)=-J_f(k)$ anula el valor común.
  Con $c\ge3k$, los tres circuitos suman cero.
  Las desigualdades fuerzan $T(f)=T(g)=0$.
  Entonces $L_v(0)=0$ y $L_v$ se anula desde $k$ hasta $c-2k$.
  Para $c\ge4k$, esto determina ambas progresiones.
- Encontré un salto para $c=3k$ con $k$ par.
  La reflexión lleva $2k+1$ a $-1$, fuera del intervalo de las progresiones.
  Por ejemplo, sean $c=12$, $k=4$ y $v$ impar.
  Tome $v(1)=v(3)=-1$ y $v(0)=v(2)=v(4)=v(5)=v(6)=0$.
  Entonces $L_v(0)=L_v(2)=L_v(4)=0$ y $L_v(1)=L_v(3)=L_v(5)=1$.
  Sin embargo $L_v(9)=-2$.
  Este ejemplo solo refuta la inferencia desde las progresiones y la reflexión.
  Comuniqué el salto y una reparación.
- En el cociente, para $1<d<c$, se cumple $d+1<c$ y $d+1-k\le1$.
  El monto $d+1$ permite realizar la clase uno.
  Un circuito repetido visita dos veces un mismo levantamiento por finitud.
  El circuito inverso proyectado da la desigualdad contraria por imparidad.
  Verifiqué el signo de $\Delta^2g(y+2)$ en el conmutador.
  La suma sobre $x$ lo anula.
  La imparidad resuelve también el caso de dos órbitas.
- En DMAS2, dos posiciones tienen la misma paridad si $d$ es par.
  Pueden igualarse en el cociente compensando en la tercera posición.
  El camino posterior determina previamente el decremento de la primera fase.
  Al igualar las clases iniciales, IAL de monto $d$ ajusta ese levantamiento.
  El ajuste terminal completa las tres fases.
  Revisé aparte los casos $d=1$, $d=c$, $k=2$ y $c=2$.

## Segunda vuelta

Revisé la reparación para $c=3k$ y $k$ par.
El índice adicional $J_g(1)=0$ da $L_g(-1)=L_g(1)$.
Por reflexión y telescopaje se anula la progresión impar de $L_g$.
Cuando $b=t$, basta $f=-g$.

Para $b<t$ sirven los dos órdenes $b,p,t$ y $p,b,t$.
En ambos, el ancho intermedio es a lo sumo $c+k-1$.
Así funcionan los contactos con $x=k-1$, $y=k$ y $z=k+1$.
El valor $T(g)$ se anula por $g(k)=L_g(k-1)=0$.
Las desigualdades restantes dan $T(f)\le0$ y $-2T(f)\le0$.
Entonces $L_f(k-1)=-T(f)=0$.
La reflexión y la suma por clases completan el período.
No encontré objeciones pendientes a DMAS1 ni a DMAS2.
Estos lemas no prueban por sí solos la hipótesis del cono de AETE1.

## Control auxiliar independiente

El [programa](revision_dos_mas/revision.py) hace tres comprobaciones finitas.
Ninguna interviene en las pruebas a mano.

1. Para DMAS1 recorre $2\le c\le24$ y $3\le k\le c+2$.
   Resta la tercera fase a las tres.
   Examina los intercambios reversibles del orden $b,p,t$.
   Registra sus valores en coordenadas formales de las dos funciones impares.
   Cada arco compara dos caminos desde el mismo origen hasta su destino.
   El circuito correspondiente puede trasladar las tres fases por una constante.
   Repetido $c$ veces, recupera las fases y conserva todos los contactos.
   Por reversibilidad, el valor del circuito original es cero.
   La eliminación entera calcula el rango de estas ecuaciones.
   En 299 sistemas hubo 309 376 arcos y rango total 4443 sobre 4444 incógnitas.
   Solo faltó una ecuación en $(c,t)=(4,7)$.
   Tanto $f=0$ como $f+g=0$ completaron ese rango por separado.
2. Para $c=3k$ comprueba el circuito agregado con $k$ par entre cuatro y cien.
   Recorre los anchos intermedios desde $c+2$ hasta $4k-1$.
   Verifica los contactos contando intervalos de longitud $c$.
   Comprueba montos y cierre en 2450 circuitos.
3. Para DMAS2 recorre $2\le c\le16$ y $2\le k\le c+1$.
   Conserva las tres fases y todos los intercambios permitidos no triviales.
   Agrupa por suma y, cuando corresponde, por cantidad de fases impares.
   Desde un representante recorre el grafo original y el grafo inverso.
   Ambos recorridos producen exactamente el grupo previsto.
   Los 135 sistemas sumaron 243 847 estados, 849 454 arcos y 1903 clases.

Reproduzca el [registro](revision_dos_mas/revision.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_dos_mas
python3 -B revision.py | diff - revision.log
~~~
