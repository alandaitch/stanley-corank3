# Suma los renglones de cor2. Uso: awk -F'|' -f suma_cor2.awk registro
function num(texto, clave,    r) { r = texto; if (!sub(".*" clave "=", "", r)) return 0; sub("[^0-9].*", "", r); return r + 0 }
/con_cadena=/ {
  n++
  k = 1
  while (k < NF && $k !~ /con_cadena=/) k++
  c += num($k, " C"); sc += num($k, " sin_continuacion"); fa += num($k, "cadena\\)"); cc += num($k, "con_cadena")
  pa += num($(k + 1), "C,C'"); dc += num($(k + 1), "dif_cadena"); dn += num($(k + 1), "dif_continuacion")
  p0 += num($(k + 2), " sin_continuacion"); p1 += num($(k + 2), " fallas"); p3 += num($(k + 2), "pares con cadena")
}
END {
  printf "ventanas=%d | C=%d sin_continuacion=%d fallas=%d con_cadena=%d | pares=%d dif_cadena=%d dif_continuacion=%d | pares sin cadena: sin_continuacion=%d fallas=%d ; pares con cadena=%d\n", n, c, sc, fa, cc, pa, dc, dn, p0, p1, p3
}
