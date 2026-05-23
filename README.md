# 📦 Sistema de Delivery — Princípios SOLID

Implementação dos 5 princípios SOLID aplicados a um sistema de delivery, desenvolvido em Python.

---

## 🧱 Princípios Implementados

### 1. SRP — Single Responsibility Principle
> *"Uma classe deve ter apenas um motivo para mudar."*

As responsabilidades do pedido foram separadas em três classes distintas:
- `Pedido` → representa os dados do pedido
- `PedidoRepository` → salva e recupera pedidos
- `PedidoView` → exibe as informações na tela

---

### 2. OCP — Open/Closed Principle
> *"Aberto para extensão, fechado para modificação."*

Formas de pagamento implementadas via classe abstrata `MetodoPagamento`:
- `PagamentoCartao`
- `PagamentoPix`
- `PagamentoDinheiro`
- `PagamentoVoucher` *(adicionado sem alterar o código existente)*

---

### 3. LSP — Liskov Substitution Principle
> *"Subclasses devem poder substituir a classe base sem quebrar o sistema."*

Hierarquia de produtos onde qualquer subclasse pode ser usada no lugar de `Produto`:
- `Pizza`
- `Hamburguer`
- `Bebida`

---

### 4. ISP — Interface Segregation Principle
> *"Uma classe não deve ser obrigada a implementar métodos que não utiliza."*

Interfaces específicas e independentes:
- `INotificador` → envio de notificações
- `IRelatorio` → geração de relatórios
- `IGerenciadorPedido` → gerenciamento de pedidos
- `IGerenciadorEntrega` → gerenciamento de entregas

---

### 5. DIP — Dependency Inversion Principle
> *"Dependa de abstrações, não de implementações concretas."*

`SistemaNotificacao` depende da abstração `ICanalNotificacao`, permitindo injetar qualquer canal:
- `NotificacaoEmail`
- `NotificacaoSMS`
- `NotificacaoWhatsApp`

---

## ▶️ Como executar

```bash
python solid_delivery.py
```

---

## 🛠️ Tecnologias
- Python 3.10+
- Módulo `abc` (Abstract Base Classes)
