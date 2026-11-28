# Cuatro clases dobles y segunda masa de recta hasta cinco

**Teorema.** Sean cuatro clases dobles y unitarias las demás clases del dual.
Si la segunda masa de recta es hasta cinco, su vector admite un ideal puro.
Las intersecciones y la longitud de la recta principal son arbitrarias.
También vale la dilatación común.

Usamos primero la [reducción para cuatro dobles](CUATRO_DOBLES_Y_RECTAS_PURAS.md).
Apartamos $K\le6$ por el [teorema de masa seis](../local/MASA_SEIS_COMPLETA.md).
Apartamos hasta nueve clases por la [clasificación de nueve puntos](../local/NUEVE_CON_CUATRO_COLINEALES.md).
Así, $A$ es la única recta máxima y tiene masa $K\ge7$.
La masa secundaria máxima es $M=J+2$. En los casos pendientes $3\le M\le5$.
En efecto una secundaria de masa dos no aporta ninguna etiqueta.
La construcción con todas las composiciones unitarias realiza entonces el numerador.

## Clasificación de las secundarias

Los cuatro dobles están en una recta, en una triple y tres pares, o en seis pares.
Designemos por $D$ este conjunto de rectas de su restricción.
Así $\Delta=\sum_{L\in D}(|L\cap D_0|-1)$ vale $3,5,6$, respectivamente, para los cuatro dobles $D_0$.
Elegimos los $a$ dobles de $A$. Si hay dos o más, deben formar una recta de la restricción.
Pongamos $G=K-2a$ y $U=V-G$. Son los unitarios interiores y exteriores a $A$.

Suprimamos $A$. Una secundaria con dos o más dobles tiene dos dobles exactamente.
Para $M\le4$ no recibe ningún unitario. Para $M=5$ recibe a lo sumo uno.
Si $M=3$, no existe esa secundaria.
Probamos ambas posibilidades en cada recta de dos dobles cuando $M=5$.
Sean $z$ las secundarias marcadas con un unitario y $t_p$ su cantidad incidentes en $p$.
Para cada doble, quedan $n_p=U-t_p$ unitarios si pertenece a $A$.
En otro caso quedan $n_p=V-t_p$.
Las secantes con ese único doble particionan los $n_p$ unitarios en grupos.
Los tamaños van de uno a $M-2$.

Las puras secundarias de tamaño $i$ se cuentan mediante $v_i$, para $2\le i\le M$.
Sus cantidades suman $e-[a=0]$.
Si $A$ es mixta, su mayor tamaño debe coincidir con la altura pura $H$.
El valor cero representa la familia pura vacía.

## Reparto de grupos

Para $M=5$, asociemos a $p$ los números $u_p,v_p$ de grupos de tamaño dos y tres.
Valen $2u_p+3v_p\le n_p$. Quedan $n_p-2u_p-3v_p$ grupos individuales.
Los puntos de una pura máxima requieren grupos diferentes.
Ya fueron retirados hasta $t_p+[p\in A,\ G>0]$ de esos grupos.
Si $p$ es exterior, los $G$ puntos unitarios de $A$ también requieren grupos distintos.
Por tanto el número $n_p-u_p-2v_p$ debe alcanzar ambos mínimos correspondientes.
Probamos todos los $u_p,v_p$ enteros admisibles y sumamos sobre los cuatro $p$.
Una tabla booleana registra todas las sumas $(u,v)=(\sum_pu_p,\sum_pv_p)$.
Empieza con $(0,0)$. En cada paso suma cada pareja local a cada estado anterior.
Una inducción inmediata conserva todas las configuraciones efectivas.
El [programa](cuatro_segunda_masa_cinco.cpp) usa una máscara por $v$.
Aquí $2V<64$ por la tabla finita, y $u\le2V$, así entran todos los bits necesarios.

La cuenta exacta de parejas de unitarios exige
$$u+3v=\binom V2-\binom G2-\sum_{i=2}^M\binom i2 v_i.$$
Una secundaria con dos dobles no contiene parejas de unitarios.
Hay exactamente $GU$ parejas cruzadas respecto a $A$.
Las puras secundarias aportan a lo sumo $\sum(i-1)v_i$.
Los grupos por dobles exteriores aportan a lo sumo $u+2v$.
En un lápiz exterior son también hasta $\min(n_p,2G,2U)$.
En efecto, cada grupo contiene hasta un unitario de $A$ y hasta dos exteriores adicionales.
Estas desigualdades dan filtros necesarios.

El histograma de masas tres, cuatro y cinco queda determinado.
A los $v_i$ se suman los grupos individuales en masa tres, dobles en cuatro y triples en cinco.
Las secundarias con dos dobles suman en masa cuatro; las $z$ marcadas suman en cinco en su lugar.
Se exige al menos una secundaria de masa $M$.
Las permutaciones de dobles dentro y fuera de $A$ conservan todas estas cuentas.
Eliminarlas por las listas ordenadas de $t_p$ no elimina ningún histograma.

Para $M\le4$ se fija $v=0$ y $t_p=0$.
Sólo se busca la cantidad total $u$ mediante la misma ecuación de parejas.
Un doble interior admite hasta $\min(\lfloor U/2\rfloor,U-\max(0,H-[G>0]))$ parejas.
Un doble exterior admite hasta $\min(\lfloor V/2\rfloor,V-\max(H,G))$.
Para masa secundaria tres no se permiten parejas.
Los grupos exteriores que cruzan son hasta $(4-a)\min(G,U,\text{capacidad exterior})$.
El [primer programa](cuatro_segunda_masa_cuatro.py) conserva toda incidencia efectiva.

## Certificados

El programa intenta cadenas, con controles completos de demandas y capacidades.
Para cada histograma todavía sin cadenas se suministran todos los monomios maximales.
El grado común es $W-3$ para $W=k+K$.
Contar sus divisores de cada grado da el vector exacto.

| Segunda masa | Histogramas | Con cadenas | Con generadores explícitos | Divisores contados |
|---|---:|---:|---:|---:|
| Tres o cuatro | 772 | 663 | 109 | 49.329 |
| Cinco | 52.382 | 49.289 | 3.093 | 2.497.423 |

En estos grados, las correcciones puntuales de peso dos todavía no intervienen.
Así el vector objetivo depende sólo de $K,W$ y las cantidades $n_s$ de secundarias.
Su coeficiente de grado $d$ cuenta $\binom{d+2}2$ menos las contribuciones de recta.
Una recta de masa $s$ resta $\binom{d-W+s+2}2$ cuando $d\ge W-s$, y cero antes.
La [verificación por divisores](verificar_histogramas_cortos.py) comprobó exactamente esas igualdades.
Las dos búsquedas se agotaron; todos los histogramas recibieron certificado. $\square$

[Primer inventario](cuatro_perfiles_bajos.log) · [Segundo inventario](cuatro_perfiles_cinco.log)
· [109 ideales](cuatro_ideales_masa_cuatro.dat.gz) · [3.093 ideales](cuatro_ideales_cinco.dat.gz).
La [reproducción](reproducir_cuatro_masas_cortas.py) requiere Python y un compilador de C++17.

Para masa hasta cuatro, el [segundo lector](../hall/rev_perfiles_cuatro_pesos.py) reconstruyó los 772 histogramas.
También resolvió los 663 casos de cadenas con un algoritmo diferente sobre umbrales. [Registro](../hall/rev_perfiles_cuatro_pesos.log)

Para masa cinco, la [segunda enumeración](../local/rev_cuatro_rectas_cinco.cpp) volvió a obtener 52.382 histogramas.
El [control de ápices](../local/rev_apices_cuatro_cinco.py) comprueba los 3.093 ideales y 139.165 maximales.
Incluye además 388 geometrías efectivas. [Enumeración](../local/rev_cuatro_rectas_cinco.log) · [Divisores](../local/rev_apices_cuatro_cinco.log)
