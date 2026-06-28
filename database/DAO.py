from database.DB_connect import DBConnect
from model.artisti import Artista
from model.generi import Genere


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getAllGeneri():
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT distinct g.GenreId, g.Name
                        FROM Genre g"""

        cursor.execute(query)

        for row in cursor:
            results.append(Genere(**row))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllNodes(genere):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT distinct a.*
                        FROM Artist a, Album a2, Track t 
                        WHERE a.ArtistId = a2.ArtistId and a2.AlbumId = t.AlbumId 
                        and t.GenreId = %s"""

        cursor.execute(query, (genere,))

        for row in cursor:
            results.append(Artista(**row))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllPop(genere):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT a.ArtistId, count(*) as pop
                    FROM Album a, Track t, InvoiceLine il
                    WHERE a.AlbumId = t.AlbumId and t.TrackId = il.TrackId and t.GenreId = %s 
                    group by a.ArtistId 
                    order by pop desc"""

        cursor.execute(query, (genere,))

        for row in cursor:
            results.append((row['ArtistId'], row['pop']))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllEdges(genere):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT distinct t1.ArtistId as id1, t2.ArtistId as id2
                    FROM (SELECT distinct a.ArtistId, i.CustomerId  
                    FROM Album a, Track t, InvoiceLine il, Invoice i 
                    WHERE a.AlbumId = t.AlbumId and t.TrackId = il.TrackId and i.InvoiceId = il.InvoiceId and t.GenreId = %s  ) t1,
                    (SELECT distinct a.ArtistId, i.CustomerId  
                    FROM Album a, Track t, InvoiceLine il, Invoice i 
                    WHERE a.AlbumId = t.AlbumId and t.TrackId = il.TrackId and i.InvoiceId = il.InvoiceId and t.GenreId = %s ) t2
                    WHERE t1.ArtistId < t2.ArtistId and t1.CustomerId = t2.CustomerId"""

        cursor.execute(query, (genere, genere))

        for row in cursor:
            results.append((row['id1'], row['id2']))

        cursor.close()
        conn.close()
        return results