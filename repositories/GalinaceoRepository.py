from helpers.database import get_conn

class GalinaceoRepository:
    def getAll(self, filtros=None):
        conn = get_conn()
        cursor = conn.cursor()
        
        query = "SELECT id, sist_cria, niv_terr, cod_terr, nom_terr, cl_gal, nom_cl_gal, gal_total FROM tb_galinaceos"
        
        condicoes = []
        valores = []
        
        if filtros:
            # Separamos o que é busca exata do que é busca por texto parcial
            campos_exatos = ['sist_cria', 'niv_terr', 'cod_terr', 'cl_gal']
            
            # 1. Trata os campos de busca exata
            for campo in campos_exatos:
                valor = filtros.get(campo)
                if valor: 
                    condicoes.append(f"{campo} = %s")
                    valores.append(valor)
            
            # 2. Trata o campo de texto com ILIKE (Busca parcial que ignora maiúsculo/minúsculo)
            nome_territorio = filtros.get('nom_terr')
            if nome_territorio:
                condicoes.append("nom_terr ILIKE %s")
                # Adiciona os '%' para o banco buscar a palavra em qualquer lugar do texto
                valores.append(f"%{nome_territorio}%")
        
        if condicoes:
            query += " WHERE " + " AND ".join(condicoes)
            
        cursor.execute(query, tuple(valores))
        return cursor.fetchall()

    def getById(self, id):
        conn = get_conn()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, sist_cria, niv_terr, cod_terr, nom_terr, cl_gal, nom_cl_gal, gal_total FROM tb_galinaceos WHERE id=%s", 
            (id,)
        )
        return cursor.fetchone()