import networkx as nx

from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._lista_team = []

    def get_anni(self):
        "Prendo tutti gli anni > 1980"
        self._lista_anni = DAO.get_anni()


        return self._lista_anni

    def get_team_anno(self, anno):
        "Prendo tutti i team che hanno giocato in quell'anno"

        self._lista_team = DAO.get_team_anno(anno)

        # dictionary comprehnesion
        self._dict_team = {}
        for team in self._lista_team:
            self._dict_team[team.id] = team

        return self._lista_team

    def crea_grafo(self):
        """Grafo completo, non ordinato e pesato"""""

        self.G.clear()
        self.G.add_nodes_from(self._lista_team)

        for i in range(len(self._lista_team)):
            for j in range(i + 1, len(self._lista_team)):  # Parte da i+1 per evitare duplicati e auto-anelli
                t1 = self._lista_team[i]
                t2 = self._lista_team[j]
                peso = t1.salari + t2.salari
                self.G.add_edge(t1, t2, weight=peso)

    def gestisci_dettagli_nodo(self, id_team):

        team = self._dict_team[id_team]

        squadre_adiacenti = nx.neighbors(self.G, team)

        self._dict_vicini_attributi = {}

        for vicino in squadre_adiacenti:
            peso = self.G[vicino][team]["weight"]
            self._dict_vicini_attributi[vicino] = peso

        self._team_selezionato = team

        return self._dict_vicini_attributi

    def cerca_cammino(self):

        self._peso_complessivo = -1
        self._sequenza_best = []
        self.limite_k = 3

        nodo_partenza = self._team_selezionato

        # nodo di partenza già dentro
        sequenza_parziale = [nodo_partenza]
        peso_parziale = 0
        ultimo_peso = float('inf')

        self._ricorsione(nodo_partenza, sequenza_parziale, peso_parziale, ultimo_peso)

        return self._sequenza_best, self._peso_complessivo


    def _ricorsione(self, nodo, sequenza_parziale, peso_parziale, ultimo_peso):
        # Aggiorno il best se il peso attuale è maggiore
        if peso_parziale > self._peso_complessivo:
            self._peso_complessivo = peso_parziale
            self._sequenza_best = list(sequenza_parziale)

        # Prendo i vicini filtrati (es. i 3 con salario maggiore)
        lista_vicini_possibili = self._k_migliori_vicini(nodo, ultimo_peso, sequenza_parziale)

        for vicino in lista_vicini_possibili:
            peso_arco = self.G[nodo][vicino]['weight']

            # Aggiungo al percorso
            sequenza_parziale.append(vicino)

            # Ricorsione
            nuovo_peso_parziale= peso_parziale + peso_arco

            self._ricorsione(vicino, sequenza_parziale, nuovo_peso_parziale, peso_arco)

            # Backtracking
            sequenza_parziale.pop()

    def _k_migliori_vicini(self, nodo, peso_vincolo, sequenza_parziale):
        # 1. Recupero tutti i vicini che non sono ancora nel percorso
        # e che soddisfano il vincolo del peso decrescente
        vicini_validi = []
        for vicino in self.G.neighbors(nodo):
            peso_arco = self.G[nodo][vicino]['weight']
            if vicino not in sequenza_parziale and peso_arco < peso_vincolo:
                vicini_validi.append(vicino)

        # 2. Ordino i vicini validi in base al loro salario (decrescente)
        # Usiamo una lambda function per dire a sort() su cosa ordinare
        vicini_validi.sort(key=lambda x: x.salari, reverse=True)

        # 3. Restituisco solo i primi 'k' (limite_k = 3)
        return vicini_validi[:self.limite_k]











