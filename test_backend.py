import os
import pytest
from FATD_Maker import Api

@pytest.fixture
def dados_teste_validos():
    return {
        "dataDDMESAA": "2026-06-05",
        "Nproc": "01",
        "N_aluno": "03",
        "idt_aluno": "098.765.432-1",
        "nome_aluno": "Lenicio",
        "posto_grad_part": "Asp",
        "idt_part": "011.012.014-5",
        "nome_part": "Patriota",
        "motivo": "Fato simulado para validação de integridade de testes de software.",
        "dia2D": "2026-06-01",
        "posto_grad_sgte": "1º Sgt",
        "nome_sgte": "Valderota",
        "posto_grad_instr_chef": "Maj",
        "nome_instr_chef": "Padrão"
    }

def test_gerar_documento_com_sucesso(dados_teste_validos):
    api = Api()
    nome_arquivo_esperado = f"{dados_teste_validos['Nproc']}proc.docx"

    if os.path.exists(nome_arquivo_esperado):
        os.remove(nome_arquivo_esperado)
    
    resultado = api.gerar_documento(dados_teste_validos)

    assert resultado is True, "A geração do documento deveria retornar True para dados válidos."
    assert os.path.exists(nome_arquivo_esperado), f"O arquivo final '{nome_arquivo_esperado}' deveria ter sido gerado no disco."

    #Limpar né? tbm n sou um porco...
    if os.path.exists(nome_arquivo_esperado):
        os.remove(nome_arquivo_esperado)

def test_gerar_documento_falha_se_template_nao_existir(dados_teste_validos):
   
    api = Api()
    
    template_real = "alteradasso.docx"
    template_temporario = "alteradasso_backup.docx"
    
    template_existia = os.path.exists(template_real)
    if template_existia:
        os.rename(template_real, template_temporario)
        
    try:
        resultado = api.gerar_documento(dados_teste_validos)
        assert resultado is False, "A API deveria retornar False se o arquivo template não existir."
    finally:
        if template_existia:
            os.rename(template_temporario, template_real)