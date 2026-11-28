"""Ejecuta los controles numéricos desde cualquier directorio."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
CONTROLES = """
raiz/disenos_firmados local/rev_steiner_firmado local/lista_y_parejas geometry/rayo_y_recta_pesada
geometry/tableros_virtuales hall/rev_tableros_ficticios
hall/rev_rondas_contadas
raiz/plantillas_de_cadenas local/rev_plantillas_cadenas geometry/tercer_rayo_cinco hall/rev_tercer_rayo_cinco
geometry/longitudes_separadas
local/rev_pegado_masa_cinco local/masa_seis_completa geometry/rev_ponderada_masa_seis
raiz/rayos_concurrentes_pesados hall/rev_lapiz_excesivo hall/anclas_reservadas_ilimitadas local/rev_anclas_con_reserva
geometry/escala_critica hall/rev_escala_critica geometry/fondo_libre_masa_seis geometry/recta_grande_masa_seis
geometry/obstruccion_masa_siete local/dos_grillas_masa_siete hall/excesos_con_unidades local/rev_modulos_masa_siete
hall/una_septuple_por_doble local/rev_maximo_fila
raiz/costuras_livianas raiz/costuras_simultaneas local/rev_costura_de_pisos local/rev_costuras_simultaneas raiz/rev_cuotas_compartidas
geometry/franjas_por_mitades hall/rev_franjas_binarias local/cilindro_de_un_rayo hall/rev_cilindro_un_rayo
hall/dos_columnas_revisar local/rev_placa_bipartita_completa hall/rev_identidades_placa
hall/rev_cuatro_dobles_geometrias hall/rev_celdas_cuatro_dobles
raiz/umbral_uniforme_panales geometry/rev_umbral_panal hall/pisos_intactos local/rev_pisos_intactos hall/rev_fusiones_panales geometry/panapesos
hall/panales_genericos geometry/rev_panales_genericos
raiz/unidades_en_posicion_general hall/rev_genericos_sucesivos geometry/perforacion_total_transversal geometry/perforacion_parcial_transversal geometry/perforacion_transversal_multiples hall/rev_perforacion_transversal hall/rev_todos_los_techos hall/dos_unidades_y_una_recta local/rev_dos_unidades_anclas geometry/rev_grillas_de_cada_largo
local/dos_simbolos_marcados local/simbolos_en_un_intervalo local/tres_rayos_con_un_peso_dominante geometry/rev_dos_simbolos_y_dominantes hall/rev_simbolos_latinos
raiz/levantar_a_simple hall/rev_reemplazo_simple hall/tandas_redondeadas geometry/rev_tandas_redondeadas
local/placas_cuatro_universales local/placas_reales_cuatro local/puentes_tres_cuatro geometry/rev_placa_doce hall/rev_puente_doce
local/bandas_con_espesores local/redes_latinas_ponderadas geometry/rev_redes_de_latinas hall/rev_tres_rayos_latinos
hall/pila_de_anclas_exteriores geometry/rev_contactos_recta local/rev_reserva_franjas
raiz/verificar_histogramas_cortos geometry/rev_momento_grado_uno raiz/grados_reales local/costuras_por_partes local/costuras_afines geometry/rev_dos_listas_y_cuotas
geometry/franjas_de_anchos_variables local/rev_franjas_binarias hall/franjas_impares geometry/rev_impares_atomos
hall/brazos_con_contactos local/rev_contactos_brazos hall/dos_listas_por_alturas
local/obstruccion_modular raiz/rev_obstruccion_modular geometry/tiras_heterogeneas hall/rev_paleta_heterogenea
geometry/rayo_tres_septimos hall/rev_rayo_tres_cuartos geometry/capas_transversales geometry/singletones_transversales local/rev_capas_td
geometry/tiras_alternas hall/rev_paleta_semimarcada geometry/tiras_polinomicas hall/rev_paleta_entera local/rev_areas_tercer_rayo
raiz/geometrias_recta_libre local/dos_listas_seis_real local/rev_semilla_siete_real hall/rev_semilla_tres_pisos
local/ocho_exteriores_reales geometry/rev_ocho_exteriores geometry/rev_dieciseis_dobles raiz/tres_dobles_geometrias
hall/nueve_dispersos_incidencias hall/fano_dos_anclas_incidencias hall/siete_modulos_incidencias
raiz/varios_pesos_tablero raiz/costo_por_lapiz local/rev_partes_distinguidas
raiz/semilla_exterior_firmada geometry/rev_extension_firmada
geometry/tercer_rayo_tres geometry/tercer_rayo_cuatro hall/rev_triangular_cuatro
raiz/sombras_mediana geometry/rev_automata_mediana local/sonda_dos_dobles geometry/rev_dos_dobles_incidencia
raiz/muchas_clases_dobles geometry/rev_varias_dobles
raiz/pegar_componentes_con_fondo local/rev_componentes_fondo
hall/nueve_afin_incidencias hall/clasificar_diez_triples_nueve
geometry/quinta_transversal hall/rev_presupuesto_cinco local/prolongar_maxima
local/recta_y_centro hall/rev_recta_y_centro local/rectas_privadas hall/rev_bloques_rectas_privadas
local/bloques_con_centro geometry/rev_bloques_centro hall/rectas_disjuntas_disenos geometry/rev_rectas_disjuntas
raiz/fano_y_aislado geometry/rev_fano_aislado hall/rev_fano_fondo
hall/clasificar_ocho_regular hall/ocho_regular_incidencias local/rev_ocho_contaminado geometry/rev_ocho_regular
raiz/dos_grupos_extremos hall/rev_dos_grupos_grandes raiz/tres_grupos_fila_fija
geometry/una_clase_moderada hall/rev_un_peso_asintotico
raiz/recta_con_secante hall/rev_colineales_un_grupo local/despegar_bosque local/despegar_poligonos geometry/rev_bosque_rado
geometry/restaurar_secantes local/rev_restaurar_secantes geometry/rev_concurrencias_bajas
hall/recta_y_exteriores_disenos geometry/rev_recta_cap
raiz/tablero_rayos raiz/rayos_reconstruidos local/rev_quitar_rayospobres
local/ferrers geometry/rev_ferrers local/perfil_simple geometry/rev_genericos_cuadriculas
geometry/una_clase_triple hall/rev_vida_clase_triple hall/disenos_y_caps geometry/rev_cap_mosaico hall/bosques_y_reservas hall/caps_steiner
raiz/una_clase_doble geometry/rev_una_doble
raiz/cinco_reservorio hall/rev_cinco_reservorio hall/rev_segundo_rayo
hall/caminos_fondo_homogeneo local/rev_brazos_nucleo geometry/dos_rayos_independientes
raiz/unir_certificados raiz/recta_comun hall/rev_pegado_certificados hall/rev_nucleo_comun
local/muchos_centros geometry/rev_muchos_centros
geometry/columnas_transversales geometry/inflacion_por_columnas geometry/recortar_columnas
geometry/recta_libre_transversal geometry/transversal_pesos_rayos hall/rev_matriz_transversal hall/rev_recortes_y_rayoponderado
local/tres_centros_universal geometry/rev_universal_tres
raiz/cubo_cuarto hall/rev_cubo_y_piso geometry/rev_cubo_cuarto raiz/fondo_abundante local/rev_fondo_abundante
local/cinco_masas_espacios local/ciclo_sin_inicio geometry/banda_rayos geometry/banda_rellena hall/rev_banda_de_rayos hall/rev_franjas_de_rayos
raiz/anclas_dominantes raiz/dos_listas_en_recta hall/rev_dos_listas_recta
raiz/mayor_y_parejas local/rev_pared_holgada raiz/generadores_minimos geometry/rev_generadores
local/ciclo_guardas local/ciclos_guardas_distintas local/antipodas local/distancia_tres local/sonda_cola_ciclo
geometry/rev_guardas geometry/rev_guardas_dos_casos local/tres_masas_completo geometry/rev_tres_masas
geometry/rectangulos_dos_longitudes hall/rev_dos_longitudes hall/incidencias_frontera hall/incidencias_modulos hall/ejemplo_racional_dos_colores hall/unir_dos_colores
raiz/pila_por_incidencias raiz/cono_toda_geometria geometry/rev_cono_geometria
local/ejemplo_concatena_seis hall/monocromas_o_arcoiris local/rev_monocromas_arcoiris
hall/validar_steiner_tres geometry/rev_steiner_ag geometry/rectas_exteriores local/rev_rango_bloques
geometry/rectangulos_cerrados hall/rev_rectangulos_cerrados
raiz/dos_lapices_caminos local/rev_dos_lapices local/verifica_dos_ordenes
hall/minimos_dos_extremos local/rev_minimos_extremos
hall/tres_pesos_sin_arcoiris local/rev_tres_sin_arcoiris hall/tres_pesos_con_arcoiris geometry/rev_arcoiris
geometry/cuadrados_consecutivos geometry/cuadrados_mixtos hall/rev_teselas_uniformes hall/rev_teselas_semigrupo
local/resto_fano geometry/rev_resto_fano
raiz/dos_rayos_privados local/rev_dos_rayos_privados
raiz/dos_rectas_todas local/rev_dos_rectas_todas geometry/cinco_lineas_real hall/rev_cinco_general
hall/cinco_concurrentes local/rev_cinco_concurrencias geometry/cinco_concurrencias
local/tres_pesos_binarios local/semilla_tres_masas geometry/rev_tres_masas_y_binario_impar geometry/rev_modulos_binarios
raiz/lapiz_transversal local/rev_lapiz_transversal geometry/rev_tres_ordenes
raiz/tres_rectas_libres raiz/rev_cuatro_rectas hall/cuatro_rectas hall/racional_cuatro_rectas hall/rev_tres_designadas
geometry/insertar_genericos local/una_cita_por_columna hall/rev_cita_columna
hall/caminos_minimos local/rev_minimos_caminos hall/arcoiris_multiplicidades
geometry/tres_parejas local/rev_tres_centros hall/rev_fusion_marcas
geometry/verificar_seis_grande geometry/seis_muestras hall/rev_seis_grandes
raiz/prefijo_incidencias raiz/testigos_minimos hall/rev_minimo_triple raiz/grupo_siguiente local/rev_grupo_siguiente
raiz/rev_dos_centros local/ciclos_dos_centros geometry/rev_dos_colores_centros
geometry/pegar_marcas hall/rev_modulos_escalas local/rev_junta_marcas hall/tiras_con_borde geometry/rev_borde_tiras

local/verifica_dos_anclas geometry/rev_dos_anclas geometry/rev_refinan_cinco
raiz/verificar_periodo_nueve raiz/cinco_espacios raiz/triangulos_centro geometry/rev_triangulos_pegados
geometry/triangulos_dos_dimensiones hall/rev_triangulos raiz/rejilla_dos_rectas geometry/rev_rectas_intersectadas
geometry/rev_vistas_dos_rectas local/dos_rectas_sumidero geometry/rev_dos_rectas_centro
local/eventos_forestales hall/rev_eventos_privados local/coincidencias_homogeneas geometry/rev_coincidencias_iguales
hall/impares_22 local/rev_impares_ciclos hall/tres_livianos local/rev_pared_tres_livianos
hall/tiras_cruzadas geometry/rev_tiras_opuestas
raiz/dos_cilindros hall/rev_dos_cilindros hall/rev_fano_afin
geometry/discrepancia_umbrales local/rev_discrepancia geometry/recta_modular local/rev_pegar_recta
local/rev_cubo_lineas4 local/rev_cubo_mascaras
raiz/palomar_ejes local/palomar_c raiz/direcciones_rejilla local/rev_rejilla_c
raiz/pilas_nueve geometry/rev_nueve_ejes geometry/nueve_racional hall/cuadruples_22 local/rev_quad_cuadrado
raiz/prefijos_c geometry/pila_contraejemplo_c local/verifica_nucleos_cuatro geometry/rev_anclas_k4
raiz/aristas_distintas hall/rev_aristas_ancladas
raiz/restriccion_ciclica geometry/rev_sidon raiz/concatenar geometry/rev_componentes
hall/dos_pesos_mixtos local/rev_todos_triples_mixtos hall/varios_pesos_mixtos
local/marco_base geometry/plano_recta geometry/plano_recta_y_punto
geometry/cubo_plano3 geometry/rev_paredes_pg geometry/validar_cuatro_pg3 hall/rev_cuatro_pg
raiz/cubo_fano raiz/extremos_libres hall/fano_cajas_binarias geometry/rev_fano_binario
raiz/obstruccion_dominancia geometry/rev_conjetura_b geometry/cert_cono_orden hall/rev_cono_pg13
raiz/bloques hall/rev_bloques_uniformes geometry/tres_pendientes local/rev_rayo_base
local/minimo_binario local/pesos_dos_niveles geometry/rev_minimo
geometry/rev_pg_dos_pesos geometry/rev_pg4_dos_pesos
local/prohibicion local/estirar local/peso_cuatro geometry/rev_peso4
local/pegado_cuatro local/centro_tres geometry/rev_adhiere4
geometry/presburger hall/semilineal local/revision_presburger
hall/pesos_firmados hall/revisar_firmados geometry/revision_firmado
raiz/estabilidad geometry/revision_estabiliza raiz/columnas raiz/revisar_marcas
raiz/marcas_gruesas geometry/relajacion geometry/nbc_fingerprint hall/revision_nbc
raiz/cubo geometry/rev_cubo raiz/tres_diagramas geometry/rev_ancla geometry/revision_cilindros
local/primera_cadena local/conos_exteriores geometry/rev_pegado_lineas
hall/cuatro_exteriores local/rev_marcado4 geometry/rev_marcas_triples
geometry/caminos geometry/ciclos local/rev_caminos
geometry/colineales local/rev_especiales_colineales local/rev_especiales_tres
hall/testigo_bandas geometry/rev_bandas geometry/panal_matroidal hall/rev_descenso
geometry/residuos_reales geometry/corte_comun local/recta_dominante geometry/rev_diagonales
hall/disenos local/rev_bloques
raiz/cubo_triples geometry/rev_cubo_triples
local/diagonales_periodicas geometry/rev_periodica local/incidencia_excepcion4 local/familia_afuera
hall/rayos_portadores geometry/rev_portadores geometry/rev_intervalos hall/una_recta_exterior
hall/testigo_todos_centros geometry/rev_pg_bandas local/rev_pg13
""".split()
EXTENSOS = "raiz/verifica_prefijo_cinco geometry/rev_reserva_quintuple hall/cupo_todas_opuestas geometry/rev_tiras_pequenas geometry/rev_pg3_tres_pesos geometry/nbc local/ejes_apices hall/marcas hall/azar_marcas local/diagonales geometry/rev_excepcion4".split()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extenso", action="store_true")
    parser.add_argument("--plano-ternario", action="store_true",
                        help="Audita las 83.160 órbitas y los certificados adicionales de cinco a siete excepciones.")
    args = parser.parse_args()
    env = {**os.environ, "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1"}
    for name in CONTROLES + (EXTENSOS if args.extenso else []):
        print(name, flush=True)
        subprocess.run([sys.executable, str(ROOT / (name + ".py"))], env=env, check=True)
    if args.plano_ternario:
        subprocess.run([sys.executable, str(ROOT / "hall/rev_excepciones_pg.py")], env=env, check=True)
    with TemporaryDirectory() as temp:
        # Ambos verificadores Python comparten una tabla intermedia generada durante la corrida.
        # Trabajar en una copia temporal conserva limpio el directorio publicado.
        import shutil
        for name in ("seis_pares_orden.py", "seis_dos_ordenes.py"):
            f = Path(temp) / name
            shutil.copyfile(ROOT / "local" / name, f)
            subprocess.run([sys.executable, str(f)], env=env, check=True)
        independiente = Path(temp) / "ordenes"
        subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / "geometry/rev_seis_ordenes.cpp"),
                        "-o", str(independiente)], check=True)
        subprocess.run([str(independiente)], check=True)
        subprocess.run([str(independiente), "orientado"], check=True)
        subprocess.run([sys.executable, str(Path(temp) / "seis_dos_ordenes.py"), "orientado"],
                       env=env, check=True)
        subprocess.run([sys.executable, str(ROOT / "local/concatena_seis.py")], env=env, check=True)
        if args.extenso:
            subprocess.run([sys.executable, str(ROOT / "geometry/rev_nueve_afin.py")], env=env, check=True)
            for carpeta, fuente in (("local", "barrido_dos_dobles"), ("local", "enteros_dos_dobles"),
                                     ("geometry", "rev_dos_dobles_hist"), ("raiz", "contrastar_dos_dobles")):
                subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / carpeta / (fuente + ".cpp")),
                                "-o", str(Path(temp) / fuente)], check=True)
            bruto = Path(temp) / "barrido_dos_dobles_estados.log"
            with bruto.open("w") as salida:
                subprocess.run([str(Path(temp) / "barrido_dos_dobles"), "estados"], stdout=salida, check=True)
            assert bruto.read_bytes() == (ROOT / "local" / bruto.name).read_bytes()
            for inicio, fin, respaldo in (("1", "6", "respaldo_dobles36.dat"), ("7", "16", "respaldo_dobles79.dat")):
                out = Path(temp) / respaldo
                subprocess.run([str(Path(temp) / "enteros_dos_dobles"), inicio, fin, "entero", str(out)],
                               cwd=temp, check=True)
                assert out.read_bytes() == (ROOT / "local" / respaldo).read_bytes()
            casos = Path(temp) / "casos_medidos"
            subprocess.run([sys.executable, str(ROOT / "geometry/rev_dos_dobles_macro.py"), str(casos)], check=True)
            subprocess.run([str(Path(temp) / "rev_dos_dobles_hist"), str(casos)], check=True)
            subprocess.run([str(Path(temp) / "contrastar_dos_dobles"), str(bruto), "1", "16"], check=True)
            for nombre in ("local/rev_fano_dos_aislados.py", "local/rev_hexagono_nueve.py",
                           "hall/revisar_nueve_compactos.py"):
                subprocess.run([sys.executable, str(ROOT / nombre)], env=env, check=True)
            extremos9 = Path(temp) / "extremos9"
            subprocess.run(["c++", "-O3", "-std=c++20", str(ROOT / "local/rev_nueve_por_extremos.cpp"),
                            "-o", str(extremos9)], check=True)
            subprocess.run([str(extremos9), "7"], check=True)
            subprocess.run([sys.executable, str(ROOT / "raiz/reproducir_tres_dobles.py")], env=env, check=True)
            for modulo in ("geometry/paletas_todas_las_longitudes.py", "geometry/cuartos_en_cuadros.py",
                           "geometry/exterior_dos_transversales.py", "geometry/tiras_alturas_libres.py",
                           "hall/rev_paleta_fija.py"):
                subprocess.run([sys.executable, str(ROOT / modulo)], env=env, check=True)
            subprocess.run([sys.executable, str(ROOT / "local/rev_restricciones_steiner.py")], env=env, check=True)
            for source in ("geometry/cinco_candidatos", "geometry/cinco_histogramas",
                           "local/rev_tercer_rayo_cinco", "hall/rev_macro_rayo_cinco"):
                executable = Path(temp) / "rayo_cinco"
                subprocess.run(["c++", "-O3", "-std=c++20", str(ROOT / (source + ".cpp")),
                                "-o", str(executable)], check=True)
                table = ROOT / "geometry/cinco_candidatos.dat"
                if source.endswith("/cinco_candidatos"):
                    actual = subprocess.check_output([str(executable), "tabla"])
                    if actual.splitlines()[:231] != table.read_bytes().splitlines():
                        raise ValueError("La lista de macrotuplas del quinto rayo difiere")
                else:
                    subprocess.run([str(executable), str(table)], check=True)
            nueve = Path(temp) / "nueve"
            subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / "geometry/rev_nueve_diez.cpp"),
                            "-o", str(nueve), "-lz"], check=True)
            subprocess.run([str(nueve), str(ROOT / "hall")], check=True)
            for fuente, argumentos in (("local/rev_tablero_rayos.cpp", ["-4", "6"]),
                                       ("hall/rev_seis_largas.cpp", []), ("hall/exteriores_largas.cpp", ["7"]),
                                       ("local/rev_siete_largas.cpp", [])):
                binario = Path(temp) / "largas"
                subprocess.run(["c++", "-O3", "-std=c++20", str(ROOT / fuente), "-o", str(binario)], check=True)
                subprocess.run([str(binario), *argumentos], check=True)
            pares = []
            for nombre in ("sonda_cinco", "cinco_residual"):
                binario = Path(temp) / nombre
                subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / "geometry" / (nombre + ".cpp")),
                                "-o", str(binario)], check=True)
                pares.append(str(binario))
            subprocess.run([sys.executable, str(ROOT / "geometry/cinco_exacto.py"), *pares], env=env, check=True)
            for fuente, parametros in (("local/rev_cinco_entero.cpp", []), ("geometry/rev_diez_fuera.cpp", []),
                                       ("local/casi_colineal.cpp", ["6", "10", "25"])):
                binario = Path(temp) / "control"
                subprocess.run(["c++", "-O3", "-std=c++20", str(ROOT / fuente), "-o", str(binario)], check=True)
                subprocess.run([str(binario), *parametros], check=True)
        if args.extenso:
            for fuente, argumentos in (("geometry/presupuesto_cuatro.cpp", []),
                                        ("local/rev_cuatro_entero.cpp", ["incluye-seis"])):
                programa = Path(temp) / "cuadruple"
                subprocess.run(["c++", "-O3", "-std=c++20", str(ROOT / fuente), "-o", str(programa)], check=True)
                subprocess.run([str(programa), *argumentos], check=True)
        if args.extenso:
            for fuente in ("hall/siete_exteriores.cpp", "local/rev_siete_entero.cpp"):
                programa = Path(temp) / "siete"
                subprocess.run(["c++", "-O3", "-std=c++20", str(ROOT / fuente), "-o", str(programa)], check=True)
                subprocess.run([str(programa)], check=True)
        for fuente, argumentos in (
            ("raiz/auditar_tablero_finito.cpp", ["21" if args.extenso else "15"]),
            ("local/rev_tablero_rayos.cpp", ["-2", "21" if args.extenso else "15"]),
            ("local/rev_tablero_rayos.cpp", ["-4", "5"]),
            ("hall/rev_cinco_largas.cpp", [])):
            programa = Path(temp) / "tablero"
            subprocess.run(["c++", "-O3", "-std=c++20", str(ROOT / fuente), "-o", str(programa)], check=True)
            subprocess.run([str(programa), *argumentos], check=True)
        for fuente, argumentos in (
            ("raiz/cuatro_excepciones.cpp", []), ("hall/rev_cuatro_excepciones.cpp", []),
            ("local/cuatro_masas.cpp", []), ("geometry/rev_cuatro_masas.cpp", []),
            ("local/cinco_masas.cpp", []), ("geometry/rev_cinco_masas.cpp", []),
            ("raiz/sonda_doce_paredes.cpp", []), ("local/rev_pila_doce.cpp", []),
            ("geometry/rev_cola_distancia_tres.cpp", []), ("local/fondo_constante.cpp", []),
            ("hall/frontera_dos_colores.cpp", []), ("local/rev_frontera_libre.cpp", []),
            ("hall/modulos_dos_colores.cpp", []), ("local/rev_modulos_dos_colores.cpp", []),
            ("raiz/pila_simbolica.cpp", ["10", "fijos"]), ("local/rev_pila_ocho.cpp", []),
            ("local/rev_pila_diez.cpp", []), ("geometry/rev_pila_arcoiris.cpp", [])):
            programa = Path(temp) / "auditoria"
            subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / fuente), "-o", str(programa)], check=True)
            subprocess.run([str(programa), *argumentos], check=True)
        rayos = subprocess.check_output([sys.executable, str(ROOT / "hall/rayos_seis.py")], env=env)
        programa = Path(temp) / "auditar-bloques"
        subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / "hall/rev_bloques_seis.cpp"),
                        "-o", str(programa)], check=True)
        subprocess.run([str(programa)], input=rayos, check=True)
        binary = Path(temp) / "ejes"
        subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / "local/ejes_exactos.cpp"),
                        "-o", str(binary)], check=True)
        subprocess.run([str(binary)], check=True)
        five = Path(temp) / "cinco"
        subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / "geometry/cinco_corto.cpp"),
                        "-o", str(five)], check=True)
        subprocess.run([str(five)], check=True)
        prefijo = Path(temp) / "prefijo"
        subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / "geometry/prefijo_cinco.cpp"),
                        "-o", str(prefijo)], check=True)
        subprocess.run([str(prefijo), str(ROOT / "raiz/palabras_prefijo_cinco.cert")], check=True)
        listas = [str(ROOT / "geometry" / archivo)
                  for archivo in ("seleccion_seis.words", "seis_muestras.words")]
        for codigo in ["geometry/seis_finito.cpp", "local/rev_seis_finito.cpp"]:
            seis = Path(temp) / "seis"
            subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / codigo),
                            "-o", str(seis)], check=True)
            subprocess.run([str(seis), "6", "42", *listas], check=True)
        for codigo, parametros in (("geometry/dos_desvios.cpp", ["1", "5", "ancla"]),
                                   ("hall/rev_dos_desvios_ancla.cpp", [])):
            desvio = Path(temp) / "desvio"
            subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / codigo),
                            "-o", str(desvio)], check=True)
            subprocess.run([str(desvio), *parametros], check=True)
        second = Path(temp) / "excepcion"
        subprocess.run(["c++", "-O3", "-std=c++17", str(ROOT / "local/excepcion_cuatro.cpp"),
                        "-o", str(second)], check=True)
        subprocess.run([str(second)], check=True)

if __name__ == "__main__":
    main()
