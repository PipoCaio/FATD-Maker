import webview
from docxtpl import DocxTemplate
import os
import sys
import logging
from datetime import datetime

if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(__file__)

logging.basicConfig(
    filename='fatd_maker.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)
class Api:

    def gerar_documento(self, dados):
        try:
            doc = DocxTemplate(os.path.join(base_path, "alteradasso.docx"))
            
            dt1 = datetime.strptime(dados["dataDDMESAA"], "%Y-%m-%d")
            meses_curtos = ["JAN", "FEV", "MAR", "ABR", "MAIO", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]
            data_formatada = dt1.strftime(f"%d {meses_curtos[dt1.month-1]} %y")
            
            dt2 = datetime.strptime(dados["dia2D"], "%Y-%m-%d")
            meses_longos = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", 
                            "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]

    
            contexto = {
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
            doc.render(contexto)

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

    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
        
    html_path = os.path.join(base_path, "index.html")

    appdata_path = os.getenv('APPDATA')
    pasta_dados_oculta = os.path.join(appdata_path, "FATD_Maker_Data")
    
    if not os.path.exists(pasta_dados_oculta):
        os.makedirs(pasta_dados_oculta)

    webview.create_window(
        title="FATD-Maker",
        url=html_path,
        js_api=api,
        width=1000,
        height=800,
        min_size=(750, 600) 
    )

    webview.start(private_mode=False, storage_path=pasta_dados_oculta)