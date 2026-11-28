# Revisión: hasta tres puntos dobles

## (a) Errores o huecos reales

No encontré errores ni contraejemplos.
Ninguna geometría auténtica cayó fuera de los regímenes declarados.

Hay un límite de cobertura empírica.
Las geometrías reales sólo alcanzaron quíntuplas residuales con J=5.
Las cajas de J=7 a 10 no recibieron ningún caso real.
Su corrección depende sólo de las relajaciones duales y la cronología.
No auditué esos programas línea por línea.

## (b) Pasos mal justificados o no revisados

- Tres dobles con J≤3, e≤1 o (J=4, K≤7) usan teoremas externos.
  Son masa seis, lápiz pesado, cuatro exteriores y séptuple.
  Comprobé que sus hipótesis se cumplen. No revisé sus pruebas.
- El lema 1 de dos dobles usa `RECTA_MAS_UN_CENTRO`.
  La frase «la primera cadena ocupa los K₂−2 niveles» vale por el recorte y R_J≥1.
  El texto no lo dice explícitamente.
- Rehíce la reducción con cotas elementales propias (`cotas_elementales.py`).
  Con T≤(k+1+√δ₂)/3 cierran J≥28 para tres dobles y J≥15 para dos.
  El tramo 17≤J≤27 de tres dobles depende sólo del barrido del material.
  Mis máximos de V acotan por arriba los del material en cada J≤16.
- La cadena analítica de `COTA_POR_NUMERO_DE_DOBLES` es correcta pero ajustada.
  La suma de constantes da 0,99907.

## (c) Qué verifiqué

A mano:
- La prueba de una doble: e≥k−1, e≥J(J−1), presupuesto y vida.
- El presupuesto b′=e+t−1−Δ y las cotas de uniones (1), (2) y (3).
- El caso J≥17 de dos dobles. Verifiqué los seis tipos de intersección.
- La cota de rango e+s≥U, la fórmula de R₁ y el lema del rectángulo.
- El argumento de e≤1 y la cota de rondas mT≤k+Σ(m−j−1)(1+h_j).

Por código propio (`nucleo.py`):
- h por conteo coincide con la fuerza bruta en 300 geometrías.
- D′ propio y la sección 4 dan 300 ideales válidos con pesos uno.
- 5.600 geometrías al azar dieron 315.204 ideales verificados.
  Usé PG(2,q) con q≤7, planos casi completos y rectas largas.
- 80.000 instancias dirigidas dieron 134.841 ideales más.
  Usé planos afines con dobles al infinito, grillas y espacios abstractos.
- Cero fallos fuera de las exclusiones declaradas.
- Todos los fallos residuales cayeron en las tablas archivadas.
  El buscador del material los cobró. Mis ideales verificaron.
- 25.826 perfiles de dos dobles: D′ propio cobró todos. Verifiqué 392 ideales.
- 96 ideales directos de tres dobles: todos verificados con h propio.
- 4.660 certificados de J=7: cadenas legales.
  12.459 destinos en rectángulos legales. Verifiqué 35 ideales.
- Verifiqué identidades de área, presupuesto y R₁ en 18.000 elecciones reales.

## (d) Veredictos

- Una doble: probado.
- Dos dobles: probado salvo detalles. Depende de `RECTA_MAS_UN_CENTRO` y `CUATRO_EXTERIORES`.
- Tres dobles: probado salvo detalles, con más riesgo.
  Depende de enumeraciones extensas y de cinco teoremas externos.
  Para J≥7 la evidencia es sólo computacional e interna.
