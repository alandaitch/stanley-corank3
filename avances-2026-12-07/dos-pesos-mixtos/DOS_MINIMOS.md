# Dos exteriores de peso mínimo entre los grandes

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

Fijemos $c\ge2$, $p=c+1$ y $t\ge p$.
Pongamos $B=c+t-2$, $[d]=1+z+\cdots+z^{d-1}$ y $[0]=0$.
Escribamos $R_d=[d][c]$.

**Teorema candidato DMPX1.** La terna $p,p,t$ satisface la hipótesis del cono de
[Ampliar las edades en una tira](AMPLIAR_EDADES_EN_TIRAS.md), AETE1.
La separación es $c$ y la edad máxima permitida es $B$.

Consideremos una recta en una simplificación ponderada de rango tres sin lazos.
Supongamos que hay al menos seis exteriores.
Dos exteriores pesan $c+1$ y otro pesa más de $c$.
Bastan suficientes centros de peso $c$ para aplicar AETE1.
Así el vector $h$ de independencia del dual es una O-sucesión pura.
La cantidad suficiente depende solo de $c$ y de la masa exterior.
Los demás pesos quedan libres.

## 2. Los intercambios tienen valor cero

Tomemos un funcional $w$ no positivo sobre los cambios de histograma.
Normalicemos mediante el área para imponer $w(2R_p+R_t)=0$.
Usemos los ciclos periódicos de [Cono de tres anchos](CONO_DE_TRES_ANCHOS.md), CRTX, §2.
Se admite cualquier orden de los anchos y cualquier terna inicial de fases.
La referencia por columna de ancho $L$ y crecimiento $h$ es $(h/c)R_L$.
El error es el histograma menos la referencia.
Un ciclo que recupera las fases tiene error de valor no positivo.

Recordemos la justificación de CRTX.
Separemos los pasos mediante tramos ordinarios de más de $10(c+2p+t)$ filas comunes.
Completemos cada columna hasta un mismo crecimiento múltiplo de $c$.
La referencia total tiene valor cero.
Las fórmulas locales acotan las edades por $B$ y conservan los empates iniciales.
Estos empates garantizan separación $c$ en el período.
Cortemos las repeticiones en tramos ordinarios y completemos mediante rellenos por columna.
Los contactos extremos afectan una cantidad acotada de celdas.
La inserción de AETE, §2, permite dividir por la cantidad de repeticiones.

Trabajemos módulo $c$ con representantes $\bar r$ entre cero y $c-1$.
Pongamos
$$
 U_r=[\bar r]-(\bar r/c)[c],\qquad
 f(r)=w\bigl(([t]-[p])U_r\bigr).
$$
En una pareja $L,Y$ de fases $a,b$ usemos
[Fases por unidad](FASES_POR_UNIDAD.md), FPUX, §3.
Elijamos $\tau=0$ para alturas, IAL, o $\tau=Y$ para etiquetas, IFC.
Enviemos $r=a-b-\tau$ y quedan las fases $b+\tau,a-\tau$.
El error es $([Y]-[L])U_r$.
El monto cero da la identidad.
Si sigue una columna de ancho $Z$ y fase $d$, basta exigir
$$
       Z+h\ge Y+\overline{r-Y},\qquad h=c-\overline{b-d}.       \tag{1}
$$
Véase también [Fases reversibles](FASES_REVERSIBLES.md), §2.

Afirmamos que $f=0$.
El argumento de CRTX, §3, admite ancho izquierdo arbitrario.
Dos IAL terminales en los órdenes $p,t$ y $t,p$ dan
$f(r)+f(-r)=0$.
En efecto, se recuperan las fases y los valores totales son opuestos.

En orden $t,p,p$ podemos ajustar la pareja final conservando su suma.
IFC seguida de IAL resta una unidad a su primera fase.
El error de esos pasos es cero.
Fijemos la suma total $S=2a+b$.
Consideremos enlaces de primera fase $A=a+i$ a $C=b+k$ para $i,k\in\{0,1\}$.
Ajustemos la segunda fase a $C-ip$ y tomemos $\tau=ip$.
Así $r=A-C$ y la segunda fase final es $A-ip$.
El valor del error es $-f(r)$.

Cada enlace admite regreso mediante la misma elección de $\tau$.
En efecto, $2A+C-S-2ip\equiv k$.
Para $\bar r>0$ las alturas de contacto de ida y regreso son
$c-\overline{k-r}$ y $c-k$.
Bastan $\bar r-1$ y $c-\bar r-1$ respectivamente por (1).
Ambas cotas se cumplen.
El circuito de primeras fases $a,b,a+1,b+1,a$ usa montos
$r,-r-1,r,1-r$ para $r=a-b$.
Por imparidad los valores de ambas orientaciones son opuestos.
El circuito y su inverso dan
$$
                  2f(r)=f(r-1)+f(r+1)
$$
para todo $r=a-b$.
La primera diferencia es constante y de suma cíclica cero.
Luego $f=f(0)=0$.
Todos los intercambios permitidos tienen por tanto valor cero.

## 3. Ajustes de suma fija

En orden $t,p,p$ ajustemos la segunda fase a la primera menos uno.
Un IAL inicial de monto uno disminuye la primera fase en uno.
El contacto (1) es automático.
Repitamos y ajustemos la pareja final.
Así alcanzamos cualquier terna de la misma suma.

En orden $p,p,t$ la pareja terminal admite IAL sin restricciones.
Para la primera pareja, (1) queda, cuando $\bar r>0$,
$$
                         h\ge \bar r-(t-c).
$$
En particular basta $h\ge\bar r$.

Primero probemos que podemos permutar las fases.
Queremos intercambiar las dos primeras.
Restemos la segunda fase a todas y escribamos $(a,0,d)$ con representantes ordinarios.
Esta traslación es un cambio de coordenadas y se deshace al terminar el ajuste.
Si IAL falla la condición suficiente $h\ge a$, tenemos $0<d<a$.
Intercambiemos las dos últimas y luego las dos primeras.
En este último paso $h=c-d\ge a-d$.
Quedan $(d,a,0)$.
Intercambiemos las dos últimas y luego las dos primeras.
Ahora $h=a\ge d$.
Quedan $(0,d,a)$.
El intercambio terminal completa la permutación.

Ahora queremos pasar de $(a,0,d)$ a $(a-1,1,d)$.
Sea $m=\overline{a-1}$.
Basta IFC inicial y una permutación si $h\ge m$.
En otro caso $0<d<m$.
Permutemos las fases a $(a,d,0)$ y usemos IFC inicial.
Su monto es $m-d$ y $h=c-d\ge m-d$.
Quedan $(d+1,m,0)$.
Permutemos a $(d+1,0,m)$ y usemos IFC inicial.
Su monto es $d$ y $h=m\ge d$.
Quedan $(1,d,m)$.
La permutación final da lo pedido.
Esto incluye $a=0$.
Por traslación y permutación podemos enviar una unidad entre cualesquiera dos posiciones.
Se alcanza así toda terna con la misma suma.

## 4. Los dos signos

Para $0\le j<c$ escribamos
$$
              V_j=z^c([c]+z^j)-R_p/c.
$$
Usemos los pasos de [Tres iguales](TRES_IGUALES.md), TIG1, §§3 y 4.

En orden $t,p,p$ sirven $A_j$ y $B_0$ en la pareja terminal.
La columna inicial queda ordinaria con fase libre.
Sus edades se conservan por la distancia horizontal de al menos $c$.
Los errores son $-V_j$ y $V_0$ respectivamente.
Cada $A_j$ disminuye la suma de fases en uno.
Cada $B_0$ la aumenta en uno.
Repitamos cada paso $c$ veces con los ajustes del §3.
La fase libre permite preparar cada paso desde cualquier suma.
Restauremos las fases iniciales.
Resulta $w(V_j)\ge0$ para todo $j$ y $w(V_0)=0$.

Tomemos ahora el orden $p,p,t$.
En la primera columna, desde base cero hasta altura $2c+1$,
marquemos $(c,p)$ y $(p,2c+1)$.
Como en TIG1, solo hay que cambiar la edad de $(p,1)$.
Para $j=1$ sirve la columna segunda ordinaria de fase uno.

Para $2\le j<c$, pongamos $r=j-1$ y $m=\lceil(t-r)/c\rceil$.
En la pareja terminal $p,t$ usemos IAL de monto $r$.
Sus bases son $1-c+r,1-mc$ y sus cimas son $1,1+r$.
Las marcas nuevas son
$$
             (2p+r+kc,1-kc)\quad(0\le k<m),\qquad (2p+t,1+r).
$$
La esquina ordinaria siguiente de la segunda columna es $(2p,1+c)$.
Estas son las coordenadas de FPUX con traslación vertical $1-mc$.
El error de la pareja tiene valor $f(r)=0$.

La marca $(2p+r,1)$ da edad $p+r=c+j$ a $(p,1)$.
Las demás marcas diagonales quedan debajo de la fila uno.
Todos los otros destinos externos alcanzables desde $(p,1)$ tienen suma al menos $3c+3$.
La misma cota vale para $j=1$ tras excluir $(2p,1)$.
La esquina superior propia tiene suma $3c+2$.
Por tanto permanecen intactas las demás edades.
La primera columna aporta $2R_p+z^c([c]+z^j)$.
El paso aumenta la suma de fases en uno y tiene error de valor $w(V_j)$.

Iniciemos el ciclo en las fases requeridas por este paso.
El §2 permite esta elección incluso si $3\mid c$.
Para cerrar el ciclo usemos $A_0$ en las dos primeras columnas.
Sus bases son $(1,0)$ y sus cimas $(c,c)$.
La tercera columna no mejora ninguna edad.
En efecto, desde el borde derecho de la segunda columna bastan $c-1$ pasos verticales.
El cruce hacia la tercera cuesta al menos $t$ pasos horizontales.
Este paso admite cualquier suma inicial gracias a la tercera fase libre.
Su valor es $-w(V_0)=0$.
Los ajustes del §3 preparan el paso y restauran las fases iniciales.
Por tanto $w(V_j)\le0$.
Concluimos que $w(V_j)=0$ para todos los índices.

## 5. Conclusión

En $E_{c,2c-1}$ de AETE, §1, los $V_j$ generan el subespacio de suma cero.
En efecto, sus diferencias generan los cambios entre grados $c,\ldots,2c-1$.
Además $V_0$ tiene coeficiente constante $-1/c$.
Luego $w$ vale $\mu$ por celda en ese espacio.

Apliquemos AETE, §2, con masa $2p$ y ancho total $S=2p+t$.
El relleno de edad máxima $2c-1$ da $\mu\le0$.
Elijamos $c\le L<2c$ con $c\mid S-L$.
Rellenemos $L$ a la izquierda.
En el resto usemos rectángulos de ancho $c$ y altura $t$.
Se conserva la separación y el relleno mantiene la cota de edad.
La inserción da
$$
            (S-L)\frac{w(R_t)}{ct}+L\mu\le0,
            \qquad w(R_t)=-2cp\mu.
$$
Así $\mu S(2p-L)\ge0$.
Como $2p>L$, resulta $\mu=0$ y $w(R_t)=0$.

AETE, §3, anula los grados restantes pues $S\ge t+2c+2$.
Por separación de conos como en CRTX, §2, obtenemos DMPX1. $\square$

## 6. Control auxiliar

El [programa](par_t.py) verifica los ajustes y las marcas de la pareja desigual.
El [registro](par_t.log) se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B par_t.py | diff - par_t.log
~~~
