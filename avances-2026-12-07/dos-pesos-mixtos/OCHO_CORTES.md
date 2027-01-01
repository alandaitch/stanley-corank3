# Clasificación del orden por peso en ocho puntos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado asistido por cómputo

Tomamos un sistema de ternas en $0,\dots,7$ y pesos reales $0<a_0\le\cdots\le a_6$. El último peso es libre. Pedimos ventanas compatibles para todas las transiciones del orden dado. Con pesos enteros positivos es el criterio de pila anidada de [la raíz, §4](../../RESULTADO.md).

Llamamos **filas** a los tres sistemas de [Fano y cortes](FANO_CORTES.md), §1, y los mismos sin la terna que termina en 3. En una restricción a siete puntos, los numeramos localmente de 0 a 6 conservando el orden.

**Teorema.** Hay tres casos disjuntos.

- Si los primeros siete puntos inducen una fila, hay pila si y solo si se cumple (1) de Fano y cortes en esa fila.
- Si los últimos siete puntos inducen una fila, hay pila si y solo si se cumple alguna de las seis condiciones de §2.
- En todo otro caso hay pila para cualquier elección de los pesos indicados.

Los dos primeros casos tienen 15 sistemas cada uno. En cada uno de esos 30 sistemas hay pesos para los que falla el orden. Los demás 231 547 sistemas admiten el orden siempre.

Una fila completa ocupa todos los pares. En la incompleta solo quedan libres los tres pares de la terna suprimida. Luego, en cada extremo, por cada fila completa hay una posibilidad y por cada incompleta hay cuatro. En el primer caso la cima cierra a lo sumo una terna. Basta aplicar el [Hecho 8 del puente](DOMINANCIA_DE_UN_LADO.md) y restringir en sentido contrario. Para el segundo caso las tres últimas palabras conservan la letra de peso $a_0$ suelta. La prueba local sigue abajo y el §3 da el control completo.

**Ejemplo a mano.** Las ternas $125,134,167,236,247,357,456$ dan la segunda fila completa al omitir el punto aislado $0$. Con los pesos $1,7,8,10,12,13,14,15$ tenemos $q=23$, $H=S=25$, $x=10$, $l=7$, $d=8$, $r=12$, $u=1$. Fallan las seis condiciones. Los siete primeros sí admiten pila por la clasificación anterior. El primer prefijo malo tiene ocho puntos y la cima deja una letra suelta. Reduce de diez a ocho el tamaño del ejemplo de [Último punto libre, §4](ULTIMO_PUNTO_LIBRE.md). Siete no alcanza para una cima no llena por la clasificación de Fano y cortes. La restricción pesada de [Pegados, §3](PEGADOS_Y_DOMINANCIA.md) ya permite producir este fenómeno separando escalas. La pregunta de paridad de la dominancia de un lado sigue abierta.

## 2. Tres palabras con una letra liviana. Prueba a mano

Usamos las tres filas de FANO_CORTES. Escribimos las letras por sus pesos y distinguimos letras aun con empates. Ponemos $r=a_3$, $s=a_4$, $g=a_5$, $B=l+d$, $C=x+d$, $H=r+s$, $S=C+l$, $T=l+g$. Las otras dos parejas finales tienen masas $P$ y $R$ con $P=x+s$, $R=d+r$ y $P+R=C+H$. Sea $q=\max(T,P,R)$. Sea $u>0$ a lo sumo el peso de cualquier letra. Tenemos $l\le x\le r\le s\le g$ y $d\le r$.

Las tres últimas palabras tienen bloques de masas $(B,r,x,u)$, $(C,H,l,u)$ y $(T,P,R,u)$. Sus transiciones tienen ventanas de anchos $s$ y $g$.

**Proposición.** Las tres palabras admiten disposiciones compatibles si y solo si se cumple al menos una de estas condiciones.

1. $q+u\ge H$.
2. $q\ge S$.
3. $x=l$.
4. $d+u\ge r$.
5. $x=l+u$.
6. $x<l+u$ y $r+u\le C$.

**Necesidad.** Supongamos que las primeras cuatro fallan. Entonces $g<C$ por $T<S$. Además $P,R>C+u$ por $P+R=C+H$ y $q+u<H$. Como $P,R<S$, resulta $l>u$. De $T+u<H$ y $g\ge s$ sale $l+u<r$. Una pareja entre $P,R$ pesa al menos $x+r$, luego $x+r<S$ y $d>r-l>u$.

La segunda palabra no empieza por $H$. Todo corte de la tercera con a lo sumo una pareja pesa menos que $H$. Con dos o más parejas pesa al menos $S+H+g-q>H+g$. Tampoco empieza por $u,H$. Para servir $u$ la tercera tendría que comenzar por $u$, porque las tres parejas pesan más que $u+g$. Se repite la obstrucción desplazada en $u$.

Por inversión, $H$ está entre $C$ y $l$, con $C$ antes. El corte previo a $H$ pesa $G=C$ o $G=C+u$. Ningún corte de la primera palabra puede caer en $(G,G+r)$, pues no alcanzaría $G+H$ en su ventana. Un bloque debe saltar desde a lo sumo $G$ hasta al menos $G+r$.

- Si el bloque es $r$ (intercambiamos $r,x$ si empatan), debe partir exactamente de $G$. Entre los subconjuntos de $B,x,u$ solo puede darlo $B+u$. En efecto, $B<C$, $x+u<C$ y $B+x>C+u$. Entonces $G=C$ y $x=l+u$.
- Si es $B$, antes debe estar $r$, pues $B+x+u=C+l+u<C+r$. No puede precederlo también $x$, pues $r+x>C+u$. El punto de partida $r$ no alcanza por $B<C$. Queda $r+u$. Para saltar se necesita $B+u\ge G$, luego $G=C$, $x\le l+u$ y $r+u\le C$.

**Suficiencia.** En la tabla $M$ es una pareja máxima. Para la fila 1 elegimos otra pareja $F$ con peso a lo sumo $T$. Se puede tomar $T$ si $M$ es otra. En la fila 2 elegimos cualquier otra pareja $F$. La restante es $E$.

| Condición | Primera | Segunda | Tercera |
|---|---|---|---|
| 1 | r x B u | H C u l | u M E F |
| 2 | r u x B | H l u C | F E M u |
| 3 | B r x u | C H u l | P R u T |
| 4 | r x B u | C u H l | u P R T |
| 5 | B u r x | C H u l | P R u T |
| 6 | r u B x | C H u l | P R u T |

Servidores por número de bloque, en orden de cortes propios.

| Condición | Primera transición | Segunda transición |
|---|---|---|
| 1 | 1,1,2 | 2,3,3 |
| 2 | 1,1,3 | 2,2,2 |
| 3 | 1,2,2 | 1,2,3 |
| 4 | 1,2,3 | 2,2,3 |
| 5 | 1,1,2 | 1,2,3 |
| 6 | 1,1,2 | 1,2,3 |

Para comprobar la fila 1 se usa $l+u\le F\le T$. Para la 2 se usa $S\le q\le C+g-u$. Las últimas cuatro usan $C\le P\le C+g-u$ y $P+R=C+H$. Todas se verifican sumando.

Si $u$ es aislada en el sistema de ocho puntos, la necesidad y la suficiencia siguen valiendo para la pila entera. En las filas completas la palabra previa ordena $d,[lx],u$ cuando $u$ termina la primera palabra de la tabla y $d,u,[lx]$ cuando ocupa el segundo puesto. En ambos casos los cortes uno y dos se sirven en uno y tres o en uno y dos, respectivamente. Si se omite la terna por $l,x,3$, se abre la primera palabra de la tabla y se borra la letra de peso $r$. Las demás palabras anteriores se obtienen abriendo y borrando la letra de mayor rótulo en cada paso, como en FANO_CORTES §3.

La [revisión independiente por IA](REVISION_OCHO_CORTES.md) da las 36 diferencias de las tablas y completa el arranque a mano cuando $u$ está en una terna de la fila ampliada. Así se cubren los 15 sistemas finales.

## 3. Verificación de la clasificación

El [control](control_ocho_cortes.py) repite el recorrido de todos los sistemas de ocho puntos sin leer listas externas. Basta elegir cada subconjunto de ternas sin repetir un par. El programa separa los que admiten pila de dominancia de dos lados en el orden puro, según [Pegados, §6 y §9](PEGADOS_Y_DOMINANCIA.md). Por el Lema 5 de la raíz estos sirven con cualquier peso ordenado. Verifica en el recorrido que ninguna fila quede en ese grupo y que no se den los dos tipos de fila a la vez.

Para los 97 restantes se aplica la recurrencia de [Fano y cortes, §3](FANO_CORTES.md). Cada disposición recibe la disyunción sobre las anteriores alcanzables que sirven todos sus cortes anteriores. Para cada uno de esos cortes vale la disyunción de los cortes nuevos en su ventana. Los extremos se sirven solos y no pueden servir cortes propios. Si la cima cierra a lo sumo una terna se omite por el Hecho 8. Se usan máscaras de subconjuntos y se reutilizan fórmulas de prefijos iguales.

El [registro](control_ocho_cortes.log) da 97 diferencias lógicas insatisfacibles en aritmética lineal real exacta. Para cada una de las 30 filas se verifica además que el criterio puede fallar. Se reproduce con `python3 -B control_ocho_cortes.py`. La revisión repitió el recorrido en sentido inverso mediante intervalos prohibidos. El alcance es el orden indicado. Para orden libre ya existía el Teorema 2 de la raíz.
