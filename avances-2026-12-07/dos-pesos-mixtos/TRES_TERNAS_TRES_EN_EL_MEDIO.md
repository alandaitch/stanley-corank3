# La cima en tres ternas con tres parejas en el medio

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general. Tiene revisión independiente por otra instancia de IA, con los hallazgos aplicados: §8.*

Modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

Esta nota sigue a [La cima en tres ternas con dos parejas en el medio](TRES_TERNAS_DOS_EN_EL_MEDIO.md). La citamos como «la vigésima nota». [La cima en tres ternas](CIMA_TRES_TERNAS.md) es «la decimoctava nota». [El caso cruzado](CASO_CRUZADO_TRES_TERNAS.md) es «la decimonovena nota».

## Alcance

- Trata una cima en exactamente tres ternas. El punto $c-1$ cierra exactamente tres ternas.
- Entonces $W_{c-1}$ y $W_c$ tienen exactamente tres parejas cada una.
- Es una parte del punto 10 de [Por dónde continuar](CONTINUAR_22.md): tres parejas en $W_{c-1}$.
- No descarta el caso. Da una hipótesis bajo la que solo quedan fallas revividas.
- Da también una familia de fallas revividas para todo $c\ge8$.
- No hay primer prefijo malo de este tipo con $c\le9$ (§1, Paridad). Los cómputos con $c\le9$ dan bases y prueban el método.
- Con $c=10$, el control recorre solo las ventanas finales con (b).
- Toda cifra propia sale del [registro](medio_triple.log) del control. Las cifras de otras notas llevan su cita.

## Resumen

Usamos tres estados. *A mano*: prueba general. *Cómputo exacto*: recorrido completo de un rango finito; el enunciado vale solo en ese rango. *Dato*: observación en un recorrido, sin enunciado.

- **Partir conserva la continuación (§2.1; a mano, ya publicado).** Partir una pareja del medio conserva toda continuación. Es el límite (f) de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §7. Una falla queda falla o gana cadena.
- **Proposición J₃ (§2.2; a mano, todo $c\ge8$).** Da una falla con $c-7$ genéricas pesadas. Su reducción está muerta: es una falla revivida.
- **Lema K₃(b) (§2.3; reducción a mano, base por cómputo exacto).** Supongamos (b) y $|L|\le8$. Si una reducción de $C$ tiene continuación, $C$ tiene cadena.
- **Base con $c=10$ (§2.3; cómputo exacto).** Las 36 450 ventanas finales con (b) no tienen fallas.
- **Consecuencia K₃ (§2.3; a mano sobre el Lema K₃(b)).** Con (b) y $|L|\le8$, la falla de un primer prefijo malo es revivida. Con $c=10$ vale siempre $|L|\le8$.
- **Casos finales (§3.1; cómputo exacto, $c\le9$).** Con $c=9$ hay 122 850 ventanas finales. Hay fallas en 1909: son 136 512 listas.
- **Rasgos (§3.2; dato, $c\le9$).** Ninguna ventana final con (b) tiene fallas. Las condiciones (a) y (d) no excluyen fallas. Tampoco la separación 3 en la cima.
- **Partir una pareja del medio (§3.3; dato, $c\le9$).** No lleva el caso a dos parejas.
- **Genéricas (§3.4; dato).** Las pesadas conservan fallas en más ventanas que las livianas. Con dos parejas pasa lo contrario.
- **Fallas revividas (§3.5; cómputo exacto).** Sin (b) aparecen con $c=8$. Con (b) y $c=9$, ninguna lista de ventana no final es falla.
- **Tres y cuatro pasos (§3.6; cómputo exacto, $c\le8$).** Con $c=8$ hay 130 excepciones de tres pasos. Toda disposición de $W_4$ que llega a una de ellas tiene cadena de cuatro pasos.

## 1. Marco y definiciones

Escribimos $n=c-2$ y $g=c-1$. Son las letras nuevas de $W_{c-1}$ y de $W_c$. El rótulo de una letra es su rango de peso. La letra 0 es la más liviana.

**Definiciones citadas.**

- *Palabra, pareja, suelta, bloque, disposición, prefijo, pila, primer prefijo malo.* [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1.
- *Orden de Gale, servir, transición, continuación.* Decimoctava nota, §1. $X\preceq Y$ si, en todo umbral, $X$ tiene a lo sumo tantas letras arriba como $Y$. Sea $x$ la letra nueva. $V$ sirve a $P$ por (i) si $|V|=|P|$ y $P\preceq V$. Lo sirve por (ii) si $|V|=|P|+1$ y $V\preceq P\cup\{x\}$.
- *Lista, partir, ventana final, letra genérica.* Decimoctava nota, §1.
- *Compatibles.* Decimonovena nota, §1. Las palabras de un sistema de ternas son compatibles.
- *Medio, cima, $L$, muerta, cerrada, falla, cadena de dos pasos.* Vigésima nota, §1. Las parejas del medio son las de $W_{c-1}$. Las de la cima son las de $W_c$.
- *Condiciones (a) a (d).* Vigésima nota, §3. Sea $\mu$ la letra más pesada de las parejas del medio. La condición (b) dice así. Alguna pareja de la cima tiene sus dos letras más pesadas que $\mu$.
- *Excepción de tres pasos.* Vigésima nota, §6. Es una $D$ con una continuación que es falla, y sin cadena hasta $W_c$. No es la excepción del Lema P de su §1.

**Definiciones de esta nota.**

- *Ventana.* Es el par de palabras $W_{c-1}$, $W_c$. Una ventana de cuatro palabras es $W_{c-3},\dots,W_c$ (§3.6).
- *Reducción de $C$.* Partimos todas las parejas de $C$, en cualquier orden. Quitamos toda genérica y bajamos los rótulos. Es el caso final del Lema de reducción. Vive en una ventana final con $c^\circ=|L|+2$.
- *Falla revivida.* Es una falla cuyas reducciones están todas muertas.
- *Separación de una palabra.* Es la cantidad de pares de parejas $\{x<y\}$, $\{z<w\}$ con $y<z$. Va de 0 a 3.
- $X_h$ es el prefijo de $h$ letras de una disposición $X$, si existe.
- $u_t(X)$ es la cantidad de letras de $X$ menores que $t$.
- *Conteo en un umbral.* Sean $|X|=|Y|$ y $X\preceq Y$. Entonces $u_t(X)\ge u_t(Y)$ en todo umbral $t$. Es la definición del orden de Gale, contada desde abajo.

**Resultados previos que usamos.**

- **Lema de reducción** (decimoctava nota, §5.1; a mano). Si una reducción de $C$ tiene cadena, $C$ tiene cadena. Las parejas del medio y de la cima no cambian. Tampoco cambian su orden de peso, $L$ ni la compatibilidad.
- **Regla de la pareja** (vigésima nota, §4; a mano). Sea una pareja de $B$ en los lugares $h$ y $h+1$. Entonces $B_h$ no existe. Un prefijo de $C$ con $h-1$ letras solo se sirve por (i). Uno con $h$ letras solo se sirve por (ii). Lo mismo vale de $B$ a $E$.
- **Por qué contamos fallas** (vigésima nota, §1). Sea $M$ un primer prefijo malo con cima $c$. Una pila del prefijo $0,\dots,c-1$ pasa por una $C$ de $W_{c-2}$ con continuación. Si $C$ tuviera cadena, $M$ tendría pila. Entonces $C$ es una falla.
- **Paridad** ([Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §5, punto 3). Tiene dos partes, con estados distintos.
  - No hay primer prefijo malo con $c=7$ ni con $c=9$: tendría 8 o 10 puntos. Sale de la Proposición C10, asistida por cómputo. Su revisor obtuvo las mismas cifras con un programa propio.
  - Los 1674 sistemas malos mínimos de 9 puntos tienen cuatro ternas por el punto 8. Entonces, con $c=8$, la cima está en más de tres ternas. Es un dato de listas. Su revisor no repitió las listas.
  - Con $c\le6$, $W_{c-1}$ tiene menos de seis letras.
  - Entonces este tipo pide $c\ge10$. La parte más débil es la de $c=8$.

*Aviso de homónimos.* Cinco nombres son de esta nota. Son J₃, K₃(b), K₃, «Lema de los bordes» y «falla revivida». Los buscamos con grep en las notas del repositorio: no aparecen. Otras notas usan los símbolos $J_3$ y $K_3$ para otros objetos. El hecho del §2.1 ya está publicado: no le damos nombre.

## 2. Resultados con pruebas

### 2.1. Partir una pareja del medio (antecedente)

El hecho de esta sección ya está publicado. Lo usamos en el §3.3.

**Partir una pareja de $B$** ([Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §7, límite (f)). Sea $C\to B$. Sea $\pi$ una pareja del medio. Quitamos $\pi$ de $W_{c-1}$: sus dos letras quedan sueltas. Sea $B'$ la disposición $B$ con el bloque $\pi$ cambiado por sus dos letras. Van seguidas, en cualquier orden. Entonces $C\to B'$ en la ventana nueva.

*Prueba.* Es la del Hecho 1 de Dos parejas en el medio, §2. Todo prefijo de $B$ es un prefijo de $B'$. La letra nueva de $W_{c-1}$ no cambia. Entonces cada prefijo de $C$ conserva su servidor. Además, quitar una terna conserva la compatibilidad. $\square$

*Consecuencia.* Después de partir, una falla queda falla o gana cadena. Nunca queda muerta. El control lo usa como autoprueba (parte 5).

*Antecedentes.*

- El Hecho 1 de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §2, parte una pareja de $B$. Su prueba es la de arriba.
- Su §7, límite (f), dice que partir una pareja de $B$ conserva $C\to B$. Es el enunciado de esta sección.
- Su [revisión](REVISION_DOS_PAREJAS_EN_EL_MEDIO.md), §6.3, revisa a mano el Hecho 1 y el límite (f).
- [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §5, Lema C, usa el mismo argumento en la última disposición.
- La herencia de la decimonovena nota, §1, parte una pareja de $C$, no de $B$.
- Lo único propio es su uso con tres parejas en $W_c$ (§3.3).

### 2.2. Fallas con cualquier cantidad de genéricas pesadas

**Proposición J₃ (a mano; todo $c\ge8$).** Escribimos $k=c-3$.

- $W_{c-1}$ tiene las parejas $\{0,1\}$, $\{2,4\}$ y $\{3,n\}$, y ninguna más.
- $W_c$ tiene las parejas $\{0,4\}$, $\{1,n\}$ y $\{2,3\}$, y ninguna más.
- $W_{c-2}$ no tiene parejas.
- $C=2,0,3,4,5,\dots,k-1,1,k$.

Entonces $C$ es una falla. Su única reducción es $C^\circ=2\,0\,3\,4\,1$, con $c^\circ=7$. $C^\circ$ está muerta. Entonces $C$ es una falla revivida.

*La ventana.* Las seis ternas comparten a lo sumo un punto de a dos. Entonces las palabras son compatibles. Las letras de 5 a $k$ son las genéricas: hay $c-7$. Pesan más que toda letra de $L=\{0,\dots,4\}$. No vale ninguna de las condiciones (a) a (d). Con $c=8$ queda $C=2\,0\,3\,4\,1\,5$.

*Prefijos de $C$.* $C_1=\{2\}$. Para $2\le s\le k-1$, $C_s=\{0,2,3,\dots,s\}$. Además $C_k=\{0,\dots,k-1\}$.

*Afirmación 1: $C\to B^0$, con $B^0=[2,4]\,[0,1]\,5\,6\cdots k\,[3,n]$.* Para $3\le s\le k-1$ vale $B^0_{s+1}=\{0,1,2\}\cup\{4,\dots,s+1\}$.

| Prefijo de $C$ | Servidor | Regla | Razón |
|---|---|---|---|
| $C_1$ | $B^0_2=\{2,4\}$ | (ii) | $\{2,4\}\preceq\{2,n\}$ |
| $C_2$ | $B^0_2$ | (i) | $\{0,2\}\preceq\{2,4\}$ |
| $C_s$, $3\le s\le k-1$ | $B^0_{s+1}$ | (ii) | sin las letras comunes queda $\{1,s+1\}\preceq\{3,n\}$ |
| $C_k$ | $B^0_k$ | (i) | sin las letras comunes queda $\{3\}\preceq\{k\}$ |
| $C$ | $B^0$ | (ii) | los dos lados son iguales |

Quitar o agregar letras comunes conserva $\preceq$. En el renglón de $C_s$, las comunes son 0, 2 y de 4 a $s$. $\square$

*Afirmación 2: toda continuación $B$ de $C$ empieza con $[2,4]$ y termina con $[3,n]$.* Usamos los umbrales 2 y 3.

- Para $2\le s\le k-1$ vale $u_2(C_s)=1$. Además $u_3(C_1)=1$.
- En $W_{c-1}$, solo $[0,1]$ tiene letras menores que 2. Además $u_3([3,n])=0$.

Sea $[0,1]$ en los lugares $r-1$ y $r$ de $B$. Sea $\pi$ una de $[2,4]$ y $[3,n]$, en los lugares $h$ y $h+1$. Por la Regla de la pareja, $B_h$ no existe.

- *$\pi$ antes de $[0,1]$, con $h\ge2$.* Vale $h\le r-3\le k-1$. $C_h$ se sirve por (ii): $B_{h+1}\preceq C_h\cup\{n\}$. En el umbral 2, $B_{h+1}$ tiene al menos una letra menor que 2. Entonces contiene $[0,1]$. Pero $r>h+1$. Es una contradicción.
- *$\pi$ después de $[0,1]$, con $h\le k$.* Vale $2\le r\le h-1\le k-1$. $C_{h-1}$ se sirve por (i): $C_{h-1}\preceq B_{h-1}$. En el umbral 2, $B_{h-1}$ tiene a lo sumo una letra menor que 2. Pero contiene $[0,1]$. Es una contradicción.
- Entonces $\pi$ es el primer bloque o el último. Las parejas $[2,4]$ y $[3,n]$ ocupan las dos puntas.
- El primer bloque es una pareja: $B_1$ no existe. Entonces $C_1$ se sirve por (ii): $B_2\preceq\{2,n\}$. En el umbral 3, $B_2$ tiene al menos una letra menor que 3. Entonces $B_2$ no es $[3,n]$. $\square$

*Afirmación 3 (Lema de los bordes): ninguna $B=[2,4]\,\sigma\,[3,n]$ tiene continuación en $W_c$.* Usamos los umbrales 2 y 4.

Sea $a$ la cantidad de sueltas de $\sigma$ antes de $[0,1]$. Sea $m=c-7$ la cantidad de sueltas de $B$. Los prefijos propios no vacíos de $B$ son de dos clases:

- $P_j=\{2,4\}$ más $j$ sueltas, con $0\le j\le a$. Tiene $2+j$ letras, $u_2=0$ y $u_4=1$.
- $Q_j=\{0,1,2,4\}$ más $j$ sueltas, con $a\le j\le m$. Tiene $4+j$ letras, $u_2=2$ y $u_4=3$.

En $W_c$, las parejas $[0,4]$ y $[1,n]$ dan $u_2=1$ y $u_4=1$. La pareja $[2,3]$ da $u_2=0$ y $u_4=2$. Las sueltas dan 0.

Sea $E$ una disposición de $W_c$. Su segunda pareja ocupa los lugares $s-1$ y $s$. Vale $4\le s\le c-2$. $E_{s-1}$ no existe.

- *Si $s\le a+4$*, sea $j=s-4$. $P_j$ tiene $s-2$ letras. La regla (i) pide $u_2(E_{s-2})=0$ y $u_4(E_{s-2})\le1$. Pero $E_{s-2}$ contiene la primera pareja de $E$. Esa pareja da $u_2=1$ o $u_4=2$. La regla (ii) pide $E_{s-1}$, que no existe.
- *Si $s\ge a+5$*, sea $j=s-5$. Vale $j\le m$ porque $s\le c-2$. $Q_j$ tiene $s-1$ letras. La regla (i) pide $E_{s-1}$, que no existe. La regla (ii) pide $E_s\preceq Q_j\cup\{g\}$. Entonces $u_2(E_s)\ge2$ y $u_4(E_s)\ge3$. $E_s$ tiene exactamente dos parejas de $E$. Por $u_2\ge2$, son $[0,4]$ y $[1,n]$. Entonces $u_4(E_s)=2$. Es una contradicción.

En los dos casos, un prefijo de $B$ no tiene servidor en $E$. $\square$

*Prueba de la Proposición J₃.* Por la Afirmación 1, $C$ tiene continuación. Por las Afirmaciones 2 y 3, ninguna continuación de $C$ sigue. Entonces $C$ no tiene cadena: es una falla.

*La reducción está muerta.* $W_{c-2}$ no tiene parejas. Quitamos las genéricas y bajamos los rótulos. Queda $C^\circ=2\,0\,3\,4\,1$, con $W_6=\{0,1\}\{2,4\}\{3,5\}$ y $W_7=\{0,4\}\{1,5\}\{2,3\}$. $W_6$ no tiene sueltas. Entonces toda $B$ tiene prefijos de 2, 4 y 6 letras.

- $C^\circ_2=\{0,2\}$ se sirve por (i): $u_2(B_2)\le1$. Entonces $B_2$ no es $[0,1]$.
- $C^\circ_1=\{2\}$ se sirve por (ii): $u_3(B_2)\ge1$. Entonces $B_2$ no es $[3,5]$. Luego $B_2=\{2,4\}$.
- $C^\circ_3=\{0,2,3\}$ se sirve por (ii): $u_2(B_4)\ge1$. Luego $B_4=\{0,1,2,4\}$.
- $C^\circ_4=\{0,2,3,4\}$ pide (i) con $u_2(B_4)\le1$. Es falso. La regla (ii) pide $B_5$, que no existe. $\square$

*Controles (cómputo; parte 8 del control).*

- *Definición literal, $c$ de 8 a 10.* $B^0$ es continuación. $C$ tiene 2, 6 y 18 continuaciones, todas con la forma de la Afirmación 2. Las disposiciones con esa forma son 2, 6 y 24. Ninguna tiene continuación.
- *Búsqueda de un paso, $c$ de 8 a 13.* Las continuaciones de $C$ salen de la definición literal. Son 2, 6, 18, 60, 240 y 1200, todas con la forma. Las disposiciones con la forma son 2, 6, 24, 120, 720 y 5040. La búsqueda no da continuación a ninguna.
- *Motor de la vigésima nota, $c$ de 8 a 11.* Da a $C$ el estado de falla.
- *Solo los umbrales 2 y 3, $c$ de 8 a 13.* Toda $B$ que pasa esos umbrales tiene la forma. Es la Afirmación 2.
- *Solo los umbrales 2 y 4, $c$ de 8 a 11.* Ningún par $(B,E)$ con $B$ de la forma pasa esos umbrales. Son 240, 4320, 120 960 y 4 838 400 pares. Es la Afirmación 3.
- *Reducción.* $C^\circ$ no tiene continuación, por la definición literal.

*Lectura.*

- Las genéricas de la familia pesan más que toda letra de $L$. Las de la Proposición J de la vigésima nota pesan menos.
- La reducción está muerta. Entonces el Lema de reducción no ve esta falla.
- La familia tiene $|L|=5$ para todo $c\ge8$. Sin (b), una cota sobre $|L|$ no excluye fallas.
- De las genéricas, la prueba usa solo su lugar y que pesan más que 4. Usa además las letras de 0 a 4 y los lugares de las parejas.

*Antecedentes.*

- Es el análogo de la Proposición J de la vigésima nota, §4. Aquí el medio tiene tres parejas.
- La prueba sigue su método: la Regla de la pareja y umbrales.
- La Proposición I de la decimonovena nota, §3, es el caso de una pareja.
- La [revisión de Dos parejas en el medio](REVISION_DOS_PAREJAS_EN_EL_MEDIO.md), §4.9, ya da la ventana de $C^\circ$. Es $W_6=\{0,1\}\{2,4\}\{3,5\}$ y $W_7=\{0,4\}\{1,5\}\{2,3\}$, con $W_5$ sin parejas.
- Da ahí la falla $2\,0\,1\,3\,4$. Su única continuación es $[2\,4]\,[0\,1]\,[3\,5]$, y está muerta.
- Lo nuevo es la familia, con genéricas pesadas y todo $c\ge8$. También es nueva su prueba a mano. También es nuevo que su reducción está muerta.

### 2.3. Una hipótesis con solo fallas revividas

**Lema K₃(b) (reducción a mano, base por cómputo exacto).** Supongamos lo siguiente:

- $W_{c-1}$ y $W_c$ tienen exactamente tres parejas cada una;
- $W_{c-1}$ y $W_c$ son compatibles;
- vale (b);
- $|L|\le8$.

Sea $C$ una disposición de una palabra $W_{c-2}$. Supongamos que alguna reducción de $C$ tiene continuación. Entonces $C$ tiene cadena.

*Prueba.* Sea $C^\circ$ una reducción de $C$ con continuación. El Lema de reducción conserva las parejas, su orden de peso, la compatibilidad y $L$. Entonces vale (b) en la ventana de $C^\circ$. Esa ventana es final, con $c^\circ=|L|+2\le10$. Su medio tiene tres parejas: entonces $c^\circ\ge7$. El control recorre todas esas ventanas (partes 7 y 10). Con $c^\circ=7$ no hay ninguna. Con $c^\circ=8$ hay 450; con $c^\circ=9$, 6660; con $c^\circ=10$, 36 450. Ninguna tiene fallas. Entonces $C^\circ$ tiene cadena. Por el Lema de reducción, $C$ tiene cadena. $\square$

*La base con $c^\circ=10$ (parte 10).*

- Una falla pide una continuación $B$ sin continuación en $W_c$.
- Si toda $B$ de $W_{c-1}$ tiene continuación, ninguna lista es falla.
- La parte 10 mira todas las $B$ con una búsqueda de un paso. Son 26 244 000.
- Hay 33 416 sin continuación, en 3703 ventanas. El motor recorre esas 3703 ventanas: ninguna tiene fallas.
- La definición literal confirma la búsqueda en una ventana de cada 100. Son 262 800 disposiciones $B$.
- Confirma además tres ventanas con alguna $B$ sin continuación. Mira las 40 320 listas de cada una.
- *Dato de la revisión.* El revisor halló lo mismo con un programa propio (revisión, §5).

*Antecedente.* Es la parte (b) del Lema K de la vigésima nota, §3. Allí toda lista tiene continuación, por el Lema P, punto 1. Con tres parejas en el medio eso es falso. Casi todas las listas cerradas están muertas (§3.1). Por eso la hipótesis pide una reducción con continuación.

**Consecuencia K₃ (a mano sobre el Lema K₃(b)).** Sea $M$ un primer prefijo malo con cima $c$. Supongamos que la cima está en exactamente tres ternas. Supongamos que $c-1$ cierra exactamente tres. Supongamos (b) y $|L|\le8$ en la ventana de $M$. Sea $C$ la disposición de $W_{c-2}$ en una pila del prefijo $0,\dots,c-1$. Entonces $C$ es una falla revivida.

*Prueba.* Por «Por qué contamos fallas», $C$ es una falla. Supongamos que una reducción de $C$ tiene continuación. Por el Lema K₃(b), $C$ tiene cadena. Es una contradicción. Entonces toda reducción de $C$ está muerta. $\square$

*Alcance.*

- Por la Paridad, este tipo pide $c\ge10$.
- Con $c=10$, $L$ está en $\{0,\dots,7\}$: vale siempre $|L|\le8$. Entonces la Consecuencia K₃ cubre todo caso con $c=10$ y (b).
- Con $c\ge11$ y $|L|\le8$, hay al menos una letra $z\le c-3$ fuera de $L$. Es genérica después de partir $C$.

## 3. Datos

### 3.1. Casos finales

*Cota.* La decimoctava nota, §5.1, da $c-2\le2(i+j)$. Con $i=j=3$ queda $c\le14$.

| $c$ | ventanas finales | con (b) | con (c) | con falla | fallas |
|---|---|---|---|---|---|
| 7 | 120 | 0 | 0 | 9 | 316 |
| 8 | 9570 | 450 | 0 | 195 | 7340 |
| 9 | 122 850 | 6660 | 0 | 1909 | 136 512 |
| 10 | 604 800 | 36 450 | 0 | sin recorrer | sin recorrer |
| 11 | 1 398 600 | 95 850 | 0 | sin recorrer | sin recorrer |
| 12 | 1 634 850 | 126 720 | 103 950 | sin recorrer | sin recorrer |
| 13 | 935 550 | 80 640 | 311 850 | sin recorrer | sin recorrer |
| 14 | 207 900 | 19 530 | 207 900 | sin recorrer | sin recorrer |

- Las filas de $c=7$ y $c=8$ repiten la vigésima nota, §2 (parte 1).
- *Con $c=10$ y (b).* La parte 10 recorre las 36 450 ventanas finales con (b). Ninguna tiene fallas (§2.3). Las demás ventanas con $c\ge10$ quedan sin recorrer.
- *Listas cerradas.* Toda ventana de $c=7$ y de $c=8$ tiene listas cerradas. Son 6620 y 2 567 468. Están muertas 6304 y 2 560 128.
- *Forma con $c=7$.* Seis ventanas con falla tienen $\{0,1\}$ en el medio. Cada una tiene las mismas 36 fallas. Son las listas sin 0 ni 1 en una punta. Las otras tres ventanas tienen otra forma.
- La Proposición J de la vigésima nota pide algo parecido. Allí $y$ no va en una punta.
- *Autoprueba con $c=7$.* La búsqueda coincide con la definición literal. Lo mira en 54 000 disposiciones de $W_5$, con y sin parejas.

### 3.2. Rasgos de las ventanas con falla

Cada casilla da ventanas con falla sobre ventanas con el rasgo. «—» indica que ninguna ventana tiene el rasgo.

| rasgo | $c=7$ | $c=8$ | $c=9$ |
|---|---|---|---|
| (a) | — | — | 21 de 5400 |
| (b) | — | 0 de 450 | 0 de 6660 |
| (c) | — | — | — |
| (d) | — | 7 de 30 | 68 de 1440 |
| cima con separación 3 | 0 de 8 | 0 de 638 | 68 de 8190 |
| separaciones que suman 5 o 6 | — | 0 de 244 | 0 de 4066 |
| todas | 9 de 120 | 195 de 9570 | 1909 de 122 850 |

- Con $c=7$, las 120 ventanas tienen $n$ en el medio y en la cima. Ninguna tiene $g$ en la cima.
- La condición (c) pide doce letras distintas en las parejas. Aparece recién con $c=12$ (§3.1).
- Las separaciones que suman 5 o 6 no tienen fallas con $c\le9$. Es un dato, no un lema.

### 3.3. Partir una pareja del medio

Para cada falla, partimos cada pareja del medio por separado (§2.1). Las columnas cuentan las fallas según cuántas parejas, partidas, las dejan falla. Las demás parejas, partidas, les dan cadena.

| $c$ | fallas | ninguna | una | dos | tres |
|---|---|---|---|---|---|
| 7 | 316 | 72 | 244 | 0 | 0 |
| 8 | 7340 | 6560 | 636 | 144 | 0 |
| 9 | 136 512 | 104 920 | 17 992 | 13 600 | 0 |

- Partir nunca deja una falla muerta, como pide el §2.1.
- Con $c=8$ y $c=9$, la mayoría de las fallas gana cadena al partir cualquier pareja.
- *Ejemplo con $c=7$.* $W_6=\{0,2\}\{1,5\}\{3,4\}$, $W_7=\{0,5\}\{1,3\}\{2,4\}$ y $C=1\,2\,0\,3\,4$. Partir cualquiera de las tres parejas da cadena.
- *Lectura.* Una falla con tres parejas en el medio no suele ser falla con dos. Partir no lleva el caso a la vigésima nota.
- *Antecedente.* [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §9, da un dato de su revisor. Trata dos parejas en $W_c$. Ahí, partir una pareja de $W_{c-1}$ en una falla da siempre cadena, hasta $c=9$.
- Su [revisión](REVISION_DOS_PAREJAS_EN_EL_MEDIO.md), §4.11, da los casos: 48, 432 y 3456.
- Con tres parejas en $W_c$ el dato cambia. Con $c=7$, en 244 de las 316 fallas, partir una pareja las deja falla.
- Lo nuevo de esta sección son las cifras con tres parejas en $W_c$.

### 3.4. Genéricas en un mismo hueco

Agregamos $e$ genéricas en el hueco $h$. Quedan $h$ letras más livianas que ellas. Con $h=c-2$, las genéricas pesan más que toda letra de $L$. La ventana nueva *conserva fallas* si tiene al menos una lista falla.

- *Desde $c=7$ (9 ventanas con falla).* Con $h$ de 0 a 3 y una genérica, ninguna ventana conserva fallas. Con $h=4$ y $h=5$, las nueve conservan fallas con una, dos y tres genéricas.
- *Desde $c=8$ (195 ventanas con falla), una genérica.* Conservan fallas, según el hueco: $h=0$: 11; $h=1$: 33; $h=2$: 62; $h=3$: 73; $h=4$: 150; $h=5$: 183; $h=6$: 131.
- *Comparación.* Con dos parejas en el medio pasa lo contrario. Allí las livianas conservan fallas y las pesadas no: vigésima nota, §4, «Otras ventanas».

### 3.5. Fallas revividas

- *Sin (b), $c=8$.* Hay 720 ventanas no finales compatibles. Ninguna cumple (b). Hay fallas en 18 y fallas revividas en 15.
- Son revividas 376 de las 1086 listas falla. También 210 de las 344 disposiciones falla con una pareja en $W_6$.
- La primera falla revivida del registro es la de la Proposición J₃ con $c=8$.
- *Con (b), $c=9$.* Hay 3150 ventanas no finales compatibles con (b). Ninguna lista es falla. No recorrimos disposiciones con parejas.
- *Autoprueba.* Ninguna falla tiene una reducción con cadena, como pide el Lema de reducción.

### 3.6. Tres y cuatro pasos

Las cuatro palabras $W_{c-3},\dots,W_c$ son compatibles. $W_{c-1}$ y $W_c$ tienen tres parejas cada una. Con $c=7$ son 120 ventanas. Con $c=8$ son 10 290: 9570 finales y 720 no finales. $W_{c-3}$ y $W_{c-2}$ recorren toda palabra compatible.

| $c$ | parejas de $W_{c-2}$ | $C$ con continuación | fallas $C$ | $D$ con una continuación falla | excepciones |
|---|---|---|---|---|---|
| 7 | 0 | 8096 | 316 | 246 | 0 |
| 7 | 1 | 1892 | 60 | 214 | 0 |
| 8 | 0 | 4 649 904 | 8426 | 40 650 | 0 |
| 8 | 1 | 4 697 206 | 4862 | 97 306 | 0 |
| 8 | 2 | 823 656 | 434 | 17 424 | 130 |
| 8 | 3 | 15 444 | 0 | 0 | 0 |

*Antecedentes.* Las fallas de las filas de $c=7$ ya están publicadas.

- La vigésima nota, §2, da 316 fallas en las ventanas finales con $c=7$.
- La [revisión de Dos parejas en el medio](REVISION_DOS_PAREJAS_EN_EL_MEDIO.md), §4.9, da 376 fallas compatibles con $c=7$. Tienen tres parejas en el medio. La vigésima nota, §2, «Antecedente», repite la cifra.
- La [revisión de la vigésima nota](REVISION_TRES_TERNAS_DOS_EN_EL_MEDIO.md), H3, parte el 376. Son 316 sin parejas en $W_5$ y 60 con una.
- Lo nuevo son las demás columnas y las filas de $c=8$.

*Las 130 excepciones.* $W_5$ no tiene parejas y $W_6$ tiene dos. Hay 17 ventanas de cuatro palabras.

- En 16, $W_6$ es $\{0,5\}\{1,4\}$ o $\{0,4\}\{1,5\}$, y $W_7$ contiene $\{0,1\}$. Cada una tiene 8 excepciones.
- En la otra, $W_6=\{0,3\}\{1,4\}$, $W_7=\{1,2\}\{3,4\}\{5,6\}$ y $W_8=\{0,7\}\{1,5\}\{2,6\}$. Tiene 2.
- *Ejemplo.* $W_6=\{0,5\}\{1,4\}$, $W_7=\{0,1\}\{2,4\}\{3,5\}$ y $W_8=\{0,4\}\{1,5\}\{2,3\}$. Las excepciones son $0\,1\,2\,3\,4$, $0\,1\,3\,2\,4$, $1\,0\,2\,3\,4$, $1\,0\,3\,2\,4$ y esas cuatro listas al revés.
- La ventana de la Proposición J₃ con $c=8$ no tiene excepciones.

*Cuatro pasos.* Para cada una de las 17 ventanas, el control recorre toda palabra $W_4$ compatible. Hay 414 disposiciones $F$ de $W_4$ con una continuación que es excepción. Todas tienen cadena de cuatro pasos.

*Alcance.* Por la Paridad, este tipo no aparece con $c\le9$. Estos datos solo prueban el método.

## 4. Intentos fallidos

1. *Llevar el caso a dos parejas partiendo una pareja del medio (§3.3).* Falla. Con $c=8$ y $c=9$, la mayoría de las fallas gana cadena al partir cualquier pareja.
2. *«Con (b), toda disposición de $W_{c-1}$ tiene continuación».* Si valiera, con (b) no habría fallas. Vale con $c=8$: 450 ventanas y 10 800 disposiciones. Es falso con $c=9$: hay 72 disposiciones sin continuación, en 18 ventanas. Ejemplo: $W_8=\{0,1\}\{2,4\}\{3,5\}$, $W_9=\{3,6\}\{4,5\}\{7,8\}$ y $B=[3,5]\,7\,[0,1]\,[2,4]\,6$. El recorrido toma ventanas finales y no finales (parte 7).
3. *«Las genéricas livianas conservan fallas», como con dos parejas.* Es falso con $c=7$: con $h\le3$, ninguna ventana las conserva. Con $c=8$ y $h=0$, las conservan 11 de 195.
4. *«Una cima con separación 3 no tiene fallas».* Vale con $c=8$. Es falso con $c=9$: hay fallas en 68 de 8190 ventanas. Ejemplo: $W_8=\{0,2\}\{1,6\}\{3,7\}$, $W_9=\{0,1\}\{2,3\}\{4,5\}$ y $C=0\,1\,2\,3\,4\,5\,6$.
5. *«(d) excluye fallas», como en el Lema K.* Es falso: 7 de 30 ventanas con $c=8$. *«(a) excluye fallas».* Es falso: 21 de 5400 ventanas con $c=9$.
6. *La Afirmación 3 con cuatro prefijos fijos de $B$.* Probamos el primero, el último y los dos que rodean a $[0,1]$. Escapan 560 pares $(B,E)$ con $c=9$ y 22 304 con $c=10$. Pasa aun con todos los umbrales. La prueba final elige $P_j$ o $Q_j$ según $E$.

## 5. Qué dice y qué no dice

Dice:

- Con (b) y $|L|\le8$, la falla de un primer prefijo malo es revivida. Con $c=10$ y (b) vale siempre.
- Sin (b), hay fallas revividas para todo $c\ge8$, con $|L|=5$.
- Partir una pareja del medio no lleva el caso a dos parejas (dato, $c\le9$).

No dice:

- No descarta la cima en tres ternas con tres parejas en el medio.
- No trata (b) con $|L|\ge9$.
- No trata ventanas sin (b) con $c\ge10$, salvo la familia de la Proposición J₃.
- No descarta fallas revividas con (b). Con $c=9$ no hay ninguna en listas de ventanas no finales.
- La Proposición J₃ no da un sistema malo. Solo da fallas de dos pasos.
- No trata $W_{c-1}$ con cuatro parejas o más.
- No usa la Hipótesis U.
- No prueba la cima llena, la conjetura de Stanley ni la Conjetura A.

*Qué queda en un primer prefijo malo de este tipo.* Con (b) y $|L|\le8$ quedan solo fallas revividas. Sin (b), el método no descarta fallas. La Proposición J₃ da fallas revividas para todo $c\ge8$.

## 6. Dependencias

| Resultado | Dónde se usa | Estado |
|---|---|---|
| Lema de reducción (decimoctava nota, §5.1) | §2.3, §3.5 | a mano, con revisión por IA |
| Regla de la pareja (vigésima nota, §4) | §2.2 | a mano, con revisión por IA |
| «Por qué contamos fallas» (vigésima nota, §1) | §2.3 | a mano, párrafo de marco |
| Paridad con $c=7$ y $c=9$ (Diez puntos por capas, §5, punto 3; Proposición C10) | Alcance, §2.3, §3.6 | asistida por cómputo; su revisor obtuvo las mismas cifras con un programa propio |
| Paridad con $c=8$ (Diez puntos por capas, §5, punto 3; los 1674 sistemas malos mínimos de 9 puntos) | Alcance, §2.3, §3.6 | dato de listas; su revisor no repitió las listas |
| Partir una pareja de $B$ (Dos parejas en el medio, Hecho 1 y límite (f)) | §3.3 | a mano, con revisión por IA |
| Proposición J₃ | §3.5, §5 | a mano, con revisión por IA |
| Lema K₃(b) | §2.3 | reducción a mano, base por cómputo exacto con $c^\circ\le10$; con revisión por IA |
| Consecuencia K₃ | §5 | a mano sobre el Lema K₃(b), con revisión por IA |
| Datos del §3 | solo la base del Lema K₃(b) | cómputo; el revisor rehízo las cifras con un programa propio |

## 7. Programas

- [control_medio_triple.cpp](control_medio_triple.cpp). Un solo archivo, sin dependencias. Es determinista y usa 2 hilos.
- Copia sin cambios las líneas 25 a 226 de [control_medio_doble.cpp](control_medio_doble.cpp): motor, utilidades y definición literal.
- Compilar: `clang++ -O2 -std=c++17 -o control_medio_triple control_medio_triple.cpp`.
- Correr: `./control_medio_triple` hace las partes 1 a 10.
- `./control_medio_triple prueba` omite los casos finales y las revividas de $c=9$. Omite también los tres pasos con $c=8$. En la parte 10 recorre una ventana de cada 100.
- [medio_triple.log](medio_triple.log). Es la salida de una sola orden, con la versión publicada. Empieza con la orden de compilación. Termina con la salida de `/usr/bin/time -p`.
- El registro se rehízo entero después de la revisión, con la versión publicada.
- El control escribe J3 y K3 sin subíndice. Imprime una línea por excepción de tres pasos.
- *Tiempo de procesador.* La orden usó 657,07 s de usuario y 0,62 s de sistema. Tardó 332,63 s de reloj. La parte 3 usó 428,1 s y la parte 10, 143,2 s.

*Autopruebas.*

- Parte 1: las filas de la vigésima nota, §2, con $c=7$ y $c=8$. La comparación con la definición literal, con $c=7$.
- Partes 1 y 3: cada ventana enumera tantas listas falla como cuenta.
- Parte 5: partir una pareja del medio nunca deja una falla muerta.
- Parte 7: ninguna falla tiene una reducción con cadena. La búsqueda de un paso coincide con la definición literal, con $c=8$.
- Parte 8: los controles de la Proposición J₃.
- Parte 10: la cuenta de ventanas con (b) coincide con la parte 2. La búsqueda de un paso y el motor coinciden con la definición literal.
- La última línea dice si todos los controles dan OK. En el registro dan todos OK.

*Cómo decide.* El motor es el de la vigésima nota, §9. «Sin cadena» sale siempre de su búsqueda completa. La parte 8 usa además la definición literal y una búsqueda propia de un paso. La parte 10 decide «sin fallas» de dos modos. Si toda $B$ tiene continuación, la búsqueda de un paso alcanza. Si no, decide el motor.

## 8. Revisión

La revisión es de Claude Opus 5.5, otra instancia de IA. Está en [REVISION_TRES_TERNAS_TRES_EN_EL_MEDIO.md](REVISION_TRES_TERNAS_TRES_EN_EL_MEDIO.md). Su programa está en [revision_tres_ternas_tres_en_el_medio](revision_tres_ternas_tres_en_el_medio/).

- *Veredicto.* No halló errores graves ni contraejemplos. A su juicio, las pruebas a mano cierran.
- *Qué rehízo por cómputo.* Las cifras de la nota, con un programa propio. Coinciden todas.
- *Qué no cubrió.* Las pruebas de los resultados citados. Las listas de Diez puntos por capas. La definición literal completa con $c=9$.
- *Independencia.* Escribió su programa desde las definiciones. Abrió el registro al final. No corrió el control. El autor y el revisor son modelos de la misma empresa: sus errores pueden coincidir.

Hizo seis hallazgos: dos medios y cuatro menores.

| Hallazgo | Resumen | Estado |
|---|---|---|
| H1 (medio) | El hecho del §2.1 ya estaba publicado. | aplicado: Resumen, §1, §2.1 y §6; el hecho queda sin nombre propio |
| H2 (medio) | Faltaban tres antecedentes. | aplicado: §2.2, §3.3 y §3.6 |
| H3 (menor) | La Paridad mezclaba dos estados. | aplicado: §1 y §6 |
| H4 (menor) | «Al menos una genérica» era inexacto. | aplicado: §2.3 |
| H5 (menor) | El cierre del §5 decía más que la nota. | aplicado: §5 |
| H6 (menor) | Genéricas, «conservan fallas», umbrales, «corte» y «ventana». | aplicado: §1, §2.1, §2.2, §3.3, §3.4, §4, §7, control y registro |

*Después de la revisión.*

- El revisor dio un dato: con (b) y $c=10$ no hay fallas. La parte 10 del control lo confirma.
- Con la parte 10, el Lema K₃(b) vale con $|L|\le8$. La versión revisada pedía $|L|\le7$.
- La segunda vuelta de la revisión comprobó la parte 10 y el registro nuevo. Sus dos hallazgos menores se aplicaron.
- Las partes 1 a 9 dan las mismas cifras que el registro revisado. Cambian solo textos de las partes 5, 6 y 8, y los tiempos.
- La cabecera del control tiene dos líneas más. La copia de `control_medio_doble.cpp` pasa a las líneas 28 a 229.
- *Datos del revisor que la nota no usa.* Son los demás de su §5. Nadie los repitió.
