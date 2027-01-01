# Revisión del pegado por lotes

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Leí el pegado de [SUBSISTEMA](SUBSISTEMA.md) y su [variante por proyecciones](REVISION_SUBSISTEMA.md). El conteo por soportes y las dos juntas dan la serie y el cierre indicados. En el caso de Steiner, los rayos hacia el complemento tienen tamaño común. La cota para fijar el primer extremo de la cara de Q sale de las rectas secundarias en las primeras rondas de D′.

## Lema

Sea T cerrado por rectas. Sea Q su complemento, simple, de rango tres y con n puntos de peso w. En la contracción desde cada punto i de T, supongamos que Q tiene solo clases de uno o dos puntos. Escribamos m_i para la cantidad de pares. Supongamos que G_T tiene la proyección requerida en la escalera de truncación con orden J₀ dado. Sean r=min m_i y s=n−2 max m_i. Si la cantidad de puntos de T con peso menor que w es a lo sumo 2r+s, el pegado recibe la cara de G_T en el orden J₀. También vale si Q tiene rango dos y se toma G_Q vacío.

## Demostración

Escribamos W=nw, A para el peso total de T y M=max m_i. Para el perfil E_i usamos primero m_i−r pares, luego 2(M−m_i) clases sueltas. En todos los perfiles sigue el mismo sufijo de r pares y s clases sueltas. El prefijo pesa 2(M−r)w en cada perfil. Dentro de ese prefijo, el perfil de altura f_i difiere en −w de la escalera de clases sueltas justo en la primera mitad de cada par. Por eso, si m_j≥m_i, se tiene f_j≤f_i. Entre dos perfiles cualesquiera la diferencia de altura en valor absoluto es a lo sumo w.

En el prefijo usamos el orden J′ con los puntos de peso menor que w primero, por m_i creciente, y los demás en su orden relativo en J₀. En la junta vertical de i a j alcanza f_j≤f_i+a_j, donde a_j es el peso de j. Si j es chico, lo da el orden creciente de m_i. En otro caso lo da a_j≥w. Cuando el prefijo de perfiles queda vacío, todos los perfiles coinciden y usamos J₀ en toda la pieza.

Al entrar en una clase común de ancho d, la altura del perfil cae exactamente d. En la primera junta común también vale esto, pues justo antes todos los perfiles tenían altura W−2(M−r)w. Podemos cambiar el orden vertical π a π′ en esa junta si g_{π′}(z)−g_π(z)≤d. Acá g_π(z)=A−P_π(z) y P_π(z) es el extremo derecho del tramo que contiene z.

En cada junta común, mantenemos un prefijo U de chicos pendientes, tomamos un lote final B de los chicos pendientes y lo mezclamos con el sufijo σ en el orden relativo de J₀. El sufijo ya incluía los grandes y los chicos procesados. Escribamos u y b para los pesos de U y B. El nuevo extremo derecho satisface P_{π′}(z)≥P_π(z)−b en todo z. En U no cambia. En el viejo tramo de B, P_π(z)≤u+b y P_{π′}(z)≥u+1. Para z en el viejo tramo j de σ, el tramo j empieza en el nuevo orden a más tardar donde empezaba antes, porque solo puede tener delante hasta b de peso de B. Luego P_{π′}(z)≥u+S_j=P_π(z)−b, donde S_j es el peso acumulado de σ hasta j inclusive. Esto prueba la cota buscada si b≤d. Cada clase común admite un chico por unidad w de su ancho. El conteo del lema alcanza para procesarlos a todos y restaurar J₀.

La serie de la franja de una clase común de ancho d, comienzo x₀ y altura F es
$$
Y^{x_0}[d]\bigl([A][F]+Y^F H_J\bigr).
$$
En cada sección transversal se ve un rectángulo de altura F seguido de la escalera de truncación trasladada. La serie H_J depende del multiconjunto de pesos. Por tanto la modificación conserva la serie ya calculada con J′ fijo. Un maximal central debe estar en el extremo derecho de su clase horizontal y en el extremo del tramo vertical de su orden local. Se tiene x+f_i(x)=W−1 y z+g_π(z)=A−1 en esos extremos. Su grado es W+A−3.

Para la junta con G_Q, elegimos una realización unitaria de Q y dilatamos cada coordenada por bloques de ancho w. En la proyección bidimensional unitaria, x+y≤n−3. El intervalo de cortes candidatos de x+1 a n−y−1 incluye al menos dos enteros consecutivos. Toda escalera de clases unitarias de tamaños uno y dos contiene un corte en ese intervalo. Al dilatar, la proyección entra en cualquiera de los E_i. En la otra junta el último x tiene perfil cero y el orden es J₀, que por hipótesis recibe G_T.

La cara saliente en x=0 queda en la truncación que usa el primer orden vertical de la construcción, seguido por los puntos de Q. Debajo de z=A la altura está acotada por W+g_π(z). Encima de z=A se usa la cota unitaria por grado para G_Q, preservada por la dilatación. Así el resultado puede alimentar otro pegado cuando se acepta ese orden saliente.
