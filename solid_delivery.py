"""
Sistema de Delivery — Aplicando os Princípios SOLID
=====================================================
Cada seção demonstra um princípio com comentário explicativo.
"""

from abc import ABC, abstractmethod
from datetime import datetime


# ─────────────────────────────────────────────────────────────────────────────
# 1. SINGLE RESPONSIBILITY PRINCIPLE (SRP)
#    Cada classe tem UMA única responsabilidade.
#    Separamos: criação do pedido, persistência e exibição.
# ─────────────────────────────────────────────────────────────────────────────

class Pedido:
    """Responsabilidade: representar os dados de um pedido."""

    def __init__(self, id: int, cliente: str, itens: list[str], total: float):
        self.id = id
        self.cliente = cliente
        self.itens = itens
        self.total = total
        self.criado_em = datetime.now().strftime("%d/%m/%Y %H:%M")


class PedidoRepository:
    """Responsabilidade: salvar/recuperar pedidos (persistência)."""

    def __init__(self):
        self._banco: dict[int, Pedido] = {}

    def salvar(self, pedido: Pedido) -> None:
        self._banco[pedido.id] = pedido
        print(f"[Repository] Pedido #{pedido.id} salvo com sucesso.")

    def buscar(self, id: int) -> Pedido | None:
        return self._banco.get(id)


class PedidoView:
    """Responsabilidade: exibir as informações de um pedido."""

    def exibir(self, pedido: Pedido) -> None:
        print("\n" + "─" * 40)
        print(f"  PEDIDO #{pedido.id} — {pedido.criado_em}")
        print("─" * 40)
        print(f"  Cliente : {pedido.cliente}")
        print(f"  Itens   : {', '.join(pedido.itens)}")
        print(f"  Total   : R$ {pedido.total:.2f}")
        print("─" * 40 + "\n")


# ─────────────────────────────────────────────────────────────────────────────
# 2. OPEN/CLOSED PRINCIPLE (OCP)
#    O sistema está ABERTO para extensão (novos pagamentos)
#    mas FECHADO para modificação do código existente.
# ─────────────────────────────────────────────────────────────────────────────

class MetodoPagamento(ABC):
    """Abstração base para qualquer forma de pagamento."""

    @abstractmethod
    def processar(self, valor: float) -> None:
        pass


class PagamentoCartao(MetodoPagamento):
    def processar(self, valor: float) -> None:
        print(f"[Pagamento] Cartão processado: R$ {valor:.2f}")


class PagamentoPix(MetodoPagamento):
    def processar(self, valor: float) -> None:
        print(f"[Pagamento] PIX enviado: R$ {valor:.2f}")


class PagamentoDinheiro(MetodoPagamento):
    def processar(self, valor: float) -> None:
        print(f"[Pagamento] Dinheiro recebido: R$ {valor:.2f}")


# Novo método adicionado SEM alterar as classes acima ✅
class PagamentoVoucher(MetodoPagamento):
    def processar(self, valor: float) -> None:
        print(f"[Pagamento] Voucher utilizado: R$ {valor:.2f}")


class ProcessadorPagamento:
    def executar(self, metodo: MetodoPagamento, valor: float) -> None:
        metodo.processar(valor)


# ─────────────────────────────────────────────────────────────────────────────
# 3. LISKOV SUBSTITUTION PRINCIPLE (LSP)
#    Subclasses podem substituir a classe base sem quebrar o sistema.
# ─────────────────────────────────────────────────────────────────────────────

class Produto:
    """Classe base: qualquer produto do restaurante."""

    def __init__(self, nome: str, preco: float):
        self.nome = nome
        self.preco = preco

    def descricao(self) -> str:
        return f"{self.nome} — R$ {self.preco:.2f}"

    def eh_bebida(self) -> bool:
        return False


class Pizza(Produto):
    def __init__(self, nome: str, preco: float, tamanho: str):
        super().__init__(nome, preco)
        self.tamanho = tamanho

    def descricao(self) -> str:
        return f"🍕 {self.nome} ({self.tamanho}) — R$ {self.preco:.2f}"


class Hamburguer(Produto):
    def __init__(self, nome: str, preco: float, ingredientes: list[str]):
        super().__init__(nome, preco)
        self.ingredientes = ingredientes

    def descricao(self) -> str:
        ings = ", ".join(self.ingredientes)
        return f"🍔 {self.nome} [{ings}] — R$ {self.preco:.2f}"


class Bebida(Produto):
    def __init__(self, nome: str, preco: float, volume_ml: int):
        super().__init__(nome, preco)
        self.volume_ml = volume_ml

    def descricao(self) -> str:
        return f"🥤 {self.nome} ({self.volume_ml}ml) — R$ {self.preco:.2f}"

    def eh_bebida(self) -> bool:
        return True


def exibir_produto(produto: Produto) -> None:
    """Funciona para qualquer subclasse sem adaptação — LSP garantido."""
    print(f"  • {produto.descricao()}")


# ─────────────────────────────────────────────────────────────────────────────
# 4. INTERFACE SEGREGATION PRINCIPLE (ISP)
#    Interfaces pequenas e específicas: nenhuma classe implementa
#    métodos que não usa.
# ─────────────────────────────────────────────────────────────────────────────

class INotificador(ABC):
    @abstractmethod
    def enviar_notificacao(self, mensagem: str) -> None:
        pass


class IRelatorio(ABC):
    @abstractmethod
    def gerar_relatorio(self) -> str:
        pass


class IGerenciadorPedido(ABC):
    @abstractmethod
    def adicionar_pedido(self, pedido: Pedido) -> None:
        pass

    @abstractmethod
    def cancelar_pedido(self, id: int) -> None:
        pass


class IGerenciadorEntrega(ABC):
    @abstractmethod
    def rastrear_entrega(self, id: int) -> str:
        pass

    @abstractmethod
    def atualizar_status(self, id: int, status: str) -> None:
        pass


# Cada classe implementa APENAS as interfaces que fazem sentido para ela ✅

class ServicoNotificacao(INotificador):
    def enviar_notificacao(self, mensagem: str) -> None:
        print(f"[Notificação] {mensagem}")


class ServicoRelatorio(IRelatorio):
    def __init__(self, pedidos: list[Pedido]):
        self._pedidos = pedidos

    def gerar_relatorio(self) -> str:
        total = sum(p.total for p in self._pedidos)
        return (
            f"[Relatório] {len(self._pedidos)} pedido(s) | "
            f"Receita total: R$ {total:.2f}"
        )


class GerenciadorPedido(IGerenciadorPedido):
    def __init__(self):
        self._pedidos: list[Pedido] = []

    def adicionar_pedido(self, pedido: Pedido) -> None:
        self._pedidos.append(pedido)
        print(f"[GerenciadorPedido] Pedido #{pedido.id} adicionado.")

    def cancelar_pedido(self, id: int) -> None:
        self._pedidos = [p for p in self._pedidos if p.id != id]
        print(f"[GerenciadorPedido] Pedido #{id} cancelado.")

    def listar(self) -> list[Pedido]:
        return self._pedidos


class GerenciadorEntrega(IGerenciadorEntrega):
    def __init__(self):
        self._status: dict[int, str] = {}

    def rastrear_entrega(self, id: int) -> str:
        return self._status.get(id, "Aguardando despacho")

    def atualizar_status(self, id: int, status: str) -> None:
        self._status[id] = status
        print(f"[GerenciadorEntrega] Pedido #{id} → {status}")


# ─────────────────────────────────────────────────────────────────────────────
# 5. DEPENDENCY INVERSION PRINCIPLE (DIP)
#    A classe principal depende de ABSTRAÇÕES, não de implementações concretas.
# ─────────────────────────────────────────────────────────────────────────────

class ICanalNotificacao(ABC):
    """Abstração para qualquer canal de envio."""

    @abstractmethod
    def enviar(self, destinatario: str, mensagem: str) -> None:
        pass


class NotificacaoEmail(ICanalNotificacao):
    def enviar(self, destinatario: str, mensagem: str) -> None:
        print(f"[Email] Para: {destinatario} | {mensagem}")


class NotificacaoSMS(ICanalNotificacao):
    def enviar(self, destinatario: str, mensagem: str) -> None:
        print(f"[SMS] Para: {destinatario} | {mensagem}")


class NotificacaoWhatsApp(ICanalNotificacao):
    def enviar(self, destinatario: str, mensagem: str) -> None:
        print(f"[WhatsApp] Para: {destinatario} | {mensagem}")


class SistemaNotificacao:
    """
    Depende da abstração ICanalNotificacao — nunca das classes concretas.
    Qualquer novo canal pode ser injetado sem alterar esta classe. ✅
    """

    def __init__(self, canal: ICanalNotificacao):
        self._canal = canal

    def notificar(self, destinatario: str, mensagem: str) -> None:
        self._canal.enviar(destinatario, mensagem)


# ─────────────────────────────────────────────────────────────────────────────
# DEMONSTRAÇÃO — exercitando todos os princípios juntos
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":

    print("\n═══════ 1. SRP — Criação, persistência e exibição separadas ═══════")
    pedido1 = Pedido(1, "Ana Lima", ["Pizza Calabresa", "Coca-Cola"], 52.90)
    repo = PedidoRepository()
    repo.salvar(pedido1)
    view = PedidoView()
    view.exibir(pedido1)

    print("═══════ 2. OCP — Formas de pagamento extensíveis ═══════\n")
    processador = ProcessadorPagamento()
    for metodo in [PagamentoCartao(), PagamentoPix(), PagamentoDinheiro(), PagamentoVoucher()]:
        processador.executar(metodo, pedido1.total)

    print("\n═══════ 3. LSP — Produtos substituíveis pela classe base ═══════\n")
    cardapio: list[Produto] = [
        Pizza("Margherita", 45.00, "Grande"),
        Hamburguer("Classic Smash", 32.00, ["carne", "queijo", "alface"]),
        Bebida("Suco de Laranja", 12.00, 500),
    ]
    for item in cardapio:
        exibir_produto(item)

    print("\n═══════ 4. ISP — Interfaces específicas por responsabilidade ═══════\n")
    pedido2 = Pedido(2, "Bruno Souza", ["Hamburguer Classic"], 32.00)
    gp = GerenciadorPedido()
    gp.adicionar_pedido(pedido1)
    gp.adicionar_pedido(pedido2)

    ge = GerenciadorEntrega()
    ge.atualizar_status(1, "Saiu para entrega")
    ge.atualizar_status(2, "Entregue")
    print(f"  Status pedido #1: {ge.rastrear_entrega(1)}")

    relatorio = ServicoRelatorio(gp.listar())
    print(f"\n  {relatorio.gerar_relatorio()}")

    print("\n═══════ 5. DIP — Sistema de notificação desacoplado ═══════\n")
    contato = "ana@email.com / (43) 99999-0000"
    mensagem = "Seu pedido está a caminho! 🛵"

    for canal in [NotificacaoEmail(), NotificacaoSMS(), NotificacaoWhatsApp()]:
        sistema = SistemaNotificacao(canal)  # injeta qualquer canal ✅
        sistema.notificar(contato, mensagem)

    print("\n✅ Todos os princípios SOLID demonstrados com sucesso.\n")
