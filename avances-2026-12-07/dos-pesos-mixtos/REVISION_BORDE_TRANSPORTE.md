# Revisión independiente del borde del transporte

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé el enunciado y [la nota](BORDE_TRANSPORTE.md) antes de leer el programa del autor.
Trabajo con $T$ elementos exteriores y $f=T-1$.
El grado final es $2T-4$.
Llamo $H$ a la serie del certificado y $\Delta_j=[t^j](1-t)H$.

**Primeras diferencias a mano.**
La bajada sin coeficientes de [Transporte exacto](TRANSPORTE_EXACTO.md) es sobreyectiva antes de la mitad.
La matriz traspuesta multiplica por $x+y+z$ en el cociente monomial.
Tiene rango completo también sobre los racionales, pues la matriz es entera.
Las primeras diferencias requeridas son dimensiones consecutivas tras dividir por esa forma lineal.
Los monomios estándar son cerrados por divisores.
Si en grado $k\ge1$ queda un solo monomio, cada sucesor debe ser potencia pura.
Solo puede haber uno.
Si no queda ninguno, tampoco hay sucesores.

**Caja con tres lados cortos.**
Suponga $X_i\le T-2$ para los tres lados.
Como suman $2T-1$, cada uno mide al menos tres.
Cada suma de dos mide al menos $T+1$.
Así $T\ge5$.
Para cada $i$, tome todos los monomios con exponente al menos $X_i$ sobre ese eje.
Al dividirlos por $x_i^{X_i}$ queda un ideal de orden puro, posiblemente vacío.
Los tres grupos sin trasladar son disjuntos hasta grado $T$ inclusive.
Sugerí aclarar que por encima de ese grado se pueden repetir monomios.

Ponga $k_i=T-1-X_i$, $d_i=2T-4-X_i$.
Tenemos $k_i\ge1$ y $d_i-2k_i=X_i-2\ge1$.
Por tanto se aplica el argumento de primeras diferencias.
La caja original aporta $-1,-3$ en los grados $T-1,T$ de $(1-t)H$.
Los otros aportes son no negativos.
Si $\Delta_{T-1}\in\{-1,0\}$, esos otros aportes suman cero o uno en grado $T-1$.
En grado $T$ no pueden superar esa suma.
Resulta
$$
 \Delta_T\le \Delta_{T-1}-2.
$$

**Contradicción.**
La identidad de contracción da $\Delta_{T-1}=S_0-1$ y $\Delta_T=S_1-S_0-R_1$.
Si $S=0$, entonces $\Delta_T\ge-2$, imposible.
De otro modo, $S_0=1$ y $R_1\le2$ obligan $S_1\le1$.
La eliminación tendría al menos dos colazos.
Tras quitarlos, el resto tiene rango uno y carece de lazos.
Su única clase y el centro generan una recta con hasta dos elementos exteriores.
El complemento es un circuito del dual.
Si es unitario, falta una variable en grado uno.
Si tiene dos elementos y no hay lazos, falta una pareja independiente.
En ambos casos queda contradicha la presencia completa de los dos grados iniciales.
Esto demuestra la cota propuesta.

## Control independiente

El [programa propio](revision_borde_transporte/recorrido.py) calcula $h$ por el numerador de [Diferencias](DIFERENCIAS.md).
Cuenta los divisores con máscaras por grado.
Ejecuté el programa con Python y aserciones activas.
Véase el [registro](revision_borde_transporte/registro.txt).

- Para grados finales de tres a nueve, recorrí uno, dos o tres maximales distintos.
  Probé todos los $k\ge1$ con $2k<d$.
  Hubo 191429 pares de diferencias y 17032 con primera diferencia hasta uno.
  Ninguno de estos últimos aumentó.
- Para $5\le T\le9$ marqué una caja corta con exponentes ordenados.
  Agregué hasta dos cajas distintas del mismo grado.
  Revisé 46514 uniones con su caja señalada.
  En 6832 se cumplió $\Delta_{T-1}\in\{-1,0\}$.
  Todas verificaron $\Delta_T\le\Delta_{T-1}-2$.
- Reproduje el empate y el fallo sin empates.
  El transporte da $(1,3,5,6,5,3)$ y el objetivo pide $(1,3,5,5,5,3)$.
  Probé el cambio de certificado para $1\le f\le60$.
- Para $f=T-2=5$, fijé el maximal $(3,3,3)$.
  Probé las 24804 ternas de maximales restantes de grado nueve.
  Encontré 60 certificados con las variables etiquetadas.
  Entre ellos aparece el de la nota.

Estos controles no intervienen en la demostración.

## Segunda vuelta

Comprobé la trasposición de la bajada y el argumento de rango sobre los racionales.
Verifiqué la aclaración de los tres grupos.
Revisé el cambio de certificado para cualquier $f$.
Su serie es $[f](1+2t+2t^2)+t^f(1+t)$ por capas de la primera variable.
Esto coincide con la identidad por contracción.
Leí el [programa del autor](control_borde.py) después de terminar el control independiente.
Repetí ambos programas y comparé las salidas.
Coincidieron con el [registro del autor](borde.log) y con el registro propio.
La segunda vuelta no detectó errores.
