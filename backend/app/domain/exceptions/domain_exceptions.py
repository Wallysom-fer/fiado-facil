class DominioError(Exception):
    """Erro base das regras de negócio."""

    def __init__(self, mensagem: str = "Erro de domínio."):
        super().__init__(mensagem)
        self.mensagem = mensagem


class DadosInvalidosError(DominioError):
    """Dados que violam as regras de validação (RN03, RN04, RN05, RN08)."""


class NaoEncontradoError(DominioError):
    """Recurso inexistente ou pertencente a outro comerciante (RN15)."""


class EmailJaCadastradoError(DominioError):
    """Já existe um comerciante com o e-mail informado."""


class CredenciaisInvalidasError(DominioError):
    """E-mail ou senha incorretos."""


class ClienteComMovimentacoesError(DominioError):
    """Cliente com compras/pagamentos não pode ser excluído (RN16)."""


class PagamentoExcedeSaldoError(DominioError):
    """Soma dos pagamentos não pode ultrapassar o valor da compra (RN10)."""
