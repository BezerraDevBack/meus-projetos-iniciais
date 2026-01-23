from datetime import datetime, timedelta

class BusinessLogic:
    @staticmethod
    def formatar_moeda(valor):
        if valor is None: return "R$ 0,00"
        return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    @staticmethod
    def converter_data_para_iso(data_br):
        """Converte dd/mm/aaaa para aaaa-mm-dd (para banco de dados)."""
        try:
            return datetime.strptime(data_br, "%d/%m/%Y").strftime("%Y-%m-%d")
        except ValueError:
            return None

    @staticmethod
    def converter_data_para_br(data_iso):
        """Converte aaaa-mm-dd para dd/mm/aaaa (para exibição)."""
        if not data_iso: return ""
        try:
            return datetime.strptime(data_iso, "%Y-%m-%d").strftime("%d/%m/%Y")
        except ValueError:
            return data_iso

    @staticmethod
    def calcular_vencimento(data_inicio_iso, dias):
        try:
            dt_inicio = datetime.strptime(data_inicio_iso, "%Y-%m-%d")
            return dt_inicio + timedelta(days=int(dias))
        except:
            return None

    @staticmethod
    def calcular_dias_corridos(data_inicio_iso, data_fim_iso=None):
        """Calcula dias entre início e fim (ou hoje se fim for None)."""
        try:
            dt_ini = datetime.strptime(data_inicio_iso, "%Y-%m-%d")
            if data_fim_iso:
                dt_fim = datetime.strptime(data_fim_iso, "%Y-%m-%d")
            else:
                dt_fim = datetime.now()
            
            diff = (dt_fim - dt_ini).days
            return max(1, diff) # Mínimo 1 dia
        except:
            return 0

    @staticmethod
    def status_contrato(dt_prevista_iso):
        """Define se está VENCIDO ou NO PRAZO."""
        if not dt_prevista_iso: return "ERRO"
        hoje = datetime.now().strftime("%Y-%m-%d")
        if hoje > dt_prevista_iso:
            return "VENCIDO"
        elif hoje == dt_prevista_iso:
            return "VENCE HOJE"
        else:
            return "NO PRAZO"
