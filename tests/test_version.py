import pytest

from monitoria_de_atendimento import __version__
from monitoria_de_atendimento.cli import main


def test_version_mostra_nome_e_versao_e_sai_com_0(capsys):
    with pytest.raises(SystemExit) as e:
        main(["--version"])
    assert e.value.code == 0
    assert capsys.readouterr().out.strip() == f"monitoria-de-atendimento {__version__}"
