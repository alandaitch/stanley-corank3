# Presupuestos firmados para D′

Sea N una matroide de rango tres sin lazos.
Su simplificación tiene puntos p de peso entero positivo a_p.
El peso de una recta es w_L=Σ_{p en L}a_p.
Sea n el peso total. Elegimos una recta máxima de peso K.
Tomamos k=n−K; el segundo peso lineal es J+2.
Sea d_p la cantidad de rectas por p.
Las referencias al algoritmo remiten al [informe inicial](../../continuacion-2026-11-27/informe.md).
Para j≥1 definimos

    β_j = #{L secundaria: w_L≥j+2} − Σ_{a_p≥j+2} (d_p−1).
    R_i = Σ_{j=i}^J β_j.
    b′ = #rectas secundarias − Σ_{a_p≥2}(d_p−1).

**Criterio.** Exigimos β_j≥0 para 1≤j≤J, J<k y

    b′≥⌊k/2⌋+C(J,2)+J−1.

Para cada i≥2 con R_i>0 y R_i≠k exigimos δ=β_{i−1}≥1 y

    R_i−k ≤ δ+(i+1)C(δ,2).

Entonces D′ construye un ideal puro con el h-vector del dual.
Las β_j pueden aumentar entre índices sucesivos.

*Prueba.* Cada punto pertenece a dos rectas distintas como mínimo.
Alguna secundaria por p tiene peso mayor que a_p.
Por eso J alcanza todos los términos correctivos.
El tablero mantiene K filas de largo k y las k−1 longitudes inferiores.
Su área A cuenta los pares de elementos no contenidos en la recta elegida.
Cada par paralelo fue contado d_p−1 veces de más por las rectas.
En consecuencia,

    Σ_sec C(w_L,2) = A+Σ_p(d_p−1)C(a_p,2).

Un objeto de peso u≥2 aporta C(u,2)−1 a 2R₁+R₂+…+R_J.
Esto sale sumando las diferencias lineales (u−i−1)^+.
Las rectas suman esa contribución.
Cada punto de peso mínimo dos la resta d_p−1 veces.
La cuenta previa resulta en

    A=b′+R₁+Σ_{i=1}^J R_i.

Una prueba idéntica incluye u=2, cuya contribución es cero.
Los puntos de peso uno no aparecen.

Las necesidades iniciales son no crecientes, pues β_j≥0.
Al principio todas las ofertas de D′ valen k, por K≥J+2.
Los niveles con R_i=k reciben k. Sus necesidades posteriores valen cero.
Cuando R_i<k es positivo, su vecino superior le lleva al menos una unidad.
Así las primeras salidas positivas decrecen estrictamente y caben en sus ofertas.

En una ronda posterior, fijemos i≥2 activo, con necesidad positiva.
Ambos niveles i−1 e i recibieron ofertas regulares anteriormente.
Entonces R_i>k. La diferencia de necesidades vale δ−c.
Aquí c cuenta las ofertas regulares anteriores de i menores que k.
La cota de vida del algoritmo da

    k+c+(i+1)C(c,2) ≤ R_i−1.

El −1 usa la necesidad todavía positiva.
Por la desigualdad del enunciado resulta c<δ.
Así el nivel superior tiene necesidad estrictamente mayor.
Este razonamiento sólo usa rondas anteriores.
Permite justificar la existencia de ofertas antes de ejecutar la ronda nueva.

En efecto, con alguna demanda positiva en una ronda posterior, ν₁>0.
La demanda ponderada alcanza dos. Esto también vale en la primera ronda.
La amortización de reservas del informe se aplica sin cambios.
La identidad de área usa b′.
Con el margen exigido, una oferta inexistente obligaría a demanda ponderada ≤1.
Esta contradicción garantiza todas las ofertas.
Las ofertas comprimidas decrecen a lo sumo una unidad por nivel.
Los restos positivos posteriores decrecen, luego caben bajo sus ofertas.
La asignación a las propias filas y el intercambio validan las salidas.
Así D′ termina con las sumas R_i y cadenas (E1)–(E3).

La conversión numérica del informe produce composiciones anidadas y un ideal puro Γ.
Su grado máximo es n−3.
Sea B_c=β_{c−1} para c≥2.
La cuenta de cadenas garantiza exactamente B_c partes de tamaño c.
Para m≥3, el coeficiente en grado n−m del numerador del ideal es

    B_m−B_(m−1)−[m=K]=−#{L:w_L=m}+Σ_{a_p=m}(d_p−1),

aparte del término constante inicial.
Esto coincide con el numerador matroidal, obtenido agrupando por clausuras.
Las diferencias posibles entre numeradores empiezan en grado n−2.
Ambos polinomios de Hilbert tienen grado máximo n−3.
Al multiplicar una diferencia no nula por (1−y)³ se conserva su primer grado.
Por tanto los polinomios coinciden. □

El caso J=0 contiene únicamente composiciones con partes unitarias.
Se verifica mediante la misma identidad de coeficientes.

**Límite.** β_j negativo pediría una cantidad negativa de partes.
Eso excluye estas composiciones delgadas, sin refutar Stanley.
