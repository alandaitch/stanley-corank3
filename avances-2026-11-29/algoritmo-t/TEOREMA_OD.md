# Algoritmo D original en tableros perforados: Teorema OD y cierre de planos, $TD(r_0+1,g)$ y $\mathrm{AG}(2,q)\setminus\ell$

Fecha: 30 de noviembre de 2026. Revisión: sólo IA y cómputo. Falta revisión humana.
Carpeta: `avances-2026-11-29/algoritmo-t/`.
`RY` abrevia `avances-2026-11-29/rayos/RESULTADO.md`. `C27` abrevia `continuacion-2026-11-27/informe.md`.
`BIC` abrevia `avances-2026-11-29/bicolor/RESULTADO.md`. `DC` abrevia `avances-2026-11-29/dos-capas/RESULTADO.md`.

---

## 0. Estados

| Enunciado | Estado |
|---|---|
| **Lema OD-1** (cota de filas para D original en tableros perforados, sin y con ronda 1) | **Probado sin computadora.** Control: 22.336 tableros numéricos al azar (2.459 en el borde), 0 falsos positivos. |
| **Lema OD-2** (garantía de diferencias y salidas para D original sin computadora) | **Probado sin computadora.** |
| **Teorema OD** (terminación certificada de D original con cadenas válidas `(C1)+(C2)`) | **Probado sin computadora.** |
| **Corolario OD-PG**: Teorema H para todo plano proyectivo $\mathrm{PG}(2,q)$ ($q\ge2$) por D original solo (sin pegado transversal) | **Probado sin computadora.** Refuta la barrera de $1{,}5\,q^2$ del esquema `D'` (`RESULTADO.md` §5): D original cobra $\frac12 q^2 + O(q^{3/2}) < q^2$. |
| **Corolario OD-TD**: Pesos $\{1,2\}$ con $u_0=1$ para todo diseño transversal $TD(r_0+1,g)$ ($g\ge r_0+1\ge3$), incluida toda la familia $\mathrm{AG}(2,q)\setminus\ell$ (testigo de (F3)) y $\mathrm{AG}(2,q)$ menos $k$ rectas por $u$ | **Probado sin computadora** (condicional en `Teorema P''` de `MA` 10.3; **no** usa el Lema U0 de `BIC`). Control: 435/435 diseños y PVE verificadas en $\mathrm{AG}(2,5)\setminus\ell$ y $\mathrm{AG}(2,7)\setminus\ell$. |
| Cobertura de Teorema OD en Teorema H: catálogo completo $m=4,\dots,10$ (56.484 pares no triviales, 934 perfiles) | **Probado con verificación exacta** (`control_teorema_od.py`, `control_teorema_od.log`): 934/934 (100 %). `(B'')` cubría 501/579 en $m=10$. |
| Cobertura de Teorema OD en los 284 pares duros de `pared` (`caza_union_*_fuera.json`) y la familia `hueco_td` (incluido 758 puntos) | **Probado con verificación exacta**: 284/284 (margen mínimo $+16$ en filas, $+35$ en descenso) y 8/8 de `hueco_td` (758 pts: margen $+798$). `(B'')` cubría 220/284. |
| Cobertura de Teorema OD en `BIC` con $u_0=1$ (1.048 casos en `corridas_*.pkl`) | **Probado con verificación exacta**: 1.048/1.048 (100 %, incluso sin simular ronda 1). |
| Frontera del criterio OD: matroide lineal $\mathrm{AG}(2,q)+u$ en dos rectas paralelas ($q\ge7$, agujeros $\{1,\dots,q-1\}$) | **Probado sin computadora** (construcción explícita). Refuta tanto el criterio `U1` como `(OD-r1)` en $q\ge7$; D original igualmente termina allí con $W\le 0{,}45\,e$. |
| Teorema H general y $u_0=1$ general sin hipótesis cerrada | **Abierto.** |

---

## 1. Idea central: por qué D original rompe la barrera de $1{,}5\,q^2$

En la variante comprimida `D'` (Algoritmo T de `RY` §6 y `Teorema U1` de `BIC` §6), cada ronda regular paga $u_i=\min(k,f_p+p-i)$. Su desperdicio regular vale $(u_0-u_1)+\sum_{i=0}^q(f_i-u_i)$, lo cual cobra hasta $q_1$ (o $J$) unidades a cada agujero $z\in Z$. En $\mathrm{PG}(2,q)$ y $\mathrm{AG}(2,q)\setminus\ell$, esto exige $q_1 h + \binom{q_1}{2} \approx 1{,}5\,q^2 > q^2 = e$.

En el **Algoritmo D original** (`C27` §2 y §5), el nivel $i$ paga directamente la fila $f_i$. Se ganan tres hechos decisivos:

1. **Desperdicio regular lineal en $h$:** el desperdicio regular de una ronda es únicamente $f_0-f_1$ (en los niveles $2,\dots,q$ el desperdicio es cero). Como los intervalos abiertos $(f_1^{(s)},f_0^{(s)})$ de las rondas regulares con $f_1<k$ son **disjuntos de a pares**, cada agujero $z\in Z$ recibe a lo sumo **un** cargo regular en toda la corrida, y no $q_1$.
2. **Umbral de agujeros bajos $L_{\max}$:** en un estado hipotético de falla con $m\le p$ filas libres (ninguna de longitud $k$ por `(N1)`), todo entero en $[1,f_0]$ es fila libre, reserva o agujero; luego hay a lo sumo $m+(J-p)\le J$ no-agujeros en $[1,f_0]$, es decir $f_0\le L_{\max}$ (el $J$-ésimo menor entero de $[1,k-1]\setminus Z$). Todo agujero $z>L_{\max}$ aporta **cero** pares pendientes a $X$. En $\mathrm{PG}(2,q)$ y $\mathrm{AG}(2,q)\setminus\ell$, ningún agujero es menor que $L_{\max}$ ($h_{\mathrm{low}}=0$).
3. **Cota por espaciado para cargos de salida:** la $s$-ésima salida salta sobre un intervalo $[v,w)$ cuyos no-agujeros son reservas anteriores (a lo sumo $s-1$). Luego salta a lo sumo $c_{\max}(s)$ agujeros, donde $c_{\max}(s)$ es el máximo número de agujeros en un intervalo con a lo sumo $s-1$ no-agujeros. Cuando el espaciado entre agujeros consecutivos supera $J-2$ (como en $\mathrm{PG}(2,q)$ y $TD(r_0+1,g)$), vale $c_{\max}(s)=1$ para toda salida.

El precio de D original frente a `D'` es que $\nu_{i-1}-\nu_i$ puede bajar más de $1$ por ronda si hay agujeros o reservas en $(f_i,f_{i-1})$. El **Lema OD-2** aprovecha que $S$ (agujeros/reservas saltados antes de salir) y $N_t$ (agujeros/reservas por debajo de $f_{q+1}$ al salir) son **disjuntos**, dando la garantía completa de diferencias y salidas sin cómputo.

---

## 2. Algoritmo D original en tableros perforados y Teorema OD

Sea $\mathfrak B^*$ un tablero perforado: $r\ge1$ filas de longitud $k\ge2$ y una fila de cada longitud de $\{1,\dots,k-1\}\setminus Z$, con $Z\subset\{1,\dots,k-1\}$ de cardinal $h=|Z|$ (los *agujeros*). Sean demandas iniciales $\nu_1>\nu_2>\dots>\nu_J>0$ ($J\ge1$) y sea la holgura de área
$$e:=\operatorname{area}(\mathfrak B^*)-\Big(2\nu_1+\sum_{i=2}^J\nu_i\Big).$$
Suponemos siempre la condición `(N1)`:
$$k\ge h+J+1.\tag{N1}$$

**Algoritmo D original (con recorte de ceros finales).** Mantenemos niveles activos $1,\dots,p$ (inicialmente $p=J$) y el multiconjunto de filas libres ordenadas $f_0\ge f_1\ge\dots$:
1. Recortamos ceros finales: mientras $p\ge1$ y $\nu_p=0$, hacemos $p\leftarrow p-1$. Si $p=0$, terminamos.
2. Si quedan menos de $p+1$ filas libres, fallamos. Si no, sea $q\in\{0,\dots,p\}$ el mayor prefijo tal que $\nu_i\ge f_i$ para todo $1\le i\le q$.
3. Si $q\ge1$: cada nivel $1\le i\le q$ paga $f_i$ ($\nu_i\leftarrow\nu_i-f_i$) y retiramos $f_0,\dots,f_q$.
4. Los niveles $i=q+1,\dots,p$ salen en ese orden. Cada uno tiene $\nu_i>0$ (por el paso 1): paga $\nu_i$ como etiqueta final y retira la menor fila libre $w\ge\nu_i$ (dos menores filas libres $\ge\nu_1$ si $i=1$). Cada fila retirada en una salida se llama *reserva*.
5. Los pagos de la ronda $(f_1,\dots,f_q,\nu_{q+1},\dots,\nu_p)$ forman la cadena de la ronda. Ponemos $p\leftarrow q$ y repetimos.

Notación auxiliar para cualquier subconjunto $Z'\subset[1,M)$ con $M\le k$ y entero $q'\ge1$:
- $L_{\max}(Z',q')$: el $q'$-ésimo menor elemento de $[1,M)\setminus Z'$ (si existe; en otro caso $M$);
- $h_{\mathrm{low}}(Z',q'):=\#\{z\in Z':z<L_{\max}(Z',q')\}$;
- para $1\le s\le q'$, con $Z'=\{z_1<\dots<z_{h'}\}$,
  $$c_{\max}(Z',s):=\max\big\{b-a+1:\ 1\le a\le b\le h',\ (z_b-z_a+1)-(b-a+1)\le s-1\big\}$$
  (y $0$ si $Z'=\emptyset$).

### 2.1. Lema OD-1 (cota de filas para D original)

**Lema OD-1 (sin ronda 1).** Sea $\mathfrak B^*$ con `(N1)`. Pongamos $L_0=L_{\max}(Z,J)$, $h_0=h_{\mathrm{low}}(Z,J)$ (en $[1,k)$), $c_0(s)=c_{\max}(Z,s)$, y
$$\kappa_0:=\min\Big(\Big\lfloor\frac k2\Big\rfloor,\ \Big\lfloor\sqrt{\max\big(0,\,\nu_1-1-k\,[r\ge2,\ \nu_1\ge k]\big)}\Big\rfloor\Big).$$
Supongamos que para todo $1\le p\le J$,
$$e\ >\ \kappa_0+\binom{J}{2}-\binom{p}{2}-p+(h-h_0)+p\,h_0+\sum_{s=1}^{J-p}c_0(s).\tag{OD-0}$$
Entonces, en cualquier ronda $t\ge1$ de D original cuyas rondas anteriores completaron válidamente (con descenso estricto $\nu_1>\dots>\nu_p\ge1$ tras el paso 1), quedan al menos $p+1$ filas libres.

**Versión con ronda 1 `(OD-1)`.** Supongamos que la ronda 1 completa válidamente (existen $f_0^{(1)},\dots,f_J^{(1)}$, todas sus salidas caben en filas libres, y el resto positivo tras recortar ceros finales cumple $\nu_1^{(1)}>\dots>\nu_{q_1}^{(1)}\ge1$). Sean $W_1$ el desperdicio de la ronda 1, $R_1$ el conjunto de sus reservas, $F_{\mathrm{rem}}$ las filas libres restantes y $M=\min(k,\,\max(F_{\mathrm{rem}})+1)$. Pongamos $Z_2=(Z\cup R_1)\cap[1,M)$, $h_2=|Z_2|$, $h_2^{\mathrm{low}}=h_{\mathrm{low}}(Z_2,q_1)$, $c_2(s)=c_{\max}(Z_2,s)$, $r_{k,2}=\#\{x\in F_{\mathrm{rem}}:x=k\}$, y
$$\kappa_2:=\min\Big(\Big\lfloor\frac k2\Big\rfloor,\ \Big\lfloor\frac{|F_{\mathrm{rem}}|}{2}\Big\rfloor,\ \Big\lfloor\sqrt{\max\big(0,\,\nu_1^{(1)}-1-k\,[r_{k,2}\ge2,\ \nu_1^{(1)}\ge k]\big)}\Big\rfloor\Big).$$
Si $q_1=0$, o si para todo $1\le p\le q_1$,
$$e\ >\ W_1+\kappa_2+\binom{q_1}{2}-\binom{p}{2}-p+(h_2-h_2^{\mathrm{low}})+p\,h_2^{\mathrm{low}}+\sum_{s=1}^{q_1-p}c_2(s),\tag{OD-1}$$
entonces toda ronda $t\ge2$ con rondas anteriores válidas tiene al menos $p+1$ filas libres. **Probado.**

*Prueba.* Probamos simultáneamente `(OD-0)` y `(OD-1)` (para `(OD-0)` tomamos $W_1=0$, $q_1=J$, $R_1=\emptyset$, $Z_2=Z$, $M=k$, $t_0=1$; para `(OD-1)` tomamos $t_0=2$). Supongamos por absurdo una primera ronda $t\ge t_0$ con $p\ge1$ niveles activos ($\nu_1>\dots>\nu_p\ge1$) y $m\le p$ filas libres.

1. *Demanda e identidad de área.* Por el descenso estricto, $\nu_i\ge p+1-i$ para $1\le i\le p$. Ponderando doble el nivel 1, la demanda pendiente es al menos $2p+(p-1)+\dots+1=\binom{p+1}{2}+p$. La identidad de área (`C27` (3)) da
   $$\binom{p+1}{2}+p+e\le\text{demanda}+e=F+W,\tag{1}$$
   donde $F$ es el área libre y $W=W_1+W_{\mathrm{reg}}+W_{\mathrm{sal}}$ es el desperdicio acumulado ($W_{\mathrm{reg}}$ y $W_{\mathrm{sal}}$ en rondas $t_0,\dots,t-1$).

2. *Ninguna fila libre mide $k$; cota $f_0\le L_{\max}$.* Como el nivel 1 sigue activo en $t$, ninguna salida doble ocurrió todavía; en rondas $t_0,\dots,t-1$ hubo a lo sumo $z\le q_1-p$ reservas (y en total desde la ronda 1, a lo sumo $J-p$ reservas). Una ronda regular sólo retira las filas más largas, luego nunca retira una fila $<k$ mientras sobreviva alguna fila de longitud $k$. Si sobreviviera una fila de longitud $k$ en $t$, todo entero de $[1,k-1]$ sería fila libre, agujero de $Z$ o reserva $<k$, dando $m\ge1+(k-1)-h-(J-p)=k-h-J+p\ge p+1$ por `(N1)`, absurdo. Así toda fila libre en $t$ es menor que $M$ (y menor que $k$).
   Por la misma razón, ningún entero de $[1,f_0]$ fue retirado regularmente: cada uno es fila libre ($m\le p$), agujero o reserva de $Z_2$, o reserva nueva ($z\le q_1-p$). Luego los no-elementos de $Z_2$ en $[1,f_0]$ son a lo sumo $m+z\le q_1$. Por definición de $L_{\max}(Z_2,q_1)$, resulta $f_0\le L_{\max}(Z_2,q_1)$.
   Si $X$ cuenta los pares $(y,f)$ con $y\in Z_2\cup\{\text{reservas nuevas}\}$ y $f$ fila libre $>y$, ordenando las $m$ filas libres crecientemente se obtiene $F=\binom{m+1}{2}+X\le\binom{p+1}{2}+X$.

3. *Desperdicio regular $W_{\mathrm{reg}}$.* En cada ronda regular $s\in[t_0,t-1]$ el desperdicio regular es $f_0^{(s)}-f_1^{(s)}$. Vale $0$ si $f_1^{(s)}=k$. Sean $s_1<\dots<s_c$ las rondas regulares en $[t_0,t-1]$ con $f_1^{(s)}<k$. En la ronda $s_j$ quedan $f_0^{(s_j)}$ más a lo sumo una fila de cada longitud en $[1,f_1^{(s_j)}]$: en total a lo sumo $f_1^{(s_j)}+1$ filas libres. Las $d=c-j+1$ rondas $s_j,\dots,s_c$ retiran cada una al menos $2$ filas. Luego $f_1^{(s_j)}+1\ge2d$, es decir $f_1^{(s_j)}\ge2d-1$, y $\sum_{j=1}^c f_1^{(s_j)}\ge\sum_{d=1}^c(2d-1)=c^2$. Como $\nu_1\ge1$ en $t$, y si en la ronda $t_0$ hay dos filas de longitud $k$ con $\nu_1^{(t_0-1)}\ge k$ esa ronda paga $k$ fuera de $\{s_1,\dots,s_c\}$, resulta $c\le\kappa$ ($\kappa_0$ o $\kappa_2$).
   Además, en cada ronda $s_j$, como $f_1^{(s_j)}<k$ es retirada, toda fila libre posterior es estrictamente menor que $f_1^{(s_j)}$. Por tanto los intervalos abiertos $(f_1^{(s_j)},f_0^{(s_j)})$ ($1\le j\le c$) y el intervalo $[1,f_0]$ de la ronda $t$ son **disjuntos de a pares**, y todo entero de $(f_1^{(s_j)},f_0^{(s_j)})$ es menor que $M$ y pertenece a $Z_2$ o a las reservas nuevas anteriores a $s_j$. Así
   $$W_{\mathrm{reg}}=c+\sum_{j=1}^c\#\big((Z_2\cup\mathcal R_{\mathrm{nue}})\cap(f_1^{(s_j)},f_0^{(s_j)})\big).$$

4. *Contribución de las reservas nuevas $\mathcal R_{\mathrm{nue}}$ ($z\le q_1-p$).* Numerémoslas $\ell=1,\dots,z$ en orden de creación. Fijada la reserva $\ell$:
   - Si cae en algún $(f_1^{(s_j)},f_0^{(s_j)})$ (a lo sumo uno, por disjunción), es mayor que $f_0$, luego aporta $0$ a $X$, $1$ a $W_{\mathrm{reg}}$ y a lo sumo $z-\ell$ a salidas posteriores: total $\le z-\ell+1\le(q_1-p-\ell)+1\le q_1-\ell$ (pues $p\ge1$).
   - Si no cae en ningún $(f_1^{(s_j)},f_0^{(s_j)})$, aporta $0$ a $W_{\mathrm{reg}}$, a lo sumo $z-\ell$ a salidas posteriores y a lo sumo $m\le p$ a $X$: total $\le(q_1-p-\ell)+p=q_1-\ell$.
   Sumando en $\ell=1,\dots,z\le q_1-p$, las reservas nuevas aportan a lo sumo $\sum_{\ell=1}^{q_1-p}(q_1-\ell)=\binom{q_1}{2}-\binom{p}{2}$ a $W_{\mathrm{reg}}+W_{\mathrm{sal}}+X$.

5. *Contribución de $Z_2$ a $W_{\mathrm{reg}}+X$.* Cada $y\in Z_2$ cae en a lo sumo uno de los intervalos disjuntos $(f_1^{(s_j)},f_0^{(s_j)})$ y $[1,f_0)$. Si $y\ge L_{\max}(Z_2,q_1)\ge f_0$, no cae en $[1,f_0)$, luego aporta $0$ a $X$ y a lo sumo $1$ a $W_{\mathrm{reg}}$. Si $y<L_{\max}(Z_2,q_1)$, aporta o bien $1$ a $W_{\mathrm{reg}}$ y $0$ a $X$, o bien $0$ a $W_{\mathrm{reg}}$ y a lo sumo $m\le p$ a $X$: en ambos casos a lo sumo $p$ (pues $p\ge1$). Total: a lo sumo $(h_2-h_2^{\mathrm{low}})+p\,h_2^{\mathrm{low}}$.

6. *Contribución de $Z_2$ a $W_{\mathrm{sal}}$.* La $s$-ésima salida nueva ($1\le s\le z\le q_1-p$), de resto $v$ y fila elegida $w>v$, sólo salta sobre elementos de $Z_2$ y sobre las $s-1$ reservas nuevas anteriores. Si salta sobre $c$ elementos de $Z_2$, digamos $y_1<\dots<y_c$, los $(y_c-y_1+1)-c$ enteros de $[y_1,y_c]\setminus Z_2$ deben ser todos reservas nuevas anteriores, luego son a lo sumo $s-1$. Por definición, $c\le c_{\max}(Z_2,s)$. Total: $\le\sum_{s=1}^{q_1-p}c_{\max}(Z_2,s)$.

Reuniendo (1)–(6) y cancelando $\binom{p+1}{2}$ queda
$$e\le W_1+\kappa+\binom{q_1}{2}-\binom{p}{2}-p+(h_2-h_2^{\mathrm{low}})+p\,h_2^{\mathrm{low}}+\sum_{s=1}^{q_1-p}c_{\max}(Z_2,s),$$
que contradice `(OD-0)` o `(OD-1)`. $\square$

---

### 2.2. Lema OD-2 (garantía de diferencias y salidas sin computadora) y Teorema OD

**Lema OD-2.** Bajo la configuración tras la ronda 1 del Lema OD-1 (con $q_1\ge1$), definimos para cada $2\le i\le q_1$ el entero $c_2(i)\ge0$ como el mayor $c$ con
$$c+(i+1)\binom{c}{2}\le\nu_i^{(1)}-1-k\,[f_i^{(2)}=k],$$
donde $f_i^{(2)}$ es la $(i+1)$-ésima mayor fila de $F_{\mathrm{rem}}$ (si $|F_{\mathrm{rem}}|>i$; si no, el término indicador es $0$). Supongamos que para todo $2\le i\le q_1$ vale al menos una de las tres condiciones siguientes, donde $d_i^{(1)}:=\nu_{i-1}^{(1)}-\nu_i^{(1)}$:
- (D-bloq) $|F_{\mathrm{rem}}|>i$, $f_i^{(2)}=k$, $\nu_i^{(1)}<k$ y $d_i^{(1)}\ge1$;
- (D-r2) $|F_{\mathrm{rem}}|>i$, $\nu_i^{(1)}<f_i^{(2)}$ y $d_i^{(1)}\ge1+\#\{z\in Z_2:z<\nu_{i-1}^{(1)}\}$;
- (D-gen) $d_i^{(1)}\ge1+c_2(i)+h_2+(q_1-i)$.

Entonces, mientras las rondas anteriores $2,\dots,t-1$ hayan terminado válidamente y la ronda $t\ge2$ tenga al menos $p+1$ filas libres:
1. el descenso estricto $\nu_1>\dots>\nu_p\ge1$ vale al comenzar la ronda $t$;
2. si $q<p$, todas las salidas $i=q+1,\dots,p$ de la ronda $t$ encuentran filas libres distintas y suficientes, y la cadena de la ronda $t$ es estrictamente decreciente salvo posibles empates en $k$. **Probado.**

*Prueba.* Fijemos un nivel $i\in\{2,\dots,p\}$ al comenzar la ronda $t\ge2$ (con $\nu_i>0$, por el recorte de ceros). Los niveles $i-1$ e $i$ fueron regulares en todas las rondas $2,\dots,t-1$.
Sean $s_1<\dots<s_c$ las rondas en $\{2,\dots,t-1\}$ donde $f_i^{(s)}<k$.
En cada ronda $s\in\{2,\dots,t-1\}$ con $f_i^{(s)}=k$ vale $f_{i-1}^{(s)}=k$ y la diferencia $\nu_{i-1}-\nu_i$ no cambia.
En cada ronda $s_j$ ($f_i^{(s_j)}<k$), la diferencia baja en $f_{i-1}^{(s_j)}-f_i^{(s_j)}=1+\#((Z_2\cup\mathcal R_{\mathrm{nue}})\cap(f_i^{(s_j)},f_{i-1}^{(s_j)}))$.
Como $f_i^{(s_j)}<k$ se retira en la ronda $s_j$, toda fila libre posterior es estrictamente menor que $f_i^{(s_j)}$. Luego:
- los intervalos abiertos $(f_i^{(s_j)},f_{i-1}^{(s_j)})$ ($1\le j\le c$) son disjuntos de a pares, y todos sus elementos son estrictamente mayores que toda fila libre en la ronda $t$ (en particular, mayores que $f_{q+1}^{(t)}$);
- llamando $S$ al conjunto de elementos de $Z_2\cup\mathcal R_{\mathrm{nue}}$ en $\bigcup_{j=1}^c(f_i^{(s_j)},f_{i-1}^{(s_j)})$ y $N_t$ al conjunto de elementos de $Z_2\cup\mathcal R_{\mathrm{nue}}$ estrictamente menores que $f_{q+1}^{(t)}$ (creados antes de la ronda $t$), vale **$S\cap N_t=\emptyset$**.
- como en las rondas $2,\dots,t-1$ sólo pueden haber salido niveles de $\{i+1,\dots,q_1\}$ (y ninguno doblemente, pues el nivel 1 sigue activo), hay a lo sumo $q_1-i$ reservas nuevas anteriores a $t$. Así
  $$|S|+|N_t|\le h_2+(q_1-i).\tag{2}$$

Acotamos $c$. En la ronda $s_j$, quedan $f_0^{(s_j)},\dots,f_{i-1}^{(s_j)}$ más a lo sumo $f_i^{(s_j)}$ filas menores o iguales: a lo sumo $i+f_i^{(s_j)}$ filas libres. Cada una de las $d=c-j+1$ rondas $s_j,\dots,s_c$ retira $f_0,\dots,f_q$ con $q\ge i$, o sea al menos $i+1$ filas. Luego $i+f_i^{(s_j)}\ge(i+1)d$, es decir $f_i^{(s_j)}\ge1+(i+1)(d-1)$. Sumando en $d=1,\dots,c$:
$$\sum_{j=1}^c f_i^{(s_j)}\ge c+(i+1)\binom{c}{2}.$$
Como $\nu_i\ge1$ en la ronda $t$, y si $f_i^{(2)}=k$ y $t\ge3$ entonces la ronda 2 pagó $k$ al nivel $i$ fuera de $\{s_1,\dots,s_c\}$, resulta $c\le c_2(i)$.

Analizamos los tres casos de la hipótesis para $i$:
- Si vale `(D-bloq)`, entonces $t=2$ (pues $\nu_i^{(1)}<k=f_i^{(2)}$, luego el nivel $i$ sale en la ronda 2 y no puede estar activo en $t\ge3$). En $t=2$ vale $\nu_{i-1}-\nu_i=d_i^{(1)}\ge1$, y si $i>q+1$ entonces $f_{q+1}^{(2)}=\dots=f_i^{(2)}=k$ (garantía por bloque).
- Si vale `(D-r2)`, entonces $t=2$ (el nivel $i$ sale en la ronda 2), $c=0$, $S=\emptyset$, y los elementos de $Z_2$ en $[\nu_i^{(1)},\nu_{i-1}^{(1)})$ son a lo sumo $\#\{z\in Z_2:z<\nu_{i-1}^{(1)}\}$, luego $\nu_{i-1}^{(1)}-\nu_i^{(1)}\ge1+\#(Z_2\cap[\nu_i^{(1)},\nu_{i-1}^{(1)}))$.
- Si vale `(D-gen)`, por (2) y $c\le c_2(i)$:
  $$\nu_{i-1}-\nu_i=d_i^{(1)}-c-|S|\ge1+|N_t|\ge1.\tag{3}$$

Esto prueba (1): $\nu_{i-1}>\nu_i$ para todo $2\le i\le p$.

Para (2), supongamos $q<p$. La salida $q+1$ cumple $\nu_{q+1}<f_{q+1}^{(t)}$ (por maximalidad de $q$), luego dispone de la fila libre $f_{q+1}^{(t)}$ (y también de $f_0^{(t)}\ge f_1^{(t)}$ si $q+1=1$).
Para las salidas $e\in\{q+2,\dots,p\}$: sea $i^*$ el mayor $e\in\{q+2,\dots,p\}$ tal que $f_e^{(t)}=k$ (si existe). Todo nivel $e\in\{q+1,\dots,i^*\}$ tiene $f_e^{(t)}=k>\nu_{q+1}>\dots>\nu_e$, luego le asignamos su propia fila libre $f_e^{(t)}=k$.
Para cada $e>i^*$ (o todo $e\ge q+2$ si $i^*$ no existe), vale $f_e^{(t)}<k$, luego no aplica `(D-bloq)` en $t$; por `(D-r2)` o (3), el intervalo semiabierto $[\nu_e,\nu_{e-1})\subset[1,f_{q+1}^{(t)})$ tiene longitud $\nu_{e-1}-\nu_e\ge1+|N_t\cap[\nu_e,\nu_{e-1})|$, luego contiene al menos una fila libre $w_e<f_{q+1}^{(t)}$ presente al comenzar la ronda $t$. Como estos intervalos son disjuntos entre sí y quedan debajo de $f_0^{(t)},\dots,f_{q+1}^{(t)}$ (y de $f_{q+1}^{(t)},\dots,f_{i^*}^{(t)}=k$), existe una asignación inyectiva de filas libres suficientes a todas las salidas. Por el intercambio voraz estándar (`C27`, Proposición 4), elegir la menor fila libre suficiente en orden $q+1,\dots,p$ preserva la factibilidad.
Finalmente, si $q\ge1$ y $q<p$, entonces $\nu_{q+1}<f_{q+1}^{(t)}\le f_q^{(t)}$, de modo que la cadena $(f_1,\dots,f_q,\nu_{q+1},\dots,\nu_p)$ decrece estrictamente salvo posibles empates en $k$. $\square$

**Teorema OD.** Sea $\mathfrak B^*$ un tablero perforado con `(N1)` donde la ronda 1 de D original es válida y valen `(OD-1)` (o `(OD-0)`) y las hipótesis del Lema OD-2. Entonces el Algoritmo D original termina y produce una familia de cadenas válidas (estrictamente decrecientes salvo empates en $k$) que cumplen `(C1)` (sumas por nivel iguales a $\nu_i$) y `(C2)` (cada etiqueta ocupa una fila distinta y suficiente, dos para el nivel 1). **Probado.**

*Prueba.* Inducción sobre el número de ronda $t\ge2$: el Lema OD-1 garantiza $p+1$ filas libres y el Lema OD-2 garantiza descenso estricto, colocación de salidas y validez de cada cadena. Cada ronda regular retira al menos 2 filas y una ronda con $q=0$ termina el algoritmo, luego termina en un número finito de rondas pagando exactamente $\nu_1,\dots,\nu_J$. $\square$

---

## 3. Aplicación 1: Teorema H (un punto pesado)

Con $N$ simple de rango 3, punto $p$ y rayo mayor $L$ ($r=g_1$, $k=W-g_1$, $h=g_2-1$, $Z=\{z_1,\dots,z_h\}$, demandas $E_i$), el Lema 5 de `RY` da `(N1)` $k\ge h+J+1$. Si se verifican las hipótesis del Teorema OD, el Lema 4 y el Teorema 1 de `RY` implican que $h(N(a)^*)$ es una O-sucesión pura para **todo** peso $a\ge1$ de $p$.

### 3.1. Corolario OD-PG (todos los planos proyectivos por D original solo)

**Corolario OD-PG.** Para todo plano proyectivo $\mathrm{PG}(2,q)$ de orden $q\ge2$ (desarguesiano o no) y todo punto $p$, el tablero con $L$ cualquier rayo por $p$ cumple el Teorema OD sin simular ronda 1 (`(OD-0)` y Lema OD-2). En particular, el Algoritmo D original (sin pegado transversal) demuestra el Teorema H para $\mathrm{PG}(2,q)$ y todo $a\ge1$. **Probado sin computadora.**

*Prueba.* Para $q=2$ vale $J=1$, $k=4$, $r=2$, $h=1$, $Z=\{2\}$, $\nu_1=4$, $e=4$: la ronda 1 paga $4$ con las dos filas $4$ y termina ($q_1=0$).
Sea $q\ge3$. Los parámetros son $k=q^2$, $r=q$, $h=q-1$, $Z=\{q,2q,\dots,(q-1)q\}$, $J=q-1$, $e=q^2$ y $\nu_i=q^2(q-i)$ para $1\le i\le q-1$.
- `(N1)`: $k=q^2\ge2q-1=h+J+1$.
- *Ronda 1:* como $r=q=J+1$, $f_0^{(1)}=\dots=f_J^{(1)}=q^2=k$. Todo nivel $1\le i\le J$ cumple $\nu_i=q^2(q-i)\ge q^2$, luego $q_1=J=q-1$, $W_1=0$, $R_1=\emptyset$. Tras la ronda 1, $\nu_i^{(1)}=q^2(q-1-i)$ (el nivel $q-1$ queda en $0$ y se recorta, quedando $q'_1=q-2$ niveles).
- *Agujeros bajos y espaciado:* los $J=q-1$ menores no-agujeros son $\{1,\dots,q-1\}$, luego $L_0=q-1<q=\min Z$ y **$h_0=0$**. Entre dos agujeros consecutivos hay $q-1$ no-agujeros; para todo $1\le s\le J-1$ vale $s-1\le q-3<q-1$, luego **$c_0(s)=1$**.
- *Cota `(OD-0)`:* $\kappa_0=\lfloor\sqrt{q^2(q-1)-1-q^2}\rfloor=\lfloor\sqrt{q^2(q-2)-1}\rfloor<q\sqrt{q-2}$. Para $1\le p\le q-1$, el segundo miembro de `(OD-0)` vale
  $$\kappa_0+\binom{q-1}{2}-\binom{p}{2}-p+(q-1)+(q-1-p),$$
  que decrece estrictamente con $p$ y se maximiza en $p=1$, donde vale $\kappa_0+\frac{q^2+q-6}{2}$.
  Para $q=3,4,5$ se comprueba directamente: $2+3=5<9$, $5+7=12<16$, $8+12=20<25$.
  Para $q\ge6$, $q\sqrt{q-2}<\frac{q^2-q+6}{2}\iff 4q^2(q-2)<(q^2-q+6)^2\iff q^4-6q^3+21q^2-12q+36>0$, cierto porque $q^2((q-3)^2+12)+12q(q-1)+36>0$. Vale `(OD-0)`.
- *Lema OD-2:* para $q=3$, $q'_1=1$ (vacío). Para $q\ge4$ y $2\le i\le q-2$, tenemos $d_i^{(1)}=q^2$, $h_2=q-1$, $q'_1-i\le q-4$, luego `(D-gen)` pide $c_2(i)\le q^2-2q+4$. Pero $c_2(i)$ cumple $\frac32 c(c-1)\le(i+1)\binom{c}{2}<q^2(q-1-i)\le q^3$. Para $c^*=q^2-2q+4$, como $q\ge4$ vale $c^*-1=q^2-2q+3\ge\frac{11}{16}q^2$, luego $\frac32 c^*(c^*-1)>\frac{363}{512}q^4>q^3$. Así $c_2(i)<c^*$ y vale `(D-gen)`. El Teorema OD termina. $\square$

### 3.2. Cobertura verificada en Teorema H (`control_teorema_od.py`)

El programa independiente `control_teorema_od.py` (registro `registros/control_teorema_od.log`) comprueba las hipótesis cerradas del Teorema OD, ejecuta D original y verifica `(C1)+(C2)` por separado:

- **Control numérico aleatorio:** de 50.000 tableros perforados arbitrarios con `(N1)`, 22.336 cumplen el Teorema OD (2.459 en el borde con margen $\le3$); **0 falsos positivos**.
- **Catálogo completo $m=4,\dots,10$:** todos los **56.484 pares no triviales** (934 perfiles únicos) cumplen el Teorema OD (**100 %**; en $m=10$, `(B'')` cubría 501 de 579 perfiles y el Teorema OD cubre **579 de 579**).
- **Los 284 pares duros de `pared`** (`caza_union_*_fuera.json`): **284 de 284** cumplen el Teorema OD con márgenes amplios ($\ge+16$ en filas, $\ge+35$ en descenso/salidas; `(B'')` cubría 220/284). En los 2 pares resistentes de $\mathrm{PG}(2,8)$ (43 y 48 puntos), las cadenas de D original producen ideales puros verificados contra `h_dual` para $a=1,2,3$.
- **Familia `hueco_td` (incluido el espacio de 758 puntos):** 8 de 8 cumplen el Teorema OD; en 758 puntos el margen es $+798$ en filas y $+1.181$ en descenso.

---

## 4. Aplicación 2: Pesos $\{1,2\}$ con una unidad en la recta máxima ($u_0=1$)

Sea $N$ de rango 3 con pesos en $\{1,2\}$, una única unidad $u$ en una recta $L_0$ de masa máxima $K=2a_0+1$, y $x$ dobles exteriores. Por la Proposición 14.4 de `DC`, la única cadena impar tiene etiquetas $R^O_1>\dots>R^O_{J_O}$ sin desperdicio, el tablero fino perforado $\mathfrak B^*$ tiene $a_0\ge J_E+2$ filas de longitud $x$ y agujeros $Z=\{R^O_1,\dots,R^O_{J_O}\}$, vale `(N1)` $x\ge J_O+J_E+1$, y la holgura par exacta es $e=b_E=E_1$.

**Teorema OD-U1.** Bajo las hipótesis anteriores ($u_0=1$ en $L_0$ de masa máxima), supongamos $J_E=0$ o que el tablero perforado $\mathfrak B^*$ con demandas $R^E_1,\dots,R^E_{J_E}$ cumple el Teorema OD. Entonces el vector $h$ de $N^*$ es una O-sucesión pura. **Probado** (usa el Teorema P″ de `MA` 10.3; **no** usa el Lema U0 de `BIC`).

*Prueba.* Si $J_E=0$, no hay cadenas pares y la cadena impar única da el sistema bicolor directamente. Sea $J_E\ge1$. El Teorema OD da cadenas pares válidas en $\mathfrak B^*$ con sumas $R^E_i$, cada etiqueta en una fila fina distinta de $\mathfrak B^*$ (dos para el nivel 1). Cada fila fina son dos filas unitarias; la cadena impar ocupa las $J_O$ filas finas perforadas y la fila unitaria sobrante de longitud $x$ (de $K=2a_0+1$). Valen `(B1)` y `(B2)`.
La mitad impar de `(B3)` vale con igualdad por la Proposición 14.4(a) de `DC`.
Para la mitad par ($n_E\le b_E$): toda cadena par con primera etiqueta $<x$ nace en una ronda regular de D original con $f_1<x$ o en la última ronda (salida doble del nivel 1). En la primera ronda con $f_1<x$ quedan a lo sumo $f_1+1\le x$ filas finas libres, y cada una de esas rondas (incluida la salida doble final) retira al menos 2 filas. Luego $n_E\le\max(\lfloor x/2\rfloor,1)\le x<b_E$ (`DC` §14.3).
Para `(B4)`: todo ladrillo par mide $\le2J_E+2\le2a_0-2<K$, y el ladrillo impar mide $\le2J_O+1\le2a_0-1=K-2<K$; ningún piso es un solo ladrillo. El Teorema P″ de `MA` termina. $\square$

### 4.1. Corolario OD-TD (diseños transversales y toda la familia $\mathrm{AG}(2,q)\setminus\ell$)

**Corolario OD-TD.** Sea $N$ con $u_0=1$ en $L_0$ de masa máxima tal que los dobles formen un diseño transversal $TD(r_0+1,g)$ con $g\ge r_0+1\ge3$ (es decir, $a_0=g$, $r_0$ rectas impares de $g$ dobles exteriores y $g^2$ rectas pares de $r_0+1$ dobles; en particular $\mathrm{AG}(2,q)\setminus\ell$ para todo $q\ge3$, donde $g=q$ y $r_0=q-1$, y $\mathrm{AG}(2,q)$ menos $k$ rectas por $u$ con $1\le k\le q-2$). Entonces $\mathfrak B^*$ cumple el Teorema OD-U1 (sin simular ronda 1) y el vector $h$ de $N^*$ es una O-sucesión pura. **Probado sin computadora** (condicional en `Teorema P''` de `MA`).

*Prueba.* Aquí $x=r_0 g$, $a_0=g$, $J_O=g-1$, $Z=\{r_0 c:1\le c\le g-1\}$, $J_E=r_0-1$, $b_E=g^2$, y $R^E_i=g^2(r_0-i)$ para $1\le i\le r_0-1$.
- `(N1)`: $x=r_0 g\ge g+r_0-1=J_O+J_E+1$ pues $(r_0-1)(g-1)\ge0$.
- *Ronda 1:* como $a_0=g\ge r_0+1=J_E+2$, todas las filas $f_0^{(1)},\dots,f_{J_E}^{(1)}$ miden $x=r_0 g$. Para todo $1\le i\le r_0-1$, $R^E_i=g^2(r_0-i)\ge g^2>r_0 g=x$, luego $q_1=J_E=r_0-1$, $W_1=0$, $R_1=\emptyset$.
- *Agujeros bajos y espaciado:* los $J_E=r_0-1$ menores no-agujeros son $\{1,\dots,r_0-1\}$, luego $L_0=r_0-1<r_0=\min Z$ y **$h_0=0$**. Entre dos agujeros consecutivos hay $r_0-1$ no-agujeros; para todo $1\le s\le J_E-1=r_0-2$ vale $s-1\le r_0-3<r_0-1$, luego **$c_0(s)=1$**.
- *Cota `(OD-0)`:* el segundo miembro se maximiza en $p=1$, donde vale
  $$\kappa_0+\binom{r_0-1}{2}-1+(g-1)+(r_0-2)=\kappa_0+\frac{r_0^2-r_0-6}{2}+g.$$
  Como $r_0\le g-1$, $\frac{r_0^2-r_0-6}{2}+g\le\frac{(g-1)(g-2)-6}{2}+g=\frac{g^2-g-4}{2}$, y $\kappa_0\le\lfloor\sqrt{g^2(r_0-1)-r_0 g-1}\rfloor<g\sqrt{g-2}$.
  Resta verificar $g\sqrt{g-2}<\frac{g^2+g+4}{2}$ para todo $g\ge3$: equivale a $4g^2(g-2)<(g^2+g+4)^2\iff g^4-2g^3+17g^2+8g+16>0$, trivial pues $g^2((g-1)^2+16)>0$. Vale `(OD-0)`.
- *Lema OD-2:* si $r_0=2$ ($J_E=1$), es vacío. Si $r_0\ge3$ (luego $g\ge4$) y $2\le i\le r_0-1$, tras la ronda 1 queda $d_i^{(1)}=g^2$, $h_2=g-1$ y $q_1-i\le r_0-3\le g-4$; `(D-gen)` pide $c_2(i)\le g^2-2g+4$. Como $R^E_i-x<g^2(g-2)$ y $i\ge2$, $c_2(i)$ cumple $\frac32 c(c-1)<g^2(g-2)<g^3$, y la misma cuenta del Corolario OD-PG da $c_2(i)<g^2-2g+4$. Vale el Teorema OD-U1. $\square$

En `control_teorema_od.py` se verifican además los **1.048/1.048** casos de $u_0=1$ en `bicolor/corridas_*.pkl`, los **435/435** diseños $TD(r_0+1,g)$ ($3\le g\le31$), y las PVE completas (ventanas + conteo `(7.1)`) construidas a partir de las cadenas de D original en $\mathrm{AG}(2,5)\setminus\ell$ ($n=51$) y $\mathrm{AG}(2,7)\setminus\ell$ ($n=99$, testigo de (F3)).

---

## 5. Frontera exacta del criterio OD: una matroide adversaria para $u_0=1$

Para evitar conjeturar falsamente que `(OD-1)` o `U1` cierran ya todo $u_0=1$, documentamos una familia explícita de matroides lineales de rango 3 que refuta ambos criterios cerrados simultáneamente.

**Construcción ($\mathrm{AG}(2,q)+u$ en dos rectas paralelas).** Sea $q\ge3$ potencia de primo. Tomemos los $q^2$ puntos del plano afín $\mathrm{AG}(2,q)$ como dobles, con dos rectas paralelas elegidas $L_0',L_1'$. Agregamos un único punto $u$ de peso $1$ y definimos las rectas del espacio $S$:
- $L_0=L_0'\cup\{u\}$ (masa $2q+1$, máxima) y $L_1=L_1'\cup\{u\}$ (masa $2q+1$);
- las $q^2+q-2$ rectas restantes de $\mathrm{AG}(2,q)$ (todas pares, de $q$ dobles y masa $2q$);
- las $q^2-2q$ rectas impares de dos puntos $\{u,y\}$ para $y\in\mathrm{AG}(2,q)\setminus(L_0'\cup L_1')$.

Todo par de puntos de $S$ determina una única recta, luego $S$ es un espacio lineal simple de rango 3 (matroide). Sus parámetros de $u_0=1$ son $a_0=q$, $x=q(q-1)$, $J_O=q-1$, $J_E=q-2$, $b_E=q^2+q-2$, y **todos los agujeros son consecutivos abajo**: $Z=\{1,2,\dots,q-1\}$.
En consecuencia, $h_0=q-1$ y $c_0(s)=q-1$ para todo $s$, de modo que tanto `U1` como `(OD-1)` (evaluada en $p=1$) exigen $\kappa+\binom{q-2}{2}+(q-2)(q-1)\approx\frac32 q^2 > q^2+q-2=b_E$, y **ambos criterios fallan para todo $q\ge7$** (`control_teorema_od.py`, sección `[4]`).

Sin embargo, el propio Algoritmo D original termina sin problemas en $\mathrm{AG}(2,q)+u$ para todo $q\le23$ probado, con desperdicio real $W\le 0{,}45\,b_E$ (en $q=23$: $W=90$ contra $b_E=550$), porque los restos de salida no caen por debajo de $q-1$. El obstáculo pendiente para cerrar todo $u_0=1$ (y todo Teorema H) es controlar los restos de salida cuando muchos agujeros se agrupan abajo.
