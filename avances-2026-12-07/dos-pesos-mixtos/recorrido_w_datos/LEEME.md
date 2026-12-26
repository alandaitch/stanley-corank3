# Datos del recorrido reducido

*23 de diciembre de 2026. Ningún humano revisó este texto.*

Estos datos son la entrada de [control_recorrido_w.cpp](../control_recorrido_w.cpp). La nota es [RECORRIDO_REDUCIDO_W.md](../RECORRIDO_REDUCIDO_W.md).

## Las 298 palabras mínimas

[palabras_298.txt](palabras_298.txt) tiene un renglón por palabra. El primer número es $k$, la cantidad de letras de más. Las cifras 0 a 4 son clases. Los corchetes son parejas. Sale de [paso_por_clases.log](../paso_por_clases.log).

Corré esta orden en la carpeta `dos-pesos-mixtos`:

```sh
grep -o 'minima k=.*' paso_por_clases.log \
  | sed 's/minima k=\([0-9]\) parejas=\([0-9]\): /\1 /' \
  | LC_ALL=C sort -u > palabras_298.txt
```

## Las cuatro listas de cerradas finales

Pesan 11 MB. No están en el repositorio. Las escribe [tipo_l.cpp](../revision_parejas_tipo_l/tipo_l.cpp), con la opción `d`.

Corré estas órdenes en una carpeta aparte. `REPO` es la ruta de la carpeta `dos-pesos-mixtos`.

```sh
c++ -O2 -std=c++17 -o tipo_l "$REPO/revision_parejas_tipo_l/tipo_l.cpp"
./tipo_l 11 2 2 0 F 2 d | grep '^CERRADA' > cerradas_c11.txt
./tipo_l 12 2 2 0 F 2 d | grep '^CERRADA' > cerradas_c12.txt
./tipo_l 13 2 2 0 F 2 d | grep '^CERRADA' > cerradas_c13.txt
./tipo_l 14 2 2 0 F 1 d | grep '^CERRADA' > cerradas_c14_lado1.txt
```

Las cuatro órdenes tardan unos 95 segundos de procesador.

| Lista | Lados | Renglones | Con $p$ anterior a $h$ | SHA-256 |
|---|---|---|---|---|
| `cerradas_c11.txt` | dos | 576 | 288 | `864906dd7db2eec2f5c7f8984373b4314fd3a77d37eea1a3433f0d473d8c822b` |
| `cerradas_c12.txt` | dos | 10 528 | 5264 | `5a9c5845fc1ddf6fbaa15f31aea742d8b18ab17353af5b075267b743b2cb1454` |
| `cerradas_c13.txt` | dos | 70 720 | 35 360 | `d90c5ded563c63085b259707743a8091204d0cc178490bb745af84b678946b1b` |
| `cerradas_c14_lado1.txt` | uno | 86 352 | 86 352 | `35eace01c64bdd3db567d2613642b8a1f4cb4f826a48341ac9daeaa78edbc2cc` |

Con $c=9$ y $c=10$ no hay cerradas finales con dos parejas. Ver [PAREJAS_TIPO_L.md](../PAREJAS_TIPO_L.md), §3.
