# 📊 Automação – Relatório de Vendas via E-mail

Este projeto envia automaticamente um **Relatório de Vendas** para um endereço de e-mail usando **Python**, **Pandas** e **SMTP (Gmail)**.  
O relatório é gerado a partir de um arquivo Excel e enviado em formato HTML diretamente no corpo do e-mail.

---

## 🚀 Funcionalidades

- Leitura automática de planilha Excel contendo dados de vendas.
- Cálculo de:
  - **Faturamento por loja**
  - **Quantidade total de produtos vendidos**
  - **Ticket médio**
- Conversão das tabelas para HTML.
- Envio do relatório via **SMTP (Gmail)**.
- Suporte a anexos.

---

## 📂 Estrutura do Projeto

```
automacao/
│
├── relatorio_de_vendas/
│   └── principal.py        # Código principal
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🛠 Tecnologias Utilizadas

- Python 3.x  
- Pandas  
- OpenPyXL  
- ReportLab  
- SMTP (Gmail)

---

## 📥 Como Instalar

```bash
git clone https://github.com/GustavoRibeiroLobato/automacao
cd automacao
```

Crie um ambiente virtual:

```bash
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate   # Linux/Mac
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

## 📄 Como Usar

1. Coloque seu arquivo Excel na pasta `relatorio_de_vendas`.
2. No arquivo `principal.py`, altere:

```python
sender_email = "seu_email@gmail.com"
password = "sua_senha_de_app"
receiver_email = "destino@gmail.com"
```

⚠ Use **senha de aplicativo do Gmail**, não a senha da sua conta.

3. Execute o programa:

```bash
python relatorio_de_vendas/principal.py
```

---

## 👨‍💻 Autor

**Gustavo Ribeiro Lobato**  
Projeto criado para fins acadêmicos e portfólio.
