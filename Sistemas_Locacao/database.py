import sqlite3
import os

class DatabaseManager:
    """Gerenciador de Banco de Dados SQLite."""
    
    def __init__(self, db_name="locadora_v2.db"):
        self.db_name = db_name
        self.init_db()

    def connect(self):
        """Cria conexão com o banco."""
        return sqlite3.connect(self.db_name)

    def init_db(self):
        """Inicializa as tabelas do sistema."""
        conn = self.connect()
        cursor = conn.cursor()
        
        # 1. Tabela de Clientes
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                cpf_cnpj TEXT NOT NULL UNIQUE,
                endereco TEXT,
                telefone TEXT,
                email TEXT
            )
        ''')
        
        # 2. Tabela de Materiais/Ferramentas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS materiais (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                descricao TEXT,
                valor_diario REAL NOT NULL,
                qtd_estoque INTEGER DEFAULT 1
            )
        ''')
        
        # 3. Tabela de Contratos (Locações)
        # Status: ABERTO, FINALIZADO, CANCELADO
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contratos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_cliente INTEGER NOT NULL,
                data_inicio TEXT NOT NULL,
                data_fim_prevista TEXT NOT NULL,
                data_devolucao_real TEXT,
                valor_total_previsto REAL,
                valor_final_pago REAL,
                status TEXT DEFAULT 'ABERTO',
                observacoes TEXT,
                FOREIGN KEY(id_cliente) REFERENCES clientes(id)
            )
        ''')
        
        # 4. Itens do Contrato (Relacionamento N:N entre Contrato e Materiais)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS itens_contrato (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_contrato INTEGER NOT NULL,
                id_material INTEGER NOT NULL,
                quantidade INTEGER NOT NULL,
                valor_unitario_aplicado REAL NOT NULL,
                FOREIGN KEY(id_contrato) REFERENCES contratos(id),
                FOREIGN KEY(id_material) REFERENCES materiais(id)
            )
        ''')
        
        conn.commit()
        conn.close()

    # ================= CRUD CLIENTES =================
    def add_cliente(self, dados):
        """Adiciona um cliente. dados = (nome, cpf, end, tel, email)"""
        sql = "INSERT INTO clientes (nome, cpf_cnpj, endereco, telefone, email) VALUES (?, ?, ?, ?, ?)"
        return self._execute_safe(sql, dados)

    def update_cliente(self, id_cliente, dados):
        sql = "UPDATE clientes SET nome=?, cpf_cnpj=?, endereco=?, telefone=?, email=? WHERE id=?"
        return self._execute_safe(sql, dados + (id_cliente,))

    def delete_cliente(self, id_cliente):
        # Verificar se tem contratos ativos antes de deletar?
        # Por simplicidade, vamos permitir delete, mas o ideal seria soft delete.
        sql = "DELETE FROM clientes WHERE id=?"
        return self._execute_safe(sql, (id_cliente,))

    def get_clientes(self, termo=""):
        sql = "SELECT * FROM clientes"
        params = []
        if termo:
            sql += " WHERE nome LIKE ? OR cpf_cnpj LIKE ?"
            params = [f"%{termo}%", f"%{termo}%"]
        return self._fetch_all(sql, params)

    # ================= CRUD MATERIAIS =================
    def add_material(self, dados):
        """Adiciona material. dados = (nome, desc, valor, qtd)"""
        sql = "INSERT INTO materiais (nome, descricao, valor_diario, qtd_estoque) VALUES (?, ?, ?, ?)"
        return self._execute_safe(sql, dados)

    def update_material(self, id_mat, dados):
        sql = "UPDATE materiais SET nome=?, descricao=?, valor_diario=?, qtd_estoque=? WHERE id=?"
        return self._execute_safe(sql, dados + (id_mat,))
    
    def delete_material(self, id_mat):
        sql = "DELETE FROM materiais WHERE id=?"
        return self._execute_safe(sql, (id_mat,))

    def get_materiais(self, termo=""):
        sql = "SELECT * FROM materiais"
        params = []
        if termo:
            sql += " WHERE nome LIKE ?"
            params = [f"%{termo}%"]
        return self._fetch_all(sql, params)
    
    def get_material_by_id(self, id_mat):
        return self._fetch_one("SELECT * FROM materiais WHERE id=?", (id_mat,))

    # ================= GESTÃO CONTRATOS =================
    def criar_contrato(self, id_cliente, dt_ini, dt_fim, total_previsto, itens):
        """
        Cria um contrato e seus itens.
        itens: lista de tuplas (id_material, quantidade, valor_unitario)
        """
        conn = self.connect()
        cursor = conn.cursor()
        try:
            # 1. Inserir Contrato
            cursor.execute('''
                INSERT INTO contratos (id_cliente, data_inicio, data_fim_prevista, valor_total_previsto, status)
                VALUES (?, ?, ?, ?, 'ABERTO')
            ''', (id_cliente, dt_ini, dt_fim, total_previsto))
            
            id_contrato = cursor.lastrowid
            
            # 2. Inserir Itens e Baixar Estoque
            for id_mat, qtd, val_unit in itens:
                # Inserir item
                cursor.execute('''
                    INSERT INTO itens_contrato (id_contrato, id_material, quantidade, valor_unitario_aplicado)
                    VALUES (?, ?, ?, ?)
                ''', (id_contrato, id_mat, qtd, val_unit))
                
                # Atualizar Estoque
                cursor.execute('UPDATE materiais SET qtd_estoque = qtd_estoque - ? WHERE id = ?', (qtd, id_mat))
            
            conn.commit()
            return True, f"Contrato #{id_contrato} criado com sucesso!"
        except Exception as e:
            conn.rollback()
            return False, f"Erro ao criar contrato: {e}"
        finally:
            conn.close()

    def get_contratos_ativos(self):
        """Retorna contratos em aberto com dados do cliente."""
        sql = '''
            SELECT c.id, cl.nome, c.data_inicio, c.data_fim_prevista, c.valor_total_previsto, c.status
            FROM contratos c
            JOIN clientes cl ON c.id_cliente = cl.id
            WHERE c.status = 'ABERTO'
            ORDER BY c.data_fim_prevista ASC
        '''
        return self._fetch_all(sql)

    def get_historico_contratos(self):
        sql = '''
            SELECT c.id, cl.nome, c.data_inicio, c.data_devolucao_real, c.valor_final_pago, c.status
            FROM contratos c
            JOIN clientes cl ON c.id_cliente = cl.id
            WHERE c.status != 'ABERTO'
            ORDER BY c.id DESC
        '''
        return self._fetch_all(sql)
    
    def get_detalhes_contrato(self, id_contrato):
        """Retorna dados do contrato e itens."""
        contrato = self._fetch_one('''
            SELECT c.*, cl.nome, cl.cpf_cnpj 
            FROM contratos c 
            JOIN clientes cl ON c.id_cliente = cl.id 
            WHERE c.id=?
        ''', (id_contrato,))
        
        itens = self._fetch_all('''
            SELECT m.nome, i.quantidade, i.valor_unitario_aplicado
            FROM itens_contrato i
            JOIN materiais m ON i.id_material = m.id
            WHERE i.id_contrato=?
        ''', (id_contrato,))
        
        return contrato, itens

    def finalizar_contrato(self, id_contrato, data_dev, valor_final):
        """Finaliza o contrato e devolve estoque."""
        conn = self.connect()
        cursor = conn.cursor()
        try:
            # Atualizar contrato
            cursor.execute('''
                UPDATE contratos 
                SET data_devolucao_real=?, valor_final_pago=?, status='FINALIZADO'
                WHERE id=?
            ''', (data_dev, valor_final, id_contrato))
            
            # Devolver Estoque
            itens = cursor.execute('SELECT id_material, quantidade FROM itens_contrato WHERE id_contrato=?', (id_contrato,)).fetchall()
            for id_mat, qtd in itens:
                cursor.execute('UPDATE materiais SET qtd_estoque = qtd_estoque + ? WHERE id=?', (qtd, id_mat))
                
            conn.commit()
            return True, "Contrato finalizado com sucesso."
        except Exception as e:
            conn.rollback()
            return False, str(e)
        finally:
            conn.close()

    # ================= HELPERS =================
    def _execute_safe(self, sql, params=()):
        conn = self.connect()
        try:
            conn.execute(sql, params)
            conn.commit()
            return True, "Operação realizada com sucesso."
        except sqlite3.IntegrityError:
            return False, "Erro: Dados duplicados ou inválidos."
        except Exception as e:
            return False, f"Erro: {e}"
        finally:
            conn.close()

    def _fetch_all(self, sql, params=()):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(sql, params)
        res = cursor.fetchall()
        conn.close()
        return res

    def _fetch_one(self, sql, params=()):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(sql, params)
        res = cursor.fetchone()
        conn.close()
        return res
