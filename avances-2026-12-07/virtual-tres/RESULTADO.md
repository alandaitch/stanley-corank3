# Stanley en posición general con tres excepciones de un mismo peso

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea N simple de rango tres, L una recta y R su complemento en posición general. Si tres exteriores pesan A y los otros m pesan B, vale Stanley para todos los pesos enteros positivos. Tanto m como los pesos de L son arbitrarios.

Esto cubre dos grupos de pesos cuando el menor grupo tiene a lo sumo tres puntos. Para grupos de tamaño uno o dos vale incluso la [versión con pesos excepcionales distintos](../virtual-extension/GENERAL.md). La conclusión usa bases virtuales y paredes en hasta tres ejes.

**Prueba.** Para `m≤2` aplicá GENERAL intercambiando los grupos. Para `m≥3`, cada punto de L aloja un emparejamiento. Sean U, V y W los números de puntos de L que alojan exactamente una, dos y tres parejas mixtas AB, respectivamente. Como hay tres puntos de peso A, son todos los tipos mixtos posibles. Sea `d=m−W`. Contar las parejas mixtas da `U+2V≤3d`.

1. Si `V≤d`, sirve [DEFICIT](DEFICIT.md) para cualquier relación de pesos. A lo sumo m anfitriones tienen dos o tres parejas mixtas. Se retiran los necesarios de tipo uno y se pagan las cargas de los dos extremos de la tabla.
2. Si `V>d` y `A≤B`, sirve [UNA](UNA.md), apartado 1, último caso. Se quita una lista de tipo dos. El teorema de [TRES](TRES.md) también incluye esta región.
3. Si `V>d` y `A>B`, un anfitrión mixto de peso al menos B permite usar [PESADOS](PESADOS.md). Con todos los mixtos menores que B se adelanta un ordinario. Quedan `U+W+1≤m−1` marcas reales y la [tabla con una fila adicional](TABLA_B.md) permite el orden B, A, A, A y luego los demás B. Las cargas restituidas, las aperturas y las ventanas de la pared se verifican en [ORDINARIO](ORDINARIO.md).

Se cubren todos los casos. ∎

## Controles independientes

- [Una lista](REVISION_UNA.md) y [dos listas](CONTROL_TRES.md). [Revisión teórica del caso de peso menor](REVISION_TRES.md).
- [Déficits de los extremos](REVISION_DEFICIT.md). Se reconstruyeron 45 ideales en el tramo con déficit efectivo. En el caso de PESADOS que usa este teorema basta la primera condición. La marca elegida pesa al menos B en las filas ordinarias y, unida a su ficha en la última fila A, alcanza las dos unidades B requeridas.
- [Revisión del orden B, A, A, A](REVISION_ORDINARIO.md). Otra instancia resolvió a la vez el orden de las columnas y los márgenes mediante SMT. Reconstruyó [332 ideales completos](CONTROL_ORDINARIO.md) y contrastó 21.461.338 monomios con el vector h de la geometría de partida.

Para tres pesos excepcionales que pueden ser distintos hay [condiciones de incidencia](../distintas/RESULTADO.md) que bastan. El caso de tres excepciones distintas sin restricciones sigue abierto.
