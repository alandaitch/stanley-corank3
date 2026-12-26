# Revisión de Dos cotas de masa para centros en franjas sucesivas

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Leí [Truncar franjas](TRUNCAR_FRANJAS.md) y comprobé sus argumentos a mano sin programas del autor. Primero revisé la versión con coeficiente tres de $A$. Después propuse el redondeo en sentidos opuestos para llegar al coeficiente dos.

## Primera ronda. Grupos ordinarios y mixtos

La fila $m$ tiene exactamente $m$ bloques de centro porque no se permiten tres centros en una recta. El aporte de base en el bloque de la letra que entra es exactamente el grupo ordinario que se puede reservar en la fila precedente. En efecto, esa recta contiene a los centros consecutivos y a ningún otro centro. Cada reserva es un bloque ordinario real de la fila en que aparece, incluidos los casos del extremo inicial de la proyección y del extremo final prescrito.

Si $K=0$ no hay adhesiones y los grupos ordinarios caben en cualquier ventana por la cota sobre $B$. No se necesita una reserva final positiva de masa a lo sumo cero. Si $K>0$ la normalización puede dar un $a$ menor que uno, pero la reserva real mide a lo sumo uno y los demás bloques ordinarios miden a lo sumo $a$. El último centro no interviene en la lista de pesos con amplitud $\Delta$ ni en las ventanas. La entrada sobre la base uniforme por grupos de una o dos letras se obtiene como en [Media por centro](MEDIA_POR_CENTRO.md).

## Segunda ronda. Primera versión con $3A$

Verifiqué el caso en que no existe entero positivo par admisible para el enlace. Entonces $D<P+2d$, se comienza directamente con los ordinarios y el primer centro al final en la fila uno, y $r_1$ puede ser el primer ordinario. El único mixto de esta fila tiene zona de longitud $r_0$ desde el extremo elegido en la entrada. Si hay entero par, la disponibilidad de ordinarios se prueba por la suma de necesidades de ambos sectores. El salto entre objetivos es mayor que cada bloque activo interpuesto y la reserva alta cabe en el primer objetivo. Para $m=1$ el alto es vacío y la reserva ocupa el extremo opuesto.

Con $P=2a+5d$ y ambos redondeos por defecto, las diferencias de inicios de bajo a alto están entre $P-a$ y $P+a+\sigma$ y las de alto a bajo entre $b+d-P-a$ y $b+d+2\sigma-P+a$. El máximo nuevo pesa $W$, por lo que la zona abierta de longitud a lo sumo uno queda en un bloque viejo de masa al menos $b$. La excepción inicial del lado bajo la cubre la reserva. En el enlace par ambas cantidades de centros son $m/2$. Aquí la igualdad
$$
 P-a-d-\sigma=1+(P+2d)/2
$$
muestra que el margen usado para la cota inferior es suficiente incluso con el último centro alto. La cota superior del lado bajo es $a+d+\sigma+(P+2d)/2=P-1$. El corte del hueco central se controla por el último centro de cada sector en su respectiva lectura. No se necesita atribuir el hueco a un solo sector.

## Tercera ronda. Pendiente y ventanas finales

Después del par elegido se tiene $D<md+P+d$, pues el próximo índice par que falla es $m_0+2$. La cota incluye $m=m_0+1$. El bloque final opcional tiene masa $W+r_{m-1}$ y, al apartarlo junto con la reserva inicial, queda exactamente $(m-1)\lambda$. Sin apartarlo queda $m\lambda$. El intervalo de valores centrados incluye tanto a los ordinarios de masa hasta $a$ como a las mixtas de masa hasta $b+\sigma+1$ antes de centrar. La regla de signos mantiene las sumas parciales dentro de la longitud de ese intervalo y las lleva a cero. En el caso de igualdad de pendientes no hace falta apartar el bloque final.

La cota inferior de (2) usa $\lambda\ge x_m$ y la superior para $m=2,3$ se puede hacer directamente comparando la masa de centros con $k\mu_m$ y sustituyendo todo el aporte ordinario por $D$. Para $m\ge4$ con bloque aparte,
$$
 (m-1)(\lambda-x_m)=x_m-W-r_{m-1}.
$$
Para $k\le m-2$, la contribución de $D/(m-1)$ y del error de pendiente se reduce a $2D/m$. Con $k=m-1$ basta mirar el último corte antes del reservado, donde la suma centrada es cero. La positividad de los bloques da la misma cota para los anteriores de ese recuento. El total tiene error cero. El caso sin reserva usa $1/(m-1)\le2/m$.

Para (4) el inicio del propio bloque apartado está comprendido en los cortes tras los bloques centrados. Por abajo basta $r_m+k(\lambda-x_{m-1})\ge0$ para $k\le m-1$. Por arriba el error de pendiente aporta a lo sumo $\sigma+1$ si $\lambda=x_m$ y es no positivo si rige la otra opción. Junto con la reserva inicial, de masa a lo sumo uno, y (3), se obtiene el término $a+3\sigma+3+D/(m-1)$. Si el inicio es el origen no se usa ningún corte interior.

En la lectura opuesta se refleja (2) en $[jx_{m-1}-R,jx_{m-1}]$ para el corte antiguo con $j$ centros. La excepción del origen se vuelve el total antiguo, siempre servido. La compensación de $D/(m-1)$ es exacta salvo el descuento $r_{m-1}/(m-1)\le1$. La diferencia restante $4d-6\sigma-4=2\sigma+4$ alcanza estrictamente para la zona de longitud uno. No sería lícito eliminar antes de tiempo la masa de la base en el promedio antiguo.

## Cuarta ronda. Aplicación a varias franjas

Al pasar a la base ampliada, en un grupo ordinario por el centro actual puede haber un centro de una franja anterior y a lo sumo $K_0$ de masa de la base original. No puede haber dos de esos centros en ese grupo. En la recta por dos centros de una aplicación no puede haber ninguno de franjas anteriores. Por ello sirven $A=M_{i-1}+K_0$ y $K=K_0$, incluso con rectas largas. La palabra de la primera letra de la franja siguiente se prepara como última palabra de la aplicación actual. El grupo que la enlaza con su segundo centro es ordinario y de masa a lo sumo $K_0$ por el mismo argumento. Con franja intermedia unitaria el segundo centro es el que comienza la siguiente, o el último libre en el último paso. La entrada se conserva en la proyección antes de insertar esa primera letra y no se la inserta dos veces.

## Quinta ronda. Verificación de la mejora a $2A$

Releí la versión actualizada con $P=5d$, $R=a+9d+3\sigma$ y $b\ge2a+13d$. Al apartar $r_m$ para el alto, el bajo aún dispone de su necesidad total porque la necesidad final alta incluye al menos $P$ y $r_m\le1\le P$. La suma de las necesidades exactas se cubre por la misma cuenta de objetivos finales. Al redondear el bajo por defecto se deja al alto al menos toda su necesidad exacta. En el alto se toma el primer corte que alcanza o supera cada meta acumulada de relleno. Si una meta queda cubierta por el exceso anterior no se avanza. La última meta se alcanza siempre y el error está entre cero y $a$ en cada paso.

Al pasar de bajo a alto se suman los errores de ambos sentidos con signo positivo. El avance entre $P$ y $P+2a+\sigma$ deja al menos una unidad de margen en el bloque viejo. En el regreso se restan ambos errores, y los extremos $b+d-P-2a$ y $b+d+2\sigma-P$ están entre cero y $b-1$. Para el enlace par vale $P-d-\sigma=1+(P+2d)/2$, y el corte superior del lado bajo tiene exceso a lo sumo $a+P-1$. El siguiente inicio del lado alto da a lo sumo $a+P$ de exceso. Se cubren los cortes centrales y los extremos.

En las filas posteriores la cota de $m=3$ mejora a $9d+3\sigma$ y para $m\ge4$ se usa $2(P+d)/m\le3d$. Las dos caben en el nuevo $R$. El término que asegura las ventanas queda
$$
 b-R-a-3\sigma-4\ge4d-6\sigma-4\ge1 .
$$
La cota del corolario es ahora $2M_{i-1}+26\Delta_i+28K_0$, al sustituir $A=M_{i-1}+K_0$ y $K=K_0$. No encontré ninguna adaptación omitida.

**Dictamen favorable** para la versión con $2A$. La mejora de redondeo la propuse durante la revisión y el autor de la nota la incorporó a la prueba.
