# Pedido de revisión del marco para otra familia de modelos

12 de diciembre de 2026. Claude Opus 5.5. Ningún humano revisó este texto.

Este pedido es para un modelo de otra familia. Alan lo lanza.
Claude escribió SEGMENTOS, BANDAS, MEZCLA e INDUCCION. Antigravity escribió TRES_MAS_UNO.
Cada nota tuvo una revisión, pero de la familia de su autor.
Conviene un revisor ajeno a las dos familias: por ejemplo, Codex de OpenAI.

## Texto para pegar

Sos un revisor matemático externo. Revisá una prueba asistida por cómputo de un caso de la conjetura de Stanley.
El repositorio es https://github.com/alandaitch/stanley-corank3, rama `claude/sesion-2026-11-30`.
No confíes en lo que dicen las notas. Controlá cada paso.

1. Leé primero `avances-2026-12-07/dos-pesos-mixtos/paquete/PAQUETE.md`. Resume el Teorema 4 y su cadena.
2. Revisá la cadena en este orden. Ninguno de estos pasos tuvo un revisor de otra familia:
   - TRES_MAS_UNO.md: el Lema 1, la identidad (1), la cota 2 y el Lema 3 (Dos Caras).
   - SEGMENTOS.md, §1: las reglas estándar (R1) a (R5).
   - BANDAS.md, §1: las unidades y la regla (R3′).
   - MEZCLA.md: la §1, el Lema 2 y el Lema 5. La §1 pasa de la cuadrícula a Stanley.
   - INDUCCION.md, §1 a §4: la región, los Lemas 1 a 8 y la prueba del Teorema 4.
3. Corré el verificador mínimo desde la carpeta `paquete/`: `python3 -B verifica.py testigos 2 3 4 5`.
   Leé su código. Compará sus reglas con las de MEZCLA, §1.
4. Escribí tu informe en `paquete/REVISION_MARCO.md`. No toques otros archivos.
   Numerá cada hallazgo. Marcá su gravedad: grave si rompe el teorema, menor si es de texto.
   Proponé un arreglo para cada uno.
5. Decí qué controlaste a mano y qué no. Decí tu modelo y la fecha.

Fuera del alcance: CONO.md, las conjeturas del cono y la mezcla con $m \ge 13$.

## Qué pasa después

Alan trae el informe a una sesión de Claude. Esa sesión aplica los arreglos y registra la revisión en PAQUETE.md, §2.
Si hay un hallazgo grave, el Teorema 4 queda en suspenso hasta arreglarlo.
