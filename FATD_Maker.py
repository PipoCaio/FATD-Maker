import webview
from docx import Document
import os
import sys
from datetime import datetime

if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(__file__)


def substituir_no_documento(doc, antigo, novo):
    def processar_paragrafo(paragrafo):
        texto = "".join(run.text for run in paragrafo.runs)
        if antigo not in texto:
            return 0

        pos = texto.find(antigo)
        fim = pos + len(antigo)
        cursor = 0

        for run in paragrafo.runs:
            prox = cursor + len(run.text)

            if prox <= pos or cursor >= fim:
                cursor = prox
                continue

            ini = max(0, pos - cursor)
            fim_local = min(len(run.text), fim - cursor)

            run.text = (
                run.text[:ini] +
                (novo if cursor <= pos < prox else "") +
                run.text[fim_local:]
            )

            cursor = prox

        return 1

    total = 0

    for p in doc.paragraphs:
        total += processar_paragrafo(p)

    for tabela in doc.tables:
        for linha in tabela.rows:
            for celula in linha.cells:
                for p in celula.paragraphs:
                    total += processar_paragrafo(p)

    return total


class Api:

    def gerar_documento(self, dados):
        try:
            doc = Document(os.path.join(base_path, "altera.docx"))
            

            dt1 = datetime.strptime(dados["dataDDMESAA"], "%Y-%m-%d")
            meses_curtos = ["JAN", "FEV", "MAR", "ABR", "MAIO", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]
            data_formatada = dt1.strftime(f"%d {meses_curtos[dt1.month-1]} %y")
            dt2 = datetime.strptime(dados["dia2D"], "%Y-%m-%d")
            meses_longos = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", 
                            "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]

            substituicoes = {
                "ano4D": dt1.strftime("%Y"),            
                "dataDDMESAA": data_formatada,
                "Nproc": dados["Nproc"],

                "N_aluno": dados["N_aluno"],
                "idt_aluno": dados["idt_aluno"],
                "nome_aluno": dados["nome_aluno"],

                "posto_grad_part": dados["posto_grad_part"],
                "idt_part": dados["idt_part"],
                "nome_part": dados["nome_part"],

                "motivo": dados["motivo"],

                "dia2D": dt2.strftime("%d"),
                "mes_full": meses_longos[dt2.month-1],

                "nome_sgte": dados["nome_sgte"],
                "posto_grad_sgte": dados["posto_grad_sgte"],
                "nome_instr_chef": dados["nome_instr_chef"],
                "posto_grad_instr_chef": dados["posto_grad_instr_chef"],
            }

            for chave, valor in substituicoes.items():
                substituir_no_documento(doc, chave, str(valor))

            saida_dir = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.getcwd()
            caminho = os.path.join(saida_dir, f"{dados['Nproc']}proc.docx")

            doc.save(caminho)
            return True
        except Exception as e:
            print(f"Erro ao gerar: {e}")
            return False


# ===============================
#         SENTIUUUUUUU
# ===============================

if __name__ == "__main__":
    api = Api()
    
    html_path = os.path.join(base_path, "index.html")

    webview.create_window(
        title="FATD-Maker",
        url= html_path,
        js_api=api,
        width=1000,
        height=800
    )

    webview.start()
