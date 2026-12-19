# Anclas emparejadas con letras de peso inferior

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

Se resuelve una operación local para incorporar el tipo $AAi$ en PAQUETES. La regla de transportar una pareja con una suelta al lado se desarrolló en diálogo entre dos instancias de Codex. La disponibilidad de los turnos y la realización de multiplicidades se prueban en [Todos los tipos](TODOS_LOS_TIPOS.md), §§5 a 9.

## 1. Hipótesis y dos direcciones

La letra nueva de cada paso pesa $w$. Todos los bloques tienen masas en $(0,2w]$. En la zona izquierda trabajamos con **pasos derechos**. Son pasos en los que la nueva letra se incorpora más a la derecha. En la zona, de masa constante, cada corte antiguo $c$ debe servirse con un corte nuevo en $[c,c+w]$. En la zona derecha se refleja el argumento. Si la incorporación está en el medio, la zona derecha se traslada en $w$ y basta una diferencia local en $[-w,0]$. Invertir listas de igual masa intercambia los dos signos. Las operaciones en las dos zonas pueden compartir los pasos centrales. En el medio la inserción debe ser lícita. Puede ser la formación de una pareja con una suelta en su sitio, pues conserva el orden de letras.

Una *ancla* es una letra suelta de peso $x\in(0,w]$ que durante su activación recibe una letra de peso $w$ y desde ese paso forma un bloque de masa $U=w+x$. La activación dura un paso, y el bloque queda emparejado hasta la salida de clase. Las anclas de un mismo lado son todas iguales en peso. Sus compañeros tienen el mismo color. En las filas de la construcción admitimos cambiar los nombres de letras de igual color, como en el argumento virtual de PAQUETES.

## 2. Extracción y uso de las anclas

En un paso derecho se puede llevar una suelta $x$ a la izquierda a través de cualquier número de bloques. Al pasar de $v_1\cdots v_k\,x$ a $x\,v_1\cdots v_k$, los cortes tras los $v_i$ se encuentran $x$ más a la derecha. Se incluyen los casos de empate y de lista vacía.

Con $C$ anclas en la zona izquierda, tras a lo sumo $C$ pasos derechos se pueden tener todas en el extremo izquierdo global. Hasta la fase final activamos $C-1$ de ellas, una por vez, empezando por la última de las sueltas extraídas. Cada activación desplaza en $w$ todos los bloques posteriores. Sirve por tanto de paso izquierdo para mover el resto de la fila, aunque la nueva letra ya esté emparejada. La zona exterior de las anclas pasa de $x^C$ a $x\,U^{C-1}$. El exponente cuenta repeticiones de bloques. Entre activaciones no se interrumpe la pareja. Esto permite activaciones en cambios de perfil si todas las parejas correspondientes se conservan entre esos perfiles y las sueltas ausentes no tienen otro destino en ellos.

## 3. Transporte hacia la derecha con una suelta auxiliar

En un paso derecho se permite el cambio de bloques $u,v\to v,u$ si $v\le w$ o $u\le v\le u+w$. En el primer caso el corte $u$ usa el total. En el segundo usa $v$. En particular una suelta $x$ puede moverse en ambas direcciones entre bloques de masa a lo sumo $U$.

El siguiente cambio usa a lo sumo cuatro pasos derechos. Desplaza la sucesión $U,x$ a través de un bloque arbitrario $v$, dejando $v,U,x$.

- Si $v\ge U$, pasamos de $U,x,v$ a $v,x,U$. Los dos cortes correspondientes aumentan en $v-U\in[0,w]$. Luego permutamos $x,U$.
- Si $v\le w$, pasamos de $U,x,v$ a $U,v,x$ y después a $v,U,x$.
- Si $w<v<U$, pasamos de $U,x,v$ a $U,v,x$, luego a $x,v,U$, luego a $v,x,U$ y por fin a $v,U,x$. En el paso central de $U,v,x$ a $x,v,U$ el corte $U$ usa $x+v$, con diferencia $v-w$. El corte $U+v$ usa el total, con diferencia $x$. Todo lo demás son permutaciones admitidas.

La pareja nunca se abre. Si se usa otro nombre para la letra de peso $x$ en el paso central, basta permutar los dos bloques completos en vez de cambiar los nombres.

## 4. Vuelta a una disposición prescrita

Sea $Z$ la lista objetivo en la zona izquierda, con $C$ lugares marcados para las anclas activadas, todos de masa $U$. Sea $Q$ el prefijo de $Z$ anterior al primer lugar marcado. Descomponemos su lista de bloques en dos sublistas, manteniendo el orden relativo en cada una.

- $L$ contiene las masas $v$ con $w<v<U$.
- $G$ contiene las demás.

La preparación requiere la lista que resulta de $Z$ al borrar los lugares marcados y sustituir $Q$ por $L,G$. Si el primer lugar marcado pertenece al primer paquete, únicamente se ha modificado el orden objetivo dentro de ese paquete. Por tanto esa preparación se realiza en paralelo para todos los paquetes con las transposiciones de PAQUETES, una vez que estén disponibles las demás letras de esta zona. La construcción no necesita reunir los $L$ de paquetes diferentes. Si todavía faltan letras que llegarán después del transporte, se usa el objetivo restringido a las presentes. Las ausentes entrarán al final de la etapa por el orden maestro.

Arrancamos con $x,U^{C-1}$ seguidos de la lista preparada. Por pasos derechos desplazamos $x$ a la derecha de las $C-1$ parejas. Tenemos $U^{C-1},x$ y la lista preparada.

Colocamos los bloques marcados de derecha a izquierda, salvo el más izquierdo. Movemos la pareja más a la derecha que sigue en la zona de espera, junto a la suelta $x$ situada inmediatamente después, por los bloques ordinarios necesarios del §3. Cada operación preserva el orden de esos bloques. Al alcanzar el hueco, dejamos allí la pareja y devolvemos $x$ en un solo paso a la posición posterior a la pareja que sigue esperando, por §2. Si ya no queda ninguna pareja esperando, devolvemos $x$ al extremo izquierdo. Cuando dos huecos son contiguos no se necesita atravesar ningún bloque ordinario entre ellos. El procedimiento también vale con $C=1$, omitiendo el transporte.

Ahora la lista empieza por $x,L,G$. Como $v\in L$ implica $x<v\le x+w$, pasamos la suelta a través de $L$ en pasos derechos. En el siguiente paso activamos la última ancla en su sitio. Basta añadir su nueva letra de peso $w$ y fusionarla allí con $x$. La lista empieza ahora por $L,U,G$. Cada bloque de $G$ avanza a la izquierda por las parejas de las listas $L,U$ que deba cruzar hasta restablecer $Q,U$. En efecto, cada masa de $G$ es a lo sumo $w$ o bien es al menos $U$ y excede a cada masa de $L,U$ en a lo sumo $w$. Al intercalar establemente se respeta el orden interno de cada lista. Queda exactamente $Z$.

Si $N$ acota los bloques de la zona contando las anclas en todo momento y $C\le N$, bastan $N$ pasos derechos para la extracción y, al final, $10(N+1)^2$ pasos derechos y una activación. En efecto, se usan a lo sumo $C$ pasos para mover la auxiliar por las parejas, $4CN+C$ para transportarlas y devolver la auxiliar, $N$ para atravesar $L$ y $N^2$ para la mezcla final. La activación puede hacerse en un paso reservado sin permutar nada en la otra zona. Las pausas son lícitas.

## 5. Reservas para varias clases

Si hay un número no acotado de paquetes disponibles con una plaza permanente del tipo requerido por clase y cada paquete tiene tamaño a lo sumo $K$, se pueden escoger $C$ grupos iniciales y $C$ finales, cada grupo de a lo sumo $r$ paquetes, con una plaza de cada tipo por grupo. Basta tomar un paquete por clase y por grupo salvo cuando ya se cubrió el tipo dentro de ese grupo. Por ejemplo, $2r C$ paquetes disponibles por clase son suficientes aun si los conjuntos candidatos se superponen. En todo momento anterior a la última elección se han empleado menos de $2r C$ paquetes. La cota de tamaño de un grupo es $rK$, independiente de $C$. El número de pasos de permutación por grupos paralelos se puede fijar en $2(rK)^2$ antes de decidir $C$. La primera ancla exigida en §4 está en el primer grupo visto desde el extremo correspondiente.

En la aplicación se deben excluir de esos grupos las excepciones de perfil que no sean estables y resolver la asignación de turnos. El criterio es local y no asume que una llegada intermedia sin preparar sirva en un cambio de perfil.

La [revisión del transporte](REVISION_TODOS_B.md) y las [otras revisiones de la prueba](TODOS_LOS_TIPOS.md#11-corolario-controles-y-revisión) incluyen estas operaciones. El [control](control_todos_los_tipos.py) realiza la vuelta a disposiciones de ejemplo.
