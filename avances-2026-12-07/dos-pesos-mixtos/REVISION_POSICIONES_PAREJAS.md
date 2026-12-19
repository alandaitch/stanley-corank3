# Revisión del relleno por parejas de las posiciones fijas

13 de diciembre de 2026. Revisión independiente por otra instancia de Codex. Ningún humano revisó este texto.

Revisé la [prueba](POSICIONES_PAREJAS.md). El acortamiento del prefijo conserva el balance de [POSICIONES_FIJAS](POSICIONES_FIJAS.md).

- Hay a lo sumo $r-2$ huecos si hay más de una marca. El presupuesto descuenta por separado la unidad usada dentro de una parte mixta. Sumando solo hasta el penúltimo bloque queda fuera al menos un término de $A-r$. Ese término ya cubre la posible unidad del último bloque.
- Si se agotan las parejas al llenar los huecos, alcanza por masa total. Si no se agotan, en cada hueco queda a lo sumo una unidad pendiente. Las hay por el nuevo prefijo. Un salto de dos sigue sin prohibir cortes enteros en una ventana de ancho uno.
- Para la capacidad restante verifiqué la desigualdad cuadrática desde once. Las mitades enteras para $5\le n\le10$ con prefijo vacío dan $3,5,8,11,15,19$ al excluir la pareja final. Con tres marcas, prefijo uno y nueve o diez ordinarios se obtienen trece y dieciocho. La excepción de tres colineales se resuelve con la losa de la única marca.

La revisión es a mano. No encontré una brecha. La prueba sigue usando pesos enteros al normalizar por el común.
