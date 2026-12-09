import pytest

from monitoria_de_atendimento.checklist import (
    Fala,
    ler_transcricao,
    monitorar,
    normalizar,
)


def test_normalizar_none_vira_vazio():
    assert normalizar(None) == ""


@pytest.mark.parametrize("valor", [None, 5, b"x", ["a"]])
def test_ler_transcricao_so_aceita_texto(valor):
    with pytest.raises(TypeError, match="precisa ser texto"):
        ler_transcricao(valor)


@pytest.mark.parametrize("valor", [None, 5, b"x", ["a"], [None]])
def test_monitorar_tipo_errado_da_erro_claro(valor):
    with pytest.raises(TypeError, match="texto ou uma lista de Fala"):
        monitorar(valor)


def test_monitorar_continua_aceitando_lista_de_fala():
    por_texto = monitorar("Atendente: Bom dia, tudo bem?")
    por_lista = monitorar([Fala("atendente", "Bom dia, tudo bem?")])
    assert por_lista.itens["saudacao"].pontos == por_texto.itens["saudacao"].pontos
