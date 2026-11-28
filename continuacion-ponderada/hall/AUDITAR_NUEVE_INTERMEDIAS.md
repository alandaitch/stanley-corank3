# Formato de los certificados intermedios de nueve clases

Los archivos con sufijo dic.cert.gz usan una lista compartida de pilas en coordenadas fijas.
Su primera línea contiene las máscaras de triples del representante no etiquetado.
Cada línea siguiente comienza con el rango lexicográfico de una permutación de nueve objetos.
Esta permutación convierte los vértices del representante en etiquetas de pesos crecientes.
Los números restantes identifican pilas.
Una entrada prefijada con + introduce una nueva pila en el diccionario general.
Una entrada sin prefijo usa el índice de una pila ya introducida.
Los índices del diccionario empiezan en cero.
Todas sus pilas usan las coordenadas del representante inicial.

El programa diccionario_pilas_nueve.cpp con argumento d realiza la traducción inversa.
Recibe por entrada estándar los datos descomprimidos.
Devuelve el formato común de los archivos con sufijo cod.cert.gz.
La expansión se comparó byte por byte cuando se retiraron los intermedios.

Cada línea común contiene las máscaras de sus triples en orden numérico creciente.
Después del carácter : enumera los códigos de todas las pilas para esa etiqueta.
Las aristas opcionales son las parejas no contenidas en sus triples.
Se numeran desde cero en orden lexicográfico de extremos crecientes.
Una máscara de aristas añade unidades a las correspondientes parejas.

Para decodificar una pila P, se divide primero su entero por 9!.
El residuo codifica una permutación lexicográfica de centros, numerados desde cero.
Para cada centro q, S contiene los puntos que ya entraron.
Sus grupos excepcionales verdaderos se obtienen intersectando S con las triples por q.
Se omiten intersecciones vacías; los vértices restantes de S forman grupos individuales.
Los grupos se ordenan inicialmente por máscara numérica.
Si hay h grupos, se divide el cociente pendiente por h!.
El residuo codifica su permutación lexicográfica.
La lectura completa exige cociente final cero.

## Cobertura simbólica

Una pila debe cubrir un subconjunto de máscaras de aristas opcionales.
Se verifica que la unión de estas coberturas sea todo el cubo booleano por etiqueta.
No hay obligación de que una pila cubra exclusivamente ciertas máscaras.
Las condiciones siguientes dependen, en cada transición, sólo de las aristas incidentes pertinentes.

Cada fila tiene prefijos excepcionales acumulados M₁,…,M_f.
Su valor es w(M_i) más la cantidad de vecinos previamente marcados del centro en M_i.
La última posición del tramo es su costura, H+η.
Necesitamos testigos para cada corte antiguo propio anterior a la costura.
Además se exige testigo para todo H+m, con η≤m<η', si H+m>0.
No hace falta probar la costura por otros medios cuando η'≤η.
La demostración de colas unitarias aparece en NUEVE_CON_DIEZ_TRIPLES.md.

Sean c un valor antiguo, u el peso del centro recién incorporado y d₁,…,d_s los nuevos.
Basta que algún d_j cumpla c≤d_j≤c+u en todo el cono creciente.
También sirve el control por brechas.
Exige d₁≤c+u, c≤d_s y, para cada pareja sucesiva a,b, alguna desigualdad siguiente:

    c≤a,       b≤c+u,       b−a≤u+1.

Cada desigualdad se prueba en el cono w_i=2+Σ_{j≤i}t_j.
Esto equivale a comprobar el término constante y todos los coeficientes no negativos.

El decodificador decodificar_pilas_nueve.cpp recompone el listado extenso de máscaras cubiertas.
Se compila con -DPAREJAS_LIBRES=9 para nueve triples, y con 12 para ocho.
Un control independiente puede pasar directamente de la pila factorizada a las ventanas.
Así evita escribir el listado extenso, que resulta mucho mayor que el certificado.
