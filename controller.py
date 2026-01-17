import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

        self.team_selezionato = None

    def popola_dropdown_anni(self):
        "Popolare la dropwdon Anni"
        self._view.dd_anno.options.clear()

        lista_anni = self._model.get_anni()

        if lista_anni:
            for anno in lista_anni:
                self._view.dd_anno.options.append(ft.dropdown.Option(anno))
        else:
            self._view.show_alert("Anni non recapitati")

        self._view.update()

    def on_change_year(self, e):

        anno_selezionato = e.control.value

        try:
            self._anno_selezionato = int(anno_selezionato)
        except:
            self._view.show_alert("Anno selezionato non convertibile")

        print(self._anno_selezionato)

        lista_team = self._model.get_team_anno(self._anno_selezionato)

        print(lista_team)

        #Riempio ListView e popolo dropdown
        if lista_team:
            self._view.dd_squadra.options.clear()
            self._view.txt_out_squadre.controls.clear()

            self._view.txt_out_squadre.controls.append(ft.Text(f"Numero Squadre: {len(lista_team)}"))

            for team in lista_team:
                self._view.txt_out_squadre.controls.append(ft.Text(f"{team}"))
                self._view.dd_squadra.options.append(ft.dropdown.Option(key=team.id, text=team))
        else:
            self._view.show_alert("Lista squadre per anno selezioanto non disponibili")

        self._view.update()



    def handle_crea_grafo(self, e):
        """ Handler per gestire creazione del grafo """""
        self._model.crea_grafo()


    def on_change_team(self, e):
        id_team_selezionato = e.control.value

        try:
            self.team_selezionato = int(id_team_selezionato)
        except:
            self._view.show_alert("Messaggio di Errore")

    def handle_dettagli(self, e):
        """ Handler per gestire i dettagli """""
        if self.team_selezionato is None:
            self._view.show_alert("Scegli Squadra")
            return

        dizionario = self._model.gestisci_dettagli_nodo(self.team_selezionato)

        lista_ordinata = sorted(dizionario.items(), key=lambda x: x[1], reverse=True)
        """x rappresenta la singola tupla, x[0] è la chiave, x[1] è il valore"""

        if dizionario:
            self._view.txt_risultato.controls.clear()

            for team, peso in lista_ordinata:
                self._view.txt_risultato.controls.append(ft.Text(f"{team} -> {peso}"))
        else:
            self._view.show_alert("Dettagli non disponibili")

        self._view.update()

    def handle_percorso(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del percorso """""


        percorso_minimo, peso_massimo = self._model.cerca_cammino()

        self._view.txt_risultato.controls.clear()

        if percorso_minimo:
            self._view.txt_risultato.controls.append(
                ft.Text(f"Cammino minimo:"))

            for i in range(len(percorso_minimo) - 1):
                team1 = percorso_minimo[i]
                team2 = percorso_minimo[i + 1]

                peso = self._model.G.get_edge_data(team1, team2)['weight']

                testo_arco = f"[{team1}] --> [{team2}]  [peso: {peso:.2f}]"
                self._view.txt_risultato.controls.append(ft.Text(testo_arco))

            self._view.txt_risultato.controls.append(
                ft.Text(f"\nCosto Totale: {peso_massimo:.2f}"))

        else:
            self._view.txt_risultato.controls.append(
                ft.Text("Nessun cammino valido trovato."))

        self._view.page.update()
