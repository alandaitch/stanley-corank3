# Revisión de los cambios de residuo con pesos separados

13 de diciembre de 2026. Revisión independiente por otra instancia de Codex. Ningún humano revisó este texto.

Revisé [POSICIONES_FRACCIONES](POSICIONES_FRACCIONES.md) a mano.

- Cada posición $j$ aparece como mucho hasta la fila $r-j+1$. Aunque no aparezca en una intermedia, los residuos de prefijo están definidos. El presupuesto para sus $r-j$ retrocesos y el redondeo inicial suma a lo sumo $\binom r2(w-1)$ entre todas las posiciones. Las separaciones superan cada parte previa por la cuenta de las marcas distintas posteriores al pivote. Queda sitio para la unidad extra en cada fila.
- Si la parte nueva de índice $j$ no llega a $t+w$, las $2j-2$ marcas de peso al menos $t+w$ ocupan exactamente las $j-1$ primeras partes nuevas. Ninguna de esas marcas puede haber sido el compañero $c$ de la marca retirada, pues las $2j-2$ se contaron fuera de su parte. Esto da la identidad modular exacta, incluso para $j=1$. Si $c$ es ordinario y ya no queda parte marcada en la posición, la unidad reservada aporta el mismo ancho.
- El único paso de masa de marca menor que $2w$ termina en un piso sin marcas. Los extremos de la ventana prohibida por una pareja ordinaria anterior están entre múltiplos consecutivos de $w$, admitiendo igualdad en los extremos. También comprobé el ingreso desde el prefijo. Ahí el posible exceso de la marca máxima solo afecta al intervalo abierto entre cero y $w$.
- El gasto de parejas puras se controla con la suma de mitades enteras. En nueve ordinarios los tamaños libres son seis y cinco y luego de seis a dos, con trece posiciones tras excluir la última. En diez alcanza la cota por paridad. Las cuentas de una sola marca se reducen a las de POSICIONES_PAREJAS sin prefijo.

No encontré una brecha en la versión revisada. La separación por al menos un peso común se usa para todos los miembros de una pareja que evita al pivote siguiente.
