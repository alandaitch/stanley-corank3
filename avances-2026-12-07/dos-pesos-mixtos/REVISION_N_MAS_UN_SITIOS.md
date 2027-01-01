# Revisión de Un sitio más que puntos de la base

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Verifiqué [Un sitio más](N_MAS_UN_SITIOS.md) a mano, sin consultar programas del autor. Tomé como antecedente [Sitios unitarios](SITIOS_UNITARIOS.md) y revisé sus usos en las dos construcciones.

## Ronda 1. Inventario e indicadores

Una fila de $k$ adherencias exige $k$ sitios distintos por la hipótesis de coloración. La geometría da $k+2p\le n$ si hay $p$ parejas ordinarias, pues los rayos de esa fila son disjuntos. Con $n+1$ sitios existe siempre al menos un sitio libre de adherencia. El primero cambia de indicador uno a cero. Solo se omite la unidad de ese sitio y se presentan sus centros inactivos si los hay.

Cada una de las $p$ parejas usa dos de los $n-k$ sitios libres restantes. Al escribirla en el primero se abre un exceso uno hasta el segundo. Esos tramos no se solapan porque se agrupa en orden de los sitios libres. Los sitios intermedios requeridos por adherencias conservan el exceso y su inventario de una unidad adherida. El estado final es cero y al sumar las contribuciones locales $1+R-L$ se obtiene exactamente $n$. Esto también cubre $k=n$, $k=0$ y $n=1$.

## Ronda 2. Signos y extremos

Escribí $c$ para la capacidad nominal del sitio y $u,v$ para las sumas de capacidades antes y después de él. En ambos enunciados $u+c+v=n+1$. En lectura directa, las unidades antes de él suman $u-1+L$. En lectura inversa,
$$
 n-(u+c-1+R)=v-R=v-1+(1-R).
$$
Así el indicador izquierdo invertido es $1-R$ y el derecho $1-L$. Al escoger el sentido en que la nueva letra de centro no se coloca antes del sitio, se conservan las masas de los centros precedentes. En consecuencia hay una constante común $C$ tal que el sitio comienza en $C+L$ y termina en $C+S+c+R$ para la masa $S$ de sus centros presentes. Incluso si la constante es negativa en el borde inicial, el comienzo real es no negativo porque el primer indicador es uno.

Para $c=1$ las zonas de la prueba de Sitios unitarios siguen siendo las mismas. Solo importan esas dos coordenadas, la separación mínima de una unidad y los tipos de bloques de la lista exterior. No se ha usado que el exceso inicial fuera cero para las comparaciones locales. La inversión complementa los avances respecto del peso que entra. Un sitio sin unidades puede tener centros, y si ni siquiera tiene centros sigue dando un corte en su posición de masa.

## Ronda 3. Capacidad cero y prueba por filas

Con capacidad nominal cero el aporte es $R-L$. El estado $10$ es imposible y los únicos positivos son $01$, con una unidad. Si es una adherencia y su centro pesa $b$ en la escala normalizada, la zona de la pareja colocada primera va de $C$ a $C+b+1-W$ con extremos excluidos. Como $b\le W$, es vacía o está dentro de $(C,C+1)$. En la fila vieja el sitio empezaba en $C$ o en $C+1$ y todo bloque pesaba al menos uno. Esto descarta un corte viejo en la zona, aunque sea un corte de un sitio vecino. El estado $01$ no cambia al invertir. Las letras sueltas no requieren nada más y los inventarios vacíos no afectan los límites de masas de los bloques vecinos.

En una fila se puede recorrer la lista de sitios registrando el indicador y la cantidad de parejas ordinarias. Las transiciones solo dependen de esos dos datos, de la capacidad local y de la adherencia pedida. Se parte de $(1,0)$ y se busca $(0,p)$. La preparación de la orientación de una pareja ordinaria para la próxima fila depende del sitio del centro entrante, ya fijado, y no impone otra compatibilidad entre elecciones de indicadores. La primera fila utiliza las unidades en una composición con saltos a lo sumo dos, de modo que conserva la entrada y la cuenta final de Sitios unitarios.

**Dictamen favorable** a los dos resultados. No encontré objeciones.
