import copy

import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph = nx.DiGraph()
        self._idMap = {}
        self._bestSoluzione = []


    def getAllGeneri(self):
        return DAO.getAllGeneri()

    def buildGraph(self, genere):
        self._graph.clear()
        self._nodes = DAO.getAllNodes(genere)
        for n in self._nodes:
            self._idMap[n.ArtistId] = n
        self._graph.add_nodes_from(self._nodes)
        archi = DAO.getAllEdges(genere)
        for e in archi:
            if e[0] in self._idMap.keys() and e[1] in self._idMap.keys():
                u = self._idMap[e[0]]
                v = self._idMap[e[1]]
                peso = e[2]
                if self._graph.has_node(u) and self._graph.has_node(v):
                    self._graph.add_edge(u, v, weight=peso)


    def getDetails(self):
        return len(self._graph.nodes), len(self._graph.edges)

    def getArtistaInfluente(self):
        listaTuple = []
        for n in self._nodes:
            infl = 0
            for i in self._graph.out_edges(n, data=True):
                infl += i[2]['weight']
            for i in self._graph.in_edges(n, data=True):
                infl -= i[2]['weight']
            listaTuple.append((n, infl))
        listaTuple.sort(key=lambda x: x[1], reverse=True)
        return listaTuple[:1]

    def getBestArchi(self):
        archi = list(self._graph.edges(data=True))
        archi.sort(key=lambda x: x[2]["weight"], reverse=True)
        return archi[:5]

    def getNodes(self):
        return self._nodes

    def getBestPath(self, source):
        self._bestSoluzione = []
        parziale = [source]
        self._ricorsione(parziale)
        return self._bestSoluzione

    def _ricorsione(self, parziale):
        #cond ottimale
        if len(parziale) > len(self._bestSoluzione):
            self._bestSoluzione = copy.deepcopy(parziale)
        #ricorsione
        for n in self._graph.successors(parziale[-1]):
            if n not in parziale:
                if len(parziale) < 2 or self._graph[parziale[-1]][n]["weight"] > self._graph[parziale[-2]][parziale[-1]]["weight"]:
                    parziale.append(n)
                    self._ricorsione(parziale)
                    parziale.pop()
