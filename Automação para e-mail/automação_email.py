import win32com.client as win32
import pandas as pd
from pathlib import Path

import uteis

def tela_inicio():
    while True:
        print('\033[31m=' * 50)
        print(f"\033[1:97:41m{'E-mail automatico':^50}\033[m")
        print('\033[31m=\033[m' * 50)
        print('\033[1:34m1. Realizar cobranças via e-mail.\n2. Sair.\033[m')
        print('\033[31m-\033[m' * 50)
        r1 = input('\033[1:33mEscolha uma opção valida: \033[m').strip()

        if r1 == '1':
            print('\033[31m=' * 50)
            print(f"\033[1:97:41m{'E-mail automatico':^50}\033[m")
            print('\033[31m=\033[m' * 50)
            print('\033[1:34m1. Lembrete para funcionários.\n2. Lembrete ao Gestor.\n3. Cobrança ao gestor.\033[m')
            print('\033[31m-\033[m' * 50)
            r2 = input('\033[1:33mEscolha uma opção valida: \033[m').strip()

            if r2 in {'1', '2', '3'}:
                processar_envios(r2)
            else:
                print('\033[31mEscolha uma opção válida...\033[m')
        elif r1 == '2':
            print('\033[36mAté a próxima...\033[m')
            break
        else:
            print('\033[31mEscolha uma opção válida...\033[m')



def enviar_email_funcionario(destinatario: str, nome: str, funcionarios: str, pendencias: str):
    outlook = win32.Dispatch('outlook.application')
    mensagem = outlook.CreateItem(0)
    mensagem.SentOnBehalfOfName = "marcos.junior212@aluno.unip.br"
    mensagem.To = destinatario
    mensagem.Subject = f"{nome} - Evite impactos na folha: regularize o ponto agora"
    mensagem.HTMLBody = uteis.lembrete_funcionario(nome, destinatario, funcionarios, pendencias)
    mensagem.Send()

    print('\033[1:32m-\033[m' * 50)
    print(f'\033[1:32mEmail (funcionário) enviado para {nome}\033[m')
    print('\033[1:32m-\033[m' * 50)


def enviar_email_gestor(destinatario: str, nome: str, funcionarios: str, pendencias: str):
    outlook = win32.Dispatch('outlook.application')
    mensagem = outlook.CreateItem(0)
    mensagem.SentOnBehalfOfName = "marcos_.antonio7@icloud.com"
    mensagem.To = destinatario
    mensagem.Subject = f"{nome} - Evite impactos na folha: regularize o ponto agora"
    mensagem.HTMLBody = uteis.lembrete_gestor(nome, destinatario, funcionarios, pendencias)
    mensagem.Send()

    print('\033[1:32m-\033[m' * 50)
    print(f'\033[1:32m Email (gestor) enviado para {nome} \033[m')
    print('\033[1:32m-\033[m' * 50)



REQUIRED_COLUMNS = ["destinatario", "nome", "funcionarios", "pendencias"]


def carregar_base(caminho: Path) -> pd.DataFrame:
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo '{caminho}' não encontrado.")

    df = pd.read_csv(caminho, sep=";", encoding="utf-8-sig", dtype=str)
    df.columns = df.columns.str.strip()

    faltantes = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if faltantes:
        raise ValueError(
            f"Colunas necessárias não encontradas na base: {faltantes}\n"
            f"Colunas disponíveis: {list(df.columns)}"
        )

    # Limpeza básica
    for c in REQUIRED_COLUMNS:
        df[c] = df[c].fillna("").astype(str).str.strip()

    # Remove linhas sem destinatário ou nome
    df = df[(df["destinatario"] != "") & (df["nome"] != "")]
    return df


def processar_envios(tipo: str, base_path: Path = Path("base.csv")):
    """
    tipo:
      '1' - Lembrete para funcionários (usa uteis.lembrete_funcionario)
      '2' - Lembrete ao Gestor       (usa uteis.lembrete_gestor)
      '3' - Cobrança ao gestor       (usa uteis.lembrete_gestor)  # pode diferenciar pelo HTML
    """
    try:
        df = carregar_base(base_path)
    except Exception as e:
        print(f"Erro ao carregar base: {e}")
        return



    for _, row in df.iterrows():
        destinatario = row["destinatario"]
        nome = row["nome"]
        funcionarios = row["funcionarios"]
        pendencias = row["pendencias"]

        try:
            if tipo == '1':
                enviar_email_funcionario(destinatario, nome, funcionarios, pendencias)
            elif tipo in {'2', '3'}:
                # Se quiser diferenciar assunto/corpo entre '2' e '3', ajuste no uteis.lembrete_gestor
                enviar_email_gestor(destinatario, nome, funcionarios, pendencias)
            else:
                print("Tipo de envio inválido.")
                return
        except Exception as e:
            print('\033[1:31m - \033[m' * 50)
            print(f'\033[1:31Falha ao enviar para {nome}\033[m')
            print('\033[1:31m - \033[m' * 50)

if __name__ == "__main__":
    tela_inicio()