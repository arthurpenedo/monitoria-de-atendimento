import pytest

from monitoria_de_atendimento.benchmark import rodar


@pytest.mark.parametrize("n", [0, -1])
def test_rodar_com_n_menor_que_1_levanta_valueerror_claro(n):
    # antes: n=0 dava ZeroDivisionError e n=-1 imprimia um relatório vazio
    with pytest.raises(ValueError, match="n precisa ser 1 ou mais"):
        rodar(n)


@pytest.mark.parametrize("n", ["a", None, 2.5, True])
def test_rodar_com_n_que_nao_e_inteiro_levanta_typeerror_claro(n):
    with pytest.raises(TypeError, match="n precisa ser um inteiro"):
        rodar(n)
