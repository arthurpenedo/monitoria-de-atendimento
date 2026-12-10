import pytest

from monitoria_de_atendimento.checklist import monitorar, relatorio


@pytest.mark.parametrize("valor", [None, "texto", {"itens": {}}])
def test_relatorio_com_algo_que_nao_e_monitoria_levanta_typeerror_claro(valor):
    with pytest.raises(TypeError, match="relatorio espera uma Monitoria"):
        relatorio(valor)


def test_relatorio_com_monitoria_de_verdade_continua_funcionando():
    assert "Nota:" in relatorio(monitorar("Atendente: Bom dia, tudo bem?\nCliente: Oi."))
