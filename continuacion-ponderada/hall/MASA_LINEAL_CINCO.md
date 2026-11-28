# Hasta cinco elementos por recta ponderada

**Teorema.** Sea N una matroide de rango tres sin lazos.
Si cada recta tiene masa total a lo sumo cinco, el h-vector dual admite un ideal puro.
Los pesos de las clases paralelas son enteros positivos cualesquiera.

**Demostración.** Reunamos primero todas las clases unitarias B.
Si no hay otras, se aplica la [demostración para el dual simple](../../continuacion-2026-11-27/informe.md).
En otro caso, sea p una clase de peso a≥2.
Comencemos en B∪{p}.
Si B tiene rango tres, todas las exteriores a p tienen hasta cinco clases.
El [teorema de cinco exteriores](../raiz/EXTERIORES_CINCO.md) construye una pared marcada para la contracción.
El [pegado en p](../raiz/MARCAS.md) traslada las cajas anteriores por a en el eje normal.
Agrega cajas de ancho exactamente a en ese mismo eje.
Por tanto, todas las cajas maximales tienen ancho normal al menos dos.

Si todavía no hay rango tres, agreguemos clases hasta alcanzarlo por primera vez.
También consideramos aquí B colineal y p exterior a su recta.
La primera clase que completa rango tres tiene peso a≥2.
Su eliminación deja todas las clases anteriores en una misma recta.
El producto de su escalera de rango dos con un intervalo de ancho a es puro.
Todas sus cajas tienen ancho normal a.

Supongamos ahora un ideal certificado sobre las clases incorporadas, de peso total S.
Cada caja maximal tiene anchos positivos (x,y,z), con x+y+z=S y z≥2.
Agreguemos una clase q de peso v≥2 y ordenemos arbitrariamente sus grupos de contracción.
Cada grupo tiene masa hasta 5−v≤3, por la cota sobre la recta que integra.
Los cortes son los prefijos propios de esa composición de S.
La ventana entera [x,S−y] contiene z+1≥3 posiciones propias consecutivas.
Por ello contiene un corte. Así la proyección de cada caja cabe en la escalera.
El mismo pegado traslada las cajas anteriores por v y crea cajas de ancho v.
Se conserva el ancho normal mínimo dos y el polinomio correcto.
Repetimos hasta incorporar todas las clases. □

El [control independiente](../local/rev_pegado_masa_cinco.py) reconstruyó 310 geometrías y 1.494 incorporaciones.
Incluyó las cuatro posibilidades de rango de la semilla y pesos tres.
Comprobó 396.832 monomios. [Registro](../local/rev_pegado_masa_cinco.log).
La misma conclusión para masa [hasta seis](../local/MASA_SEIS_COMPLETA.md) exige ordenar los grupos.
