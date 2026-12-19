# Revisión de un solo predecesor con rectas largas

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Revisé a mano [Predecesor único](PREDECESOR_UNICO.md), cotejando las modificaciones con [Masa media por centro](MEDIA_POR_CENTRO.md), en adelante MC, y el enlace con [Dos predecesores](DOS_PREDECESORES.md). No utilicé programas ni otros dictámenes sobre esta nota.

## Primera ronda. Cuándo cambia la primera posición

Con auxiliares se conserva el primero. Sin ellos, desplazar un centro que no es el primero al penúltimo lugar tampoco cambia al primero. Con uno solo no hay desplazamiento. Si el primero $g$ alcanza el máximo final por su bloque $H$, el peso de cada no libre es a lo sumo la masa de $H$ y ésta es a lo sumo $w(g)+K$. Como $g$ es mínimo, la dispersión normalizada es a lo sumo uno. El umbral de CA da entonces el de MC. Esto vale en los empates y con aportes de rectas largas. La letra incorporada en la última transición es distinta de $g$ para $m\ge2$.

## Segunda ronda. Dos sectores

El primer alto de la última fila se enfrenta al primer bajo anterior, que empieza sin relleno. Al colocar $H$ en el origen de ese lado, su zona de longitud a lo sumo uno cabe en el bloque antiguo. La otra punta conserva el centro recién llegado con la reserva anterior. Esto incluye $m=2$, con un solo alto. Si el alto tiene más posiciones, el primer salto de objetivos aumenta y los posteriores son idénticos. El último objetivo de ese lado no aumenta y la suma de las necesidades de relleno se acota como en MC al restar del límite total las masas de todos los centros completos. Para los otros índices las ventanas usan solo cotas uniformes y recuentos. No hace falta preparar una fila posterior.

## Tercera ronda. Promedios

Al invertir la palabra anterior se empieza por un centro. En el enlace se trata del primer bajo. En las otras filas se termina la lectura anterior con un centro apartado o con un valor centrado no positivo por suma cero y acumulado previo no negativo. Ningún ordinario tiene ese signo. Para una sola letra de centro se usa el orden explícito de MC.

Apartar la letra entrante con su reserva deja masa $(m-1)x_{m-1}$. Por tanto la nueva suma centrada es cero. Si $H-x_{m-1}<0$, todo otro bloque de centro restante tiene también valor negativo, pues $H$ es máximo por masa completa. Los ordinarios alcanzan para volver a una suma no negativa, con exceso a lo sumo uno. Antes de recuperar el signo no hay otro inicio de centro. Si el signo inicial ya era no negativo, el exceso es a lo sumo $\sigma+1$.

La regla de signos mantiene desde allí el intervalo $[0,(\lambda-b)+\sigma+1]$. Para $m\ge2$ el extremo superior es menor que $2\sigma+1+2d+p\le3d-5$, incluso en el cambio inmediato desde la fila uno. El inicio del bloque apartado tiene exceso cero. Las zonas satisfacen (4) de MC, que con (3) de la anterior basta para las ventanas. No se usa (3) para la palabra final.

## Cuarta ronda. Inducción

En el intervalo vacío el prefijo con el primer superior conserva todos los predecesores de cada terna sobreviviente. El segundo superior puede cambiar porque se ofrece un extremo máximo, suficiente para cualquier reserva aun con varias letras. En los cuatro intervalos ocupados se conserva el punto de masa al menos $a_1W$ por debajo de $W/2$. Para una terna que termina en el adelantado y usa la segunda alternativa, $Lx\le z/L\le W/L<a_1W$, y el predecesor inmediato en la restricción pesa al menos tanto como el punto conservado. El resto del segmento inicial conserva el orden y todos los predecesores. El desempate fijo es compatible con ambos argumentos.

**Dictamen favorable.** No encontré objeciones pendientes a la salida por bloque máximo ni al uso de un solo predecesor.
