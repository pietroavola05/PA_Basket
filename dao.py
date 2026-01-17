from database.DB_connect import DBConnect
from model.team import Team


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def get_anni() -> list | None:
        """
        Restituisce tutti gli anni
        :return: una lista
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ select distinct year
                    from team
                    where year > '1980'
                    order by year DESC"""
        try:
            cursor.execute(query)
            for row in cursor:
                anno = row['year']
                result.append(anno)
        except Exception as e:
            print(f"Errore durante la query get_anni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_team_anno(anno) -> list[Team] | None:
        """
        Restituisce i team di un anno con la somma dei salari.
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)

        # JOIN corretta tra salary e team usando code e year
        query = """SELECT t.id, t.team_code, t.name, SUM(s.salary) as salari
                       FROM team t, salary s
                       WHERE t.team_code = s.team_code 
                       AND t.year = s.year
                       AND t.year = %s
                       GROUP BY t.id, t.team_code, t.name"""

        try:
            cursor.execute(query, (anno,))
            for row in cursor:
                team = Team(
                    row["id"],
                    row["team_code"],
                    row["name"],
                    row["salari"]
                )
                result.append(team)

        except Exception as e:
            print(f"Errore durante la query get_team_anno: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

