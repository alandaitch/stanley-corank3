# Intentos: lema de extensión E(d)

Fecha: 29 de noviembre de 2026. Autor: un sistema de IA. Sin revisión humana.
Plazo recortado por el coordinador: cierre a las 06:55 UTC.

## 1. Medición por estados (`ext.py`)

- Estados: prefijos de pilas tropicales voraces al azar. Catálogo de 4 a 8 puntos. Con y sin pesos.
- Elementos nuevos: paralelo a cada punto; punto nuevo con $d=0,1,2,3$ rectas previas disjuntas.
- Búsqueda exhaustiva del paso, con tope de 4.000 nodos. Una sola prueba llegó al tope.
- Verificador propio en cada paso hallado. Ningún rechazo.
- Resultado: 0 fallas de punto nuevo en 68.861 pruebas. 953 fallas de paso paralelo.
- Registros: `registros/tabla_unos.txt`, `registros/tabla_pesos.txt`, `registros/fallas_*.txt`.

## 2. Paso de eje con piso de intervalos

- Idea: todas las caras suben por $z$; las caras nuevas son el tipo de intervalos en $z=0$.
- Sale del Teorema 2.3 con la partición de eje. (C1′) y (C2) son triviales.
- Resultado: criterio exacto (Proposición A′). Prueba E(0) con pesos ≤ 2 sin pedir nada del certificado.
- Límite: con pesos ≥ 3 pide un orden y un eje con ciertos monomios fuera de $\Gamma$. Sin prueba general.

## 3. Paso de eje para E(1): cae

- Con pesos uno y $|L|\ge3$ pide un monomio de grado $n-|L|$ en dos variables fuera de $\Gamma$.
- Contraejemplo: recta de 3 puntos más 3 genéricos, $T$ = grado 3 sin $xyz$.
- Ahí vale la firma "sube la coordenada mayor". No la probé como regla general.
- En los datos el paso de eje falla en 75 de 31.106 pruebas de E(1).

## 4. "Repetir es gratis": cae por estados

- Contraejemplo de masa 5: $U_{3,4}$, pesos $(2,1,1,1)$, $T=\{z^2,xz,xy\}$.
- El estado es alcanzable. La variante tipada tampoco lo infla.
- Lo que sí vale: repetir el punto recién insertado por el paso de eje (Proposición C).

## 5. Todos los certificados chicos (`exh0.py`)

- Prueba E(0) y E(1) sobre todos los certificados, no sólo los alcanzables.
- Resultado en `registros/exh_4.txt` y `registros/exh_5.txt`. Ver la sección 2 bis de `RESULTADO.md`.

- 4 puntos, pesos ≤ 3: 9.501 certificados. E(0) por eje en todos. E(1): 54.588 de 54.588.
- 5 puntos, pesos ≤ 2 (cortado): 21.050 certificados. E(1): 187.052 de 187.052.

## 6. Invariante "estado bueno" (`inv.py`): cae para el paso paralelo

- Bueno: todo punto presente admite un paso paralelo.
- Punto nuevo desde estado bueno: siempre hubo sucesor bueno (1.223 de 1.223 decididas).
- Paso paralelo desde estado bueno: 23 de 1.027 sin sucesor bueno.
- Conclusión: mirar un solo paso paralelo hacia adelante no alcanza.

## 7. No hecho

- Punto fijo mayor de "todo elemento tiene un paso hacia la clase".
- Variante tipada del lema de extensión.
- Medición "un generador por recta" en los estados.
- Firma explícita para E(1) y E(2) generales.
