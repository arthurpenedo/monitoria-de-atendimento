from monitoria_de_atendimento.checklist import monitorar


def test_protocolo_de_11_digitos_nao_e_cpf():
    m = monitorar("Atendente: Anotei o protocolo 12345678902 para o senhor.")
    assert m.ok("lgpd")


def test_cpf_com_digito_verificador_certo_continua_violando():
    m = monitorar("Atendente: O CPF 52998224725 é seu?")
    assert not m.ok("lgpd")


def test_digito_sobrescrito_nao_derruba_a_checagem():
    from monitoria_de_atendimento.checklist import _cpf_valido

    assert _cpf_valido("529.982.247-2²") is False
    assert _cpf_valido("529.982.247-25") is True


def test_tipo_errado_nao_e_cpf_e_nao_quebra():
    from monitoria_de_atendimento.checklist import _cpf_valido

    for valor in (None, 52998224725, 5.0, b"52998224725", ["52998224725"]):
        assert _cpf_valido(valor) is False


def test_cpf_de_numeros_repetidos_nao_conta():
    assert monitorar("Atendente: Digite 11111111111 no painel.").ok("lgpd")
