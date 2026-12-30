# Revisión de los cortes de masa seis

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Cortes de masa seis](CORTES_DE_MASA_SEIS.md), CMSX1.
No encontré objeciones en dos vueltas. La conclusión es candidata asistida por cómputo.
Tomo como antecedentes los resultados citados en la nota.

## Primera vuelta

### Reducciones y enumerador

Si la masa exterior $s$ no supera siete, dos rectas grandes distintas
de la máxima deberían compartir al menos tres unidades exteriores.
Si la única otra recta grande es disjunta de la máxima, debe usar
los siete de masa. Se aplica la cuenta efectiva de
[Puentes](PUENTES_DE_PESOS_DIVISIBLES.md) con $u=v=g=1$ en su notación.
El orden requiere dos puentes de una banda cada uno porque
$b_*\le2$. Basta la reserva de nueve incluyendo el centro distinguido.

Para la lista del §2 cada camino de un corte aporta a la serie
multiplicada por $(1-t)^2$ el término $-t^{W-c}+t^W$.
Cada paquete aporta $-t^W+t^{W+2}$ y el cero aislado da $-t^W+t^{W+1}$.
Con el aporte inicial $1-t^W$ se obtiene la fórmula.
Comparé con el numerador de [Islas](ISLAS_EN_EL_TABLERO_ORDINARIO.md),
§3, sustituyendo esta serie y usando $W=n-6$.
Quedan en el numerador inverso los coeficientes de grados tres a seis
de (4) tras multiplicar por $(1-z)^2$. Las paridades de $i_L$ dan el
grado uno como $-2S-M-\beta$. La raíz doble en uno determina los
grados cero y dos. Así resulta (5).
La cota $x+y\le W$ asegura tercera coordenada no negativa.
Contando los productos de pesos de pares exteriores se sigue (6),
pues el cambio de $\alpha,\beta$ respecto de $N_6+p-1,N_5$
resta $4\lambda+2\Delta$ en la desigualdad.

### Listas e incidencias

En el §3 el caso de $W$ impar y $k=0$ termina con una columna
de altura uno que se empareja con una vacía.
En los demás casos los desniveles provienen de dos entradas iguales.
Las copias de $0,-1$ conservan la paridad de las posiciones siguientes.
En los caminos del mismo signo de paridad que $W$ quedan al menos
$c-1$ entradas por corte en parejas iguales de altura par.
Además de la prueba directa, mi barrido verificó (7) y (8) en cada lista.

Para $S-h$ comprobé la única corrección de dos unidades cuando $W$
es impar y $k=0$. En este caso, al calcular $B-h$, la compensa
$2\Delta$. Con $r<16$ y $u\ge22$ no se pueden concentrar todos los
unitarios en una recta. La ganancia $u-3$ cubre el margen de dieciocho
incluso con esa corrección, por la paridad.

Para $z\ge11$, revisé el descuento en la cota de $10p_L$ para cada
corte entre uno y cuatro con $i_L\le c_L+6$.
En los demás sirve $i_L\le u-11$.
Para $z\le10$, los casos que requieren cuidado en (10) son los de contribución
cero o uno por doble. En el primero las rectas con un unitario
gastan juntas al menos $z$ de corte. En el segundo, si una recta
recibe tres unitarios ha de ser grande y el gasto es al menos $z-2$.
Con un único unitario fuera de $A_1$ se pueden cargar los descuentos
a pares de dobles exteriores que no se repiten. En (11) también
son disjuntos los conjuntos de parejas exteriores de rectas distintas.
Comprobé las comparaciones de los cuatro rangos, en particular los
extremos $z=1,t=21,K=9$ y $z=9,t=13,K=30$.
Se obtienen $S\ge h$, $B\ge L$ y la cota de $J$.

### Barrido independiente

Antes de ver el programa o el registro del autor escribí y ejecuté un
[control independiente](revision_cortes_de_masa_seis/prueba.cpp)
del §6. Recorrí las particiones no vacías de peso hasta $s$, dejando
su déficit como $\delta$. Varié $r$ en el intervalo completo.
El programa reconstruye las alturas, comprueba el área, los desniveles
y las cotas de paridad. Para cada $\alpha$ vuelve a calcular $X,Z$
desde las alturas ocupadas en todas las parejas.
El [registro](revision_cortes_de_masa_seis/prueba.log) contiene
1 493 558 perfiles fuera de (13), 64 470 141 valores de $\alpha$
y 2 968 024 descuentos en los sumandos de $Z$ por la regla de excepción.
Todas las comparaciones de (12) fueron favorables.

## Segunda vuelta

Revisé de nuevo el uso del criterio de
[Permutar las diagonales](PERMUTAR_DIAGONALES.md).
La desigualdad $B\ge L$ da $2x\le\beta$ y no hay filas prescritas,
por lo que no se requiere ninguna cota adicional en $O$.
Los límites ordinarios permiten usar el redondeo por tres en la
capacidad de alturas cuatro. Las dos desigualdades restantes siguen
de (13) con $J\ge h$ y $W>s$.
Verifiqué los umbrales que apartan el intervalo finito y las 39
parejas iniciales cuando $W\ge110$ y $8\le s\le16$.
En este último caso se puede descontar una pareja para la protección
y otra para evitar el último contacto sin consumir el margen requerido.

El [programa del autor](control_cortes_de_masa_seis.cpp) actualiza
$X,Z$ localmente tras cada añadido, incluyendo la eventual protección.
Su [registro](cortes_de_masa_seis.log) se reprodujo sin diferencias y
coinciden ambos acumulados finales. Para repetir mi verificación desde
la carpeta de esta revisión se puede usar C++17 con aserciones activas.

~~~sh
cd revision_cortes_de_masa_seis
c++ -O3 -std=c++17 prueba.cpp -o prueba
./prueba | diff - prueba.log
~~~
