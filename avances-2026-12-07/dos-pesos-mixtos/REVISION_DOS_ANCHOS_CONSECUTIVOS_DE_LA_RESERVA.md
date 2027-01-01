# Revisión de los dos pesos siguientes al peso de los centros

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

Revisé [la nota](DOS_ANCHOS_CONSECUTIVOS_DE_LA_RESERVA.md) en dos vueltas.
Escribí un programa propio sin consultar programas ni registros del autor.
Usé como antecedentes los contactos y la inserción de [CRTX](CONO_DE_TRES_ANCHOS.md).
Para la ampliación comprobé las hipótesis de [AETE](AMPLIAR_EDADES_EN_TIRAS.md)
y de [DILS1](DILATAR_SUBLISTAS.md).

## Primera vuelta

Las fases se pueden trasladar por una constante común.
Esto conserva montos, contactos y valores de los circuitos.
El criterio de inserción permite cualquier suma inicial.
La pareja terminal puede ordenarse en ambos sentidos.
Así $F_{LY}(r)+F_{LY}(-r)=0$ incluso sin suponer que los anchos sean unidades.
El cambio de orden se hace entre ensayos, sin sumarle errores al circuito.

### Caso impar

Para $a-b=r$ fijé las fases iniciales $(r,0,r-2)$.
El primer enlace de alturas las lleva a $(0,r,r-2)$.
La bajada terminal de una unidad deja $(0,r-1,r-1)$.
El enlace de etiquetas en sentido contrario deja $(r,-1,r-1)$.
La bajada inicial invertida cierra el circuito.
El primer enlace requiere $h\ge\bar r-2$ para monto no nulo.
La alternativa de etiquetas tiene $j=0$ y satisface ambos contactos.
Los dos valores de la primera pareja se cancelan.
Queda $K(2)-K(2-r)=0$.
Esto vale para todo $r$ y no requiere que $t$ sea coprimo con $c$.
Las $c$ bajadas sucesivas dan valor cero por reversibilidad.
Así cualquier intercambio terminal vuelve mediante ajustes de valor cero.
Queda probado $f=0$.

### Caso par

Para $c=2$ todas las funciones impares reales se anulan.
Para $c\ge4$ tomé las fases iniciales $(r,0,r)$.
La sucesión de montos de la primera pareja es $r,-r-2,r+1,1-r$.
Su aporte vale
$$
              \Delta(g+f)(r)-\Delta(g+f)(r+2).
$$
Al alcanzar $r+2$ en la primera fase, la diferencia terminal es $-r-2$.
Los dos ajustes terminales aportan $\Delta f(r+2)-\Delta f(r)$ en total.
La suma tiene el signo de la nota.
Entre $2$ y $c-3$ los contactos funcionan en ambos sentidos.
En $r=1$ solo falla la ida del enlace $00$.
El recorrido inverso exige $\Delta g(1)\ge\Delta g(3)$.
Para $c=4$ el intervalo interior es vacío.
La imparidad todavía da $\Delta g(2)=\Delta g(3)$.

En las trenzas los tres contactos usan alturas $c-s,r+s,c-r$.
El menor ancho permitido $t=c+3$ da la condición más exigente.
En la trenza de $(1,2)$ con orden $p,x,t$ se alcanza igualdad al comenzar.
Con $c=4$ la pareja $(1,1)$ usa alturas $3,2,3$.
Las desigualdades combinadas con coeficientes dos y uno dan $D_{r,s}(g)\le0$.
El defecto de $(2,2)$ es $M-A$ para $c\ge6$.
Para $c=4$ el mismo valor corresponde a $(1,1)$.
Por la cota anterior todas las diferencias de $g$ coinciden.
Una vez anulado $g$, cada defecto de $f$ recibe las dos desigualdades opuestas.
Verifiqué la progresión de índices pares y la de impares.
Cuando $c=6$ el único índice impar interior es tres y su valor ya es cero.

## Segunda vuelta

La versión revisada explicita $c\ge2$ en CPTX2.
La excepción de SEG1 se refiere a dos puntos exteriores y no a dos valores distintos.
En ese caso solo una lista puede contenerlos juntos.
Con al menos seis exteriores y un tercer grande sirve AETE1.
Los casos $t=p,x$ usan las dos ternas de CRTX.

La segunda normalización por el área solo se usa para comparar el par.
La columna izquierda de ancho $t$ conserva todo su histograma.
Desde su borde cuesta menos de $c$ alcanzar la esquina ordinaria.
Pasar a cualquier nueva marca del par exige al menos $c$ pasos horizontales.
La pieza de anchos $c,c+3$ da menos de dos celdas de edad $c$ por fila.
Esto fuerza $\beta\ge0$ después de obtener $\alpha=0$ y $\beta\le0$.

Al volver a la normalización inicial, $w(R_t)=-cP\mu$.
Multiplicando por $t$ la desigualdad del relleno queda
$$
                \mu\big(-P(S_0-L)+Lt\big)=-\mu S_0(P-L)\le0.
$$
Como $P=2c+3>L$ y $\mu\le0$, se obtiene $\mu=0$.
Para AETE, §3, el ancho $S_0=t+2c+3$ supera el mínimo necesario.
Se dispone de la anulación hasta $2c-1$ y de $w(R_t)=0$.
La aplicación de DILS1 usa la terna dividida completa.
Los tres pesos divididos superan $c/D$.
Su máximo original alcanza $2c$.
La coincidencia de dos pesos divididos está cubierta por CRTX.

No quedan objeciones a las pruebas candidatas de CPTX1 y CPTX2.

## Control reproducible

El [programa](revision_dos_anchos_consecutivos_de_la_reserva/arcos.py)
reproduce el [registro](revision_dos_anchos_consecutivos_de_la_reserva/arcos.log)
con Python 3.12 y un proceso.

~~~sh
cd revision_dos_anchos_consecutivos_de_la_reserva
python3 -B arcos.py | diff - arcos.log
~~~

Para $3\le c\le101$ reconstruí montos y contactos desde las fases.
Registré los coeficientes formales de $f,g$ usando su imparidad.
Comprobé los rangos mediante eliminación entera.
En cada módulo impar los lazos anulan todas las variables de $f$.
En cada módulo par comprobé la relación entre el borde y el defecto elegido.
También verifiqué los rangos tras incorporar esa igualdad y los defectos de $f$.

El control incluyó 2 600 lazos impares, 2 401 rectángulos pares y 149 842 trenzas.
Hubo 478 689 contactos válidos y 49 rechazos previstos.
Para la densidad recorrí cilindros con $2\le c\le25$ y $t=c+3,2c+2,3c+5$.
En 288 comparaciones comprobé 9 607 108 celdas.
El programa verifica el histograma de la columna izquierda, las edades máximas del par
y sus frecuencias hasta $c$.
La segunda ejecución reprodujo el registro.
Estas verificaciones finitas acompañan el argumento a mano.
