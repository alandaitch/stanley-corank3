"""Catalogo propio: sistemas triples parciales (rectas de 3 puntos como maximo) en m puntos, salvo isomorfismo.
Agrega ternas de a una a representantes y elimina isomorfos con networkx (grafo de incidencia).
Uso: python3 rev3_catalogo.py m
"""
import itertools
import json
import sys

import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher


def grafo(m, T):
    G = nx.Graph()
    for x in range(m):
        G.add_node(("p", x), t=0)
    for i, t in enumerate(T):
        G.add_node(("l", i), t=1)
        for x in t:
            G.add_edge(("p", x), ("l", i))
    return G


def main():
    m = int(sys.argv[1])
    todas = list(itertools.combinations(range(m), 3))
    nivel = [()]
    catal = [()]
    while nivel:
        cubos = {}
        for T in nivel:
            usadas = set()
            for t in T:
                usadas.update(itertools.combinations(t, 2))
            for t in todas:
                if t in T or any(p in usadas for p in itertools.combinations(t, 2)):
                    continue
                T2 = tuple(sorted(T + (t,)))
                G = grafo(m, T2)
                h = nx.weisfeiler_lehman_graph_hash(G, node_attr="t", iterations=4)
                lst = cubos.setdefault(h, [])
                if any(GraphMatcher(G, H, node_match=lambda u, v: u["t"] == v["t"]).is_isomorphic() for _, H in lst):
                    continue
                lst.append((T2, G))
        nivel = [T for lst in cubos.values() for T, _ in lst]
        catal += nivel
        print("ternas", len(nivel[0]) if nivel else "-", "clases", len(nivel), flush=True)
    print("m", m, "total", len(catal))
    json.dump([list(map(list, T)) for T in catal], open("catalogo_pts_%d.json" % m, "w"))


if __name__ == "__main__":
    main()
