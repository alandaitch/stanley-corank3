# Prompt para la IA que sigue

Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Este archivo no contiene rutas locales. Reemplazá `$R` por la raíz del repositorio y `$W` por el directorio de trabajo con los certificados grandes.

```
Continuá la demostración de la conjetura de Stanley en corrango 3.

Repositorio: https://github.com/alandaitch/stanley-corank3
Rama de trabajo: claude/sesion-2026-11-30. PR abierto: https://github.com/alandaitch/stanley-corank3/pull/2

LEÉ PRIMERO, EN ESTE ORDEN
1. $R/avances-2026-11-30/TRASPASO.md (la sección 6 es la sesión del 2 de diciembre)
2. $R/avances-2026-11-30/herramientas/RESULTADO_4.md (modelo de fichas: Teoremas T, G4, G5, G6, G7)
3. $R/avances-2026-12-02/cubrimiento-z3/RESULTADO.md (cubrimiento con z3 y sus límites)
4. $R/avances-2026-11-30/pg23/w2/RESULTADO.md (P13)

TAREAS, EN ORDEN
1. CERRAR PG(2,3) COMPLETO.
   - Mirá: tail "$W/w2/p13_g3_master.log"; cat "$W/w2/p13_r4_master.log"; cat "$W/w2/p13_r4_listo.txt";
     wc -l "$W/w2/ronda3"/r3_*.log | grep -v _cola; grep -h "SIN CERTIFICADO" "$W/w2/ronda3"/r3_*.log "$W/w2/ronda4"/r4_*.log
   - El vigía correr_p13_r4.sh corre ronda4 y los controles globales. No pises ningún .jsonl.
   - Si ronda4 dejó órbitas sin certificado, corré solo esas con otra regla (CORTE=0, 2 o 3), más HOJAS o SOLOG3=1.
   - Con errores 0 en todos los .ver y .coord y completo True en las dos listas: copiá las huellas SHA-256 a
     pg23/w2/huellas.txt, declará el Teorema P13-Stanley y el Corolario PG(2,3), actualizá RESULTADO, TRASPASO y el PR.
2. TEOREMA L5 (|N \ L| <= 5, todo peso). Sigue abierto para posición general con 3 a 5 fusiones, C3a y C3b.
   - Por cómputo: el cubrimiento con z3 no escala (ver cubrimiento-z3/RESULTADO.md, sección 5). Hace falta un motor más fuerte.
   - Sin computadora: fichas donde alcanzan; arena si los puntos de fusión son livianos; W2 con dos extremos pesados si no.
3. CONJETURA G: R en posición general con a lo sumo 2 fusiones admite solución de (F) para todo |R|. Vale hasta |R| = 7.
4. CASO GENERAL: Teorema H con rectas <= 8, tres pesados no colineales, 11 clases.

REGLAS
- Empujá solo a la rama de trabajo. Nunca a main. Commiteá después de cada hito verificado.
- Firmá los commits como Alan Daitch <1319765+alandaitch@users.noreply.github.com>.
- Actualizá el PR con: gh api -X PATCH repos/alandaitch/stanley-corank3/pulls/2 -F body=@archivo
- Nunca subas rutas locales. Usá $R y $W. Dejá los .jsonl grandes fuera del repo, con sus SHA-256 en huellas.txt.
- Pasá el cómputo pesado por: python3 ~/skills-compartidos/compartido/cola.py --gb N --nombre X -- comando
- Exigí verificación independiente para cada resultado. Distinguí Stanley (3 ejes) de Conjetura A literal (1 eje).
- Escribí en español, frases cortas, y marcá que ningún humano revisó el texto.
```
