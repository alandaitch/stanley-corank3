# Revisión adversaria del Teorema B (informe.md, sección 5)

## (a) Errores o huecos reales

No encontré ninguno.
Rehice cada desigualdad de 5.1–5.6.
La reducción cubre todo primer fallo.
Una salida con resto positivo exige c ≥ c_0 y M_H > K ≥ J+2.
Esa condición da (11), entonces c_0 > 0, y vale (7).
Los casos borde cierran:
- Ronda 1: restos R_ℓ < k distintos, filas exactas libres.
- R_i ≤ k: el nivel sale en la ronda 1 o paga k exacto.
- Nivel 1: sale solo con q = 0, primero, con f_0 y f_1.
- Resto nulo antes de uno positivo: lo excluye la diferencia estricta.
- Bloque: un par con bloque implica bloque en todo índice menor. El prefijo es consistente.

## (b) Pasos correctos con justificación escasa

1. (9) omite la cuenta Σ q_h ≤ C_k(P_B)/B ≤ (B−1)/2.
2. La inducción de bloque en 5.2 omite el caso t = H+1, donde la suma vacía da i+1.
3. En 5.4 la cota correcta es 3H−3. El texto usa 3H−2, más débil y válida.
4. "Detener el recorrido cuando Q_H < 2" necesita aclarar que Q_h decrece con h. No cambia el conteo.
5. La cota J−i ≤ B−3 de A_0 vale. La cota exacta es B−4.
6. La sección depende del lema 2 para D original: existencia de f_p. No la revisé en profundidad. REVISION_D §2 la verificó.

## (c) Verificación

A mano: 5.1–5.6 completas, incluidas (5), (8)–(12), G y la identidad de 5.6.

Por código (`cert_propio.c`, en C, escrito desde 5.5):
- Recorrí 20.175.227 ternas (H,k,B).
- 19.413.635 ternas tienen U > Hk. La cifra coincide con `decidir_d.log`.
- Los conteos por H coinciden uno a uno.
- Excepciones: 0. Fallan ambas desigualdades en 16.767.743 ternas. Solo F falla en 2.505.374 y solo G en 140.518. La suma de "tempranos" del registro da 140.518.
- Sin la parada en Q_H < 2 obtengo el mismo total.
- Sondeos fuera de la caja dan 0 excepciones. Probé H=1..40 con k ≤ 2000, y k ≤ 20000 con B ≤ 400.
- El C++ cuenta 352.392.950 cuaternas (B,k,H,i). La diferencia viene del índice i explícito. No es una discrepancia.

Ataque (`ataque.py`, cuatro semillas, 22.575 espacios reales):
- Familias: PG(2,q) y AG(2,q) con q ≤ 13, planos con puntos borrados y uniones de rectas en posición general.
- También tangentes a cónicas, cruces, rectas concurrentes con y sin centro, y la familia de pares (incluye 120 puntos, 16 rectas de 15).
- También espacios abstractos al azar con segunda recta larga: J hasta 37, J/√k hasta 3,47, 11.662 casos con J² > k.
- `algo_d` devolvió None: 0 veces.
- Mi D instrumentado coincidió siempre con `algo_d`.
- Probé cada par saliente con resto positivo: siempre vale c < c_0 o bloque. Ningún par quedó sin garantía.
- Solo 42 pares necesitaron únicamente la vía por diferencias.

Leí los dictámenes al final. Coinciden con mi lectura. No agregan huecos.

## (d) Veredicto

El Teorema B queda probado, salvo detalles de redacción.
El resultado depende del lema 2 y de la corrección del certificado finito.
Reproduje el certificado de forma independiente con cifras idénticas.
