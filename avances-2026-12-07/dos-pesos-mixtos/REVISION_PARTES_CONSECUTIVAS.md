# Revisión de Partes consecutivas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Partes consecutivas](PARTES_CONSECUTIVAS.md) bajo las hipótesis de su §1. No encontré brecha. La hipótesis de que los espesores se obtienen al partir un único exterior es importante. La condición adicional de rayos unitarios de [Haces y recta dominante](HACES_Y_RECTA_DOMINANTE.md), §5, permite deducirla.

El §2 compara etiquetas como formas en los pesos. Si todos los residuos se anularan, el mapa que suma las etiquetas por punto sería una matriz $Q$ con $D Q=E I$ en las columnas de fila, pues $B$ ya se sustituyó por la masa inicial. Esto contradice los rangos $r$ y $r+1$. En particular la relación primitiva sí tiene algún múltiplo de cada signo entre los residuos. La cota superior uno en cada entrada sirve para ambos signos de la relación. Al despejar las dos partes, el único denominador posible es dos. Para pasar a los sitios se puede aplicar directamente [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md), §2, con el grupo de los semienteros.

En los §§3–4 verifiqué que el término $n_*\rho_k$ en (3) tiene signo positivo. En los negativos la coordenada $i$ pasa de cero a uno y la de $k$ pasa de $S_k$ a $S_k+\rho_k$. En los positivos la de $i$ cae a cero. La unidad del término base usa puntos distintos, por lo que se excluyen $i,j$ como segundos índices. La fórmula de fila (2) permite comparar también los pasos anteriores a $i$. De ahí sale la igualdad de las partes anteriores de todas las fuentes positivas.

## 2. Segunda lectura

En el §5 el número de huecos de fila $i$ es uno más que la cantidad de esquinas activas. Al quitar las edades positivas quedan $C+1$. Los $C$ destinos en $x$ que como mínimo reciben duraciones exigen que esas duraciones nazcan precisamente en $i$. No pueden nacer antes porque un paso anterior tendría el destino $x$ en su hueco. De hecho sobreviven a $j$ todos los sitios nacidos en $i$.

Para la cuenta clave revisé la suma de huecos entre dos extremos sucesivos heredados o auxiliares. Si los índices de los extremos son $s<t$, es $M_i-X_s-Y_t$ porque todas las edades internas son nulas. Las coordenadas usadas de los auxiliares son cero. Las de las esquinas heredadas no usan la etiqueta $i-1$ por la fila anterior. Es legítimo comparar el coeficiente de esa etiqueta porque antes de $i$ todas las masas son pesos originales individuales y las relaciones necesarias tienen norma inferior a la cota excluida. Un hueco especial de masa a lo sumo $A$ no atiende un extremo de edad al menos $A$. Cuando hay dos de estos extremos, necesitan huecos diferentes de lados opuestos del especial. Esta distinción da el factor dos en (4).

En el §6 una duración que termina en $x$ contribuye a $U_{kj}$ para cada $i<k<j$. Junto con (4) sale $C\le2$, incompatible con $K\ge5$. En el §7 cada positivo con dos pasos de $j$ consume al menos dos de las $M$ copias disponibles de su etiqueta de destino. De ahí también $M\ge2$, y por lo tanto $n_*\ge2$. La exigencia de dos destinos posteriores es necesaria. No se concluye existencia de la excepción.

## 3. Control independiente

Escribí y ejecuté [prueba.py](revision_partes_consecutivas/prueba.py) antes de consultar el programa del autor. El [registro](revision_partes_consecutivas/prueba.log) comprende 154413 comprobaciones de la identidad por pares sobre caminos de signo no nulo, 55961 configuraciones de tramos con la cuenta relajada de huecos especiales y 43757 distribuciones de destinos hasta diez positivos en cuatro etiquetas. Se admiten con fines de prueba fuentes que podrían no provenir de una geometría completa. Los controles son locales y no se necesitan para la demostración.

Después revisé el programa original y reproduje su registro sin diferencias con Python 3.12.16.
