# Segunda verificación de los diccionarios de nueve excepcionales

La clasificación considera nueve clases excepcionales y un fondo de unidades.
Los supuestos geométricos y el pegado figuran en la [demostración principal](../hall/NUEVE_OCHO_TRIPLES_Y_FONDO.md).
Esta auditoría comprueba las tablas intermedias con ocho o nueve triples internas.

El [primer revisor](rev_nueve_intermedias.cpp) lee directamente los diccionarios compactados.
Reconstruye las permutaciones por división factorial y todas las filas de cada pila.
Obtiene las aristas opcionales de los pares que ninguna triple interna ocupa.
Evalúa los prefijos excepcionales, sus costuras y las ventanas para todo el cono ponderado.
Trata exactamente las desigualdades afines mediante las diferencias de pesos consecutivos.
Una brecha también puede cubrirse con distintos testigos según los pesos.
La unión de las pilas certificadas debe cubrir todas las decoraciones de aristas.

El [segundo revisor](rev_nueve_claves.cpp) reconstruye todos los etiquetados en cada órbita.
Recalcula las rutas por dos extremos con [su propia implementación](rev_nueve_por_extremos.cpp).
Compara los conjuntos completos de claves, además de sus tamaños.

| Triples internas | Órbitas | Claves residuales | Firmas verificadas | Pilas examinadas |
|---|---:|---:|---:|---:|
| Nueve, no regulares | 9 | 703.320 | 360.099.840 | 10.004.133 |
| Ocho, diccionarios generales | 12 | 130.392 | 534.085.632 | 3.362.214 |

Los 7.560 residuos adicionales del tipo 158 tienen ocho triples y un punto aislado.
La [demostración del ancla](../hall/ANCLA_AISLADA_DE_PESO_LIBRE.md) los cubre.
Las nueve triples regulares se verificaron por separado.
Estas excepciones quedan fuera de los dos conteos anteriores.

Los registros comienzan en [tipo 142](rev_nueve_intermedias_142.log) y [tipo 73](rev_ocho_intermedias_73.log).
Los archivos homónimos con `claves` documentan la igualdad de conjuntos.

Desde el directorio local, se puede reproducir un tipo de cada familia.

```bash
c++ -std=c++20 -O3 rev_nueve_intermedias.cpp -o /tmp/revisar-nueve-firmas
c++ -std=c++20 -O3 rev_nueve_claves.cpp -o /tmp/revisar-nueve-claves
gzip -dc ../hall/nueve_cruzado_142_dic.cert.gz | /tmp/revisar-nueve-firmas
gzip -dc ../hall/nueve_cruzado_142_dic.cert.gz | /tmp/revisar-nueve-claves
c++ -std=c++20 -O3 -DEDGES=12 rev_nueve_intermedias.cpp -o /tmp/revisar-ocho-firmas
c++ -std=c++20 -O3 -DNTRIPLES=8 rev_nueve_claves.cpp -o /tmp/revisar-ocho-claves
gzip -dc ../hall/ocho_internas_73_dic.cert.gz | /tmp/revisar-ocho-firmas
gzip -dc ../hall/ocho_internas_73_dic.cert.gz | /tmp/revisar-ocho-claves
```

Los nueve identificadores verificados son 142, 145, 146, 147, 148, 149, 156, 157 y 159.
Los doce restantes son 73, 99, 100, 114, 115, 116, 117, 118, 119, 120, 121 y 122.
