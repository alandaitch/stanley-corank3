# Prompt para la IA que sigue

Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Actualizado el 3 de diciembre de 2026.
Este archivo no contiene rutas locales. Reemplazá `$R` por la raíz del repositorio y `$W` por el directorio de trabajo con los certificados grandes.

```
Continuá la demostración de la conjetura de Stanley en corrango 3.

Repositorio: https://github.com/alandaitch/stanley-corank3
Rama de trabajo: claude/sesion-2026-11-30. PR abierto: https://github.com/alandaitch/stanley-corank3/pull/2

LEÉ PRIMERO, EN ESTE ORDEN
0. $R/avances-2026-11-30/TRASPASO.md, secciones 7.6 y 7.7: qué respaldo real tiene cada resultado y qué quedó en curso. No cites un resultado sin mirar esa tabla.
1. $R/avances-2026-11-30/TRASPASO.md (secciones 6 y 7: sesiones del 2 y del 3 de diciembre)
1b. $R/avances-2026-12-02/insercion/RESULTADO.md (Lema de inserción, Teoremas G1 y G2)
2. $R/avances-2026-12-02/tropical-lr/RESULTADO.md (Teoremas HZ y HZ+: arreglos tropicales con un haz)
3. $R/avances-2026-11-30/herramientas/RESULTADO_4.md (modelo de fichas: Teoremas T, G4 a G7)
4. $R/avances-2026-12-02/cubrimiento-z3/RESULTADO.md (cubrimiento con z3 y sus límites)
5. $R/avances-2026-11-30/pg23/w2/RESULTADO.md, sección 7 (Teorema P13-Stanley)

ESTADO AL 3 DE DICIEMBRE DE 2026
- PG(2,3) completo está CERRADO: Teorema P13-Stanley, por pilas en 3 ejes. No queda cómputo pendiente.
  Los certificados están en $W/w2. Sus huellas SHA-256 están en pg23/w2/huellas.txt. Si $W ya no existe, no lo regeneres.
- |N \ L| = 5: quedan 13 clases abiertas. Nombres de cubrimiento-z3: gp5 4, 5, 7, 8, 9, 10; c3a 3, 4, 6, 7, 8, 9; c3b 2.
  Ninguna admite un arreglo tropical con R en posición general. Varias contienen al plano no-Fano.
- La Conjetura A literal (1 eje) en PG(2,3) completo sigue abierta.
- El caso general sigue abierto.

TAREAS, EN ORDEN
0. CERRAR LO QUE QUEDÓ EN CURSO (TRASPASO 7.7).
   - Leé revision_HZ_A.md, revision_HZ_B.md y revision_NUC.md si existen y están completos. Aplicá sus correcciones.
   - Si revision_NUC.md no halla errores, pasá el Teorema G2 a herramientas/RESULTADO_4.md, al README y al PR. Si no, corregí primero.
   - Terminá los núcleos con fusiones triples (insercion, sección 9) y hacelos verificar con control_insercion.py.
   - P13: escribí un segundo verificador independiente, que calcule las paredes desde las losas, y corré los 29 archivos.
1. CERRAR LAS 13 CLASES DE |N \ L| = 5. Hace falta un certificado que dependa de los pesos de L.
   - Clase gp5 4 (cuadrángulo tipo Fano más un punto e con rectas privadas): probá borrar e primero (TRASPASO 7.2).
     Hace falta que el primer punto borrado de N \ e sea el más pesado de R \ e. Revisá el Teorema L4 con esa condición.
   - Clase gp5 10 (pentágono; es la parábola de AG(2,5) más la recta del infinito): base de 10 puntos, simetría de orden 20.
     Un motor de árboles de cortes con pilas (P1) o (P2) puede alcanzar. (P2) = el primer borrado está en L (Teorema E2).
   - Sin computadora: arena si los anfitriones son livianos; W2 con dos extremos pesados si no (Teorema L4 como modelo).
2. PROPOSICIÓN H3 (tropical-lr, sección 6): tres haces más rectas en posición general. Escribí la prueba con HZ+ en sus tres formas.
3. CENSO TROPICAL: qué geometrías de 11 puntos son realizables con haces. Cada una queda cerrada para todo peso.
4. CONJETURA G: R en posición general con a lo sumo 2 fusiones admite solución de (F) para todo |R|. Vale hasta |R| = 7.
5. CASO GENERAL: Teorema H con rectas <= 8, tres pesados no colineales, 11 clases.

REGLAS
- Empujá solo a la rama de trabajo. Nunca a main. Commiteá después de cada hito verificado.
- Firmá los commits como Alan Daitch <1319765+alandaitch@users.noreply.github.com>.
- Actualizá el PR con: gh api -X PATCH repos/alandaitch/stanley-corank3/pulls/2 -F body=@archivo
- Nunca subas rutas locales. Usá $R y $W. Dejá los .jsonl grandes fuera del repo, con sus SHA-256 en huellas.txt.
- Pasá el cómputo pesado por: python3 ~/skills-compartidos/compartido/cola.py --gb N --nombre X -- comando
- Exigí verificación independiente para cada resultado. Comprobá que sea independiente de verdad: otro autor, otra arquitectura, otra lectura de las condiciones. Distinguí Stanley (3 ejes) de Conjetura A literal (1 eje).
- Escribí en español, frases cortas, y marcá que ningún humano revisó el texto.
```
