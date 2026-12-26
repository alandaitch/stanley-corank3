# Revisión independiente de Franja inferior

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Franja inferior](FRANJA_INFERIOR.md), §§1 a 3.
El enunciado pide agregar un punto de peso uno.
Los pesos del rayo largo solo intervienen mediante su suma.

En el plano de índices, el perfil es el conjunto
$$
       \{(l,z):l+z\le D-2,\ l<a+b\text{ o }z<c\}.
$$
En particular su coeficiente de grado $i$ es $\min(i+1,D-r)$ hasta $D-2$.
Todo maximal tiene grado $D-2$.
Si una coordenada umbral es cero, queda una sola de las dos franjas.
Ambas no pueden ser cero pues $D>r$.

Los dos caminos pasan por $(a,b)$ y jamás exceden $a$ en la primera coordenada.
Por la ausencia de $\alpha$, el perfil cubre la intersección anterior con el camino.
Restar ambas variables planas a una esquina usa el grado $D-4$ prescrito.
La cuarta condición solo requiere estudiar el ingreso al hueco del perfil.
Con $a,b>0$, el primer camino puede fallar únicamente en $(a,b-1,c+r-2)$.
Si falla, se pierde necesariamente $(a-1,b,c+r-2)$.
Este último sería el único candidato superior para el segundo camino.
En los grados menores basta restar la variable transversal y subir por $z$.
La primera coordenada queda $a-1$ en ambas elecciones.
Si $a=0$ o $b=0$, el primer camino basta.

Verifiqué las aplicaciones por el primer coeficiente de déficit del numerador.
Para $r=4$ basta cualquier ausencia en $D-4$ con primera coordenada mínima.
Para una única recta larga, sus múltiplos agotan el déficit hasta ese grado.
Sugerí permitir otra recta de cuatro puntos mediante el único ausente adicional.
La versión final incluye esta mejora.

## 2. Control propio

Preparé el [programa](revision_franja_inferior/control.py) y el [registro](revision_franja_inferior/control.log) antes de consultar el programa original.
Enumeré los conjuntos no vacíos de maximales sin múltiplos de la ausencia prescrita.
Rechacé los que incumplen la franja.
En cada caso marqué directamente las caras desplazadas y las esquinas nuevas.
Por divisibilidad obtuve su serie y la comparé con la serie esperada.
Comprobé también la monotonía y la regla de la recta sobre la capa completa.
Para el primer camino contrasté el fallo con la condición puntual del §2.
Si fallaba, comprobé el segundo camino.

| Grado previo | Masa del rayo | Primer camino | Segundo necesario |
|---:|---:|---:|---:|
| 2 | 4 | 19 | 0 |
| 3 | 4 | 578 | 8 |
| 3 | 5 | 38 | 0 |
| 4 | 4 | 26469 | 556 |
| 4 | 5 | 2155 | 24 |
| 4 | 6 | 75 | 0 |

## 3. Segunda lectura

Revisé el §4, el programa original y el texto final.
Los 588 fallos del primer camino quedaron cubiertos por el segundo.
En el ejemplo de siete puntos, $(1,0,3)$ pertenece al ideal.
Las alternativas restantes usan $(0,1,3)$ y $(0,0,4)$, ambos ausentes.
El segundo camino evita esa prueba.
Reproduje el registro original sin diferencias.

Sin objeciones pendientes.
