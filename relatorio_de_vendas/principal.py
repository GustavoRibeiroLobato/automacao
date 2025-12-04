"Envia relatório de venda sem uso do pdf"
import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from reportlab.lib.styles import getSampleStyleSheet


def enviar_email(com_arquivo, assunto, corpo, email_origem, senha, email_destino):
    msg = MIMEMultipart()
    msg['From'] = email_origem
    msg["To"] = email_destino
    msg["Subject"] = assunto

    msg.attach(MIMEText(corpo, getSampleStyleSheet()['Normal']))

    with open(com_arquivo, 'rb') as arq:
        parte = MIMEBase('application', "octen-stream")
        parte.set_payload(arq.read())
        encoders.encode_base64(parte)
        parte.add_header('Content-Disposition', f'attachment; filename = {com_arquivo}')
        msg.attach(parte)

    with smtplib.SMTP('smtp.gmail.com', 587) as servidor:
        servidor.starttls()
        servidor.login(email_origem, senha)
        servidor.send_message(msg)


#principal


tabela_venda = pd.read_excel('Nome_do_Arquivo.xlsx')
pd.set_option('display.max_columns', None)

print("FATURAMENTO")
faturamento = tabela_venda[['ID Loja', 'Valor Final']].groupby('ID Loja').sum()
print(faturamento)
print("="*30)

print("Produtos totais")
produtos_total = tabela_venda[['ID Loja', "Quantidade"]].groupby("ID Loja").sum()
print(produtos_total)
print("="*30)

print("Ticket Médio")
ticket = (faturamento["Valor Final"] / produtos_total["Quantidade"]).to_frame()
ticket = ticket.rename(columns = {0: "Ticket Médio"})
print(ticket)


smtp_server = "smtp.gmail.com"
port = 587
sender_email = "remetente@gmail.com"
password = ""   # senha de aplicativo do Gmail
#OBS: NÃO É SUA SENHA DE LOGIN
receiver_email = "destinatário@gmail.com"

# Criar mensagem com assunto e corpo HTML
subject = "Relatório de Vendas"
html_body = f"""
<h2>Olá!</h2>
<p>Esse é o <b>Relatório de Vendas</b> .</p>

<p>FATURAMENTO</p>
{faturamento.to_html(formatters={"Valor Final": "R${:,.2f}".format})}

<p>PRODUTOS TOTAIS</p>
{produtos_total.to_html()}

<p>TICKET MÉDIO</p>
{ticket.to_html(formatters={"Ticket Médio": "R${:,.2f}".format})}
"""

# Monta o e-mail
message = MIMEText(html_body, "html", "utf-8")
message["Subject"] = subject
message["From"] = sender_email
message["To"] = receiver_email

# Enviar
with smtplib.SMTP(smtp_server, port) as server:
    server.starttls()
    server.login(sender_email, password)
    server.sendmail(sender_email, receiver_email, message.as_string())

print("\nemail enviado")
