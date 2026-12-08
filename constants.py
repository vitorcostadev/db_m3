TITLE = """
================================
    SISTEMA DE CONDOMÍNIO
================================
"""

MENU = f"""
{TITLE}

[1] - Gerenciar Pagadores
[2] - Gerenciar Unidades
[3] - Gerenciar Pagamentos
[4] - Baixar Comprovante
[5] - Listar Pagamentos
[0] - Sair
"""

PAYERS = f"""
{TITLE}

[1] - Inserir Pagador
[2] - Remover Pagador
[3] - Listar todos os pagadores
[0] - Voltar ao menu
"""

UNITS = f"""
{TITLE}

[1] - Inserir Unidade
[2] - Remover Unidade
[3] - Listar todas as unidades
[0] - Voltar ao menu
"""

PAYMENTS = f"""
{TITLE}

[1] - Inserir Pagamento
[2] - Remover Pagamento
[3] - Listar todos os pagamentos
[0] - Voltar ao menu
"""
# Tables
PROCEDURES = {
    "insert": {
        "Payer": "insertPayer",
        "Unity": "insertUnity",
        "CondominiumPayment": "insertCondominiumPayment"
    },
    "delete": {
        "Payer": "deletePayer",
        "Unity": "deleteUnity",
        "CondominiumPayment": "deleteCondominiumPayment"
    }
}

INSERT_FIELDS = {
    "Payer": (
        "firstName",
        "lastName",
        "email",
        "phone"
    ),
    "Unity": (
        "location",
    ),
    "CondominiumPayment": (
        "paymentDate",
        "comprovante",
        "yearRef",
        "monthRef",
        "payer",
        "unity"
    )
}

ALLOWED_TABLES = {
    "Payer",
    "Unity",
    "CondominiumPayment"
}