import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self._genere = None
        self._grafoCreato = False
        self._art = None

    def fillDDGenre(self):
        generi = self._model.getAllGeneri()
        generiOPT = list(map(lambda x: ft.dropdown.Option(text=x.Name, data=x, on_click=self._readGenere), generi))
        self._view._ddGenre.options = generiOPT

    def _readGenere(self,e):
        if e.control.data is None:
            self._genere = None
        else:
            self._genere = e.control.data
        print(self._genere)

    def handleCreaGrafo(self, e):
        if self._genere is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("selezionare prima un genere"))
            self._view.update_page()
            return
        self._model.buildGraph(self._genere.GenreId)
        self._grafoCreato = True
        self.fillDDArtisti()
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("Grafo correttamente creato:"))
        n, e = self._model.getDetails()
        self._view.txt_result.controls.append(ft.Text(f"Numero nodi: {n}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero archi: {e}"))
        artistaInfluente = self._model.getArtistaInfluente()
        self._view.txt_result.controls.append(ft.Text(f"Artista più influente: {artistaInfluente[0][0].Name}, con influenza {artistaInfluente[0][1]}"))
        archiTop = self._model.getBestArchi()
        self._view.txt_result.controls.append(ft.Text(f"Top 5 archi"))
        for a in archiTop:
            self._view.txt_result.controls.append(ft.Text(f"{a[0].Name} -- {a[1].Name}: {a[2]['weight']}"))
        self._view.update_page()

    def fillDDArtisti(self):
        artisti = self._model.getNodes()
        artistiOPT = list(map(lambda x: ft.dropdown.Option(text=x.Name, data=x, on_click=self._readArt), artisti))
        self._view._ddArtist.options = artistiOPT
        self._view.update_page()

    def _readArt(self,e):
        if e.control.data is None:
            self._art = None
        else:
            self._art = e.control.data
        print(self._art)

    def handleCammino(self,e):
        if self._grafoCreato is False:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Costruire prima il grafo"))
            self._view.update_page()
            return
        if self._art is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("selezionare prima l'artista"))
            self._view.update_page()
            return
        cammino = self._model.getBestPath(self._art)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"ricorsione: cammino con lunghezza massima: {len(cammino)}"))
        for c in cammino:
            self._view.txt_result.controls.append(ft.Text(f"{c.Name}"))
            self._view.update_page()