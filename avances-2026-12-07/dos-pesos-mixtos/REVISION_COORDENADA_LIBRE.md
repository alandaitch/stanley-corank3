# Revisión de la coordenada libre

25 de diciembre de 2026. Revisión independiente por otra instancia de Codex.
No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Esta revisión comprueba [Coordenada libre](COORDENADA_LIBRE.md).
Usé las fórmulas del autor para los sitios.
Preparé otro programa antes de leer su programa de control y su registro.
La parametrización inicial usaba $t=x_{01}$.
La definitiva usa $c=t+z_0$.

**Control simbólico.** Trabajé con siete variables independientes.
Las seis primeras son los pesos y la última es $t$.
Cada exponente se guarda como un vector entero de siete coeficientes.
La comparación usa el numerador $(1-y)^3H$, es decir, uno menos el $G$ especializado.

Reconstruí los $x$ con las tres sumas de fila y las tres sumas de pares opuestos.
Para $j=i+1$ y $k=i+2$ se tiene
$$
 x_{ij}+x_{ik}=T_i,\qquad
 x_{ij}+x_{ji}=v_k+w_k+w_j.
$$
El segundo miembro de la segunda igualdad es $n-v_i-z_i$.
Comenzando con $x_{01}$, las demás entradas surgen por restas sucesivas.
La última ecuación concuerda idénticamente.
Las fórmulas (1) satisfacen esas ecuaciones, con $x_{01}=c-z_0$.
Para obtener $P_i$ sumé $w_j$ a $x_{kj}$ y $v_k$ a $x_{jk}$.
Así se recupera (1) sin usar la descomposición de las cajas del §3.

En cada eje, (2) deja dos pares sin orden relativo fijado.
Hay $2^6=64$ posibilidades entre los tres ejes.
En cada una expandí las 127 intersecciones no vacías de grupos de cajas.
Se compararon los vectores de coeficientes de los exponentes antes de asignar pesos.
Las 64 expansiones dan exactamente las 17 formas del numerador.
Son el cero, la masa total, los complementos de nueve rectas y los de seis puntos.
Esto incluye cualquier empate permitido, pues ambas formas empatadas toman el mismo valor.
La cuenta verifica directamente la cancelación del parámetro.

**Prueba a mano.** Releí por separado la descomposición de (5).
El cruce de $P_i$ con $P_j$ cabe en $Q_k$ por las cotas de (2).
Las dos franjas cubiertas por $Q_j,Q_k$ dejan el rectángulo del texto.
El centro elimina el rectángulo menor.
Los dos términos de tres coordenadas que deben cancelarse son efectivamente $c-z_k$ y $n-c-v_j$.
Al rotar $i$, recorren las seis entradas $x$ y anulan sus contribuciones previas.
La cuenta de los coeficientes de $v_i,w_i$ da respectivamente menos tres y menos dos.
Pedí precisar qué coordenada alcanza el máximo y dónde cambia la convención de masa total.

**Unicidad y extremos.** El argumento de exclusión de $v_i$ aplica a ambos $x$ de su fila.
Se usa la unicidad completando con los puntos faltantes, también si se permiten repeticiones.
La suma de la fila debe usar $v_i$, dando la contradicción.
El ciclo se deduce entonces de [Descenso cíclico](DESCENSO_CICLICO.md), §3.
No se deduce que todos los certificados de la geometría tengan ciclos.

El [programa independiente](revision_coordenada_libre/control.py) calcula también las cantidades de representaciones por sumas sucesivas.
Véase el [registro](revision_coordenada_libre/control.log).
Probé $K=256,258,320,512,1024,3136$ y todos los $1\le t<n$ para esos seis pesos respectivos.
Al menos una coordenada no fue representable siempre que los sitios fueron positivos.
Los parámetros que cumplen los órdenes dan $K-4\le t\le2K-50$ en esos casos.
Sumando $z_0=2K-10$ se obtiene el intervalo de la nota.
Este control numérico no interviene en las pruebas.

## Segunda vuelta

El autor explicitó el eje de la comparación y el cambio de masa total.
Verifiqué también la recíproca incorporada en el §5.
Cada cota inferior usa tres puntos distintos y cada superior usa cuatro.
Si empatan las masas originales, las perturbaciones separan estrictamente ambos lados.
Las cotas sobre residuos se conservan al restar los términos de (1).
Así el descenso de los extremos funciona incluso si el intervalo original era puntual.
El ejemplo interior para $K=3136$ sí baja a una suma insuficiente.

Leí el programa de control del autor y reproduje su registro sin diferencias.
Las 4096 sextuplas se controlan por soportes generadores y por unión de cajas.
El programa distingue las 939 sextuplas con intervalo y sus 1878 extremos levantados.
No encontré objeciones pendientes.
El resultado queda como candidato a mano.
