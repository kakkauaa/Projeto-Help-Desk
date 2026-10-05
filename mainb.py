import gradio as gr
from banco import conectar


# ==========================================
# CADASTRAR USUÁRIO
# ==========================================

def cadastrar_usuario(nome, email, numero):

    if not nome.replace(" ", "").isalpha():
        return "❌ Nome inválido."

    if not email:
        return "❌ Digite um e-mail."

    if not numero:
        return "❌ Digite um número de telefone."

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
            INSERT INTO usuarios (nome, email, numero)
            VALUES (%s, %s, %s)
        """

        valores = (nome, email, numero)

        cursor.execute(sql, valores)
        conexao.commit()

        cursor.close()
        conexao.close()

        return "✅ Usuário cadastrado com sucesso!"

    except Exception as erro:
        return f"❌ Erro: {erro}"


# ==========================================
# CADASTRAR CHAMADO
# ==========================================

def cadastrar_chamado(usuario, tipo, problema):
    if not usuario:
        return "❌ Informe o nome do usuário."

    if not problema:
        return "❌ Descreva o problema."

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        # Verificar se o usuário existe
        cursor.execute(
            "SELECT * FROM usuarios WHERE nome = %s",
            (usuario,)
        )

        usuario_encontrado = cursor.fetchone()

        if not usuario_encontrado:
            cursor.close()
            conexao.close()
            return "❌ Usuário não cadastrado."

        # Transformar o texto escolhido no Dropdown em número
        tipos_chamados = {
            "Problemas em dispositivos": 1,
            "Problemas em software": 2,
            "Dúvidas sobre os produtos": 3,
            "Falta de matéria-prima": 4,
            "Permissões": 5
        }

        tipo_id = tipos_chamados[tipo]

        status = "aberto"

        sql = """
            INSERT INTO chamados (tipo_problema, problema, status)
            VALUES (%s, %s, %s)
        """

        valores = (tipo_id, problema, status)

        cursor.execute(sql, valores)

        conexao.commit()

        id_chamado = cursor.lastrowid

        cursor.close()
        conexao.close()

        return f"✅ Chamado criado com sucesso! ID: {id_chamado}"

    except Exception as erro:
        return f"❌ Erro: {erro}"

# ==========================================
# VISUALIZAR CHAMADOS
# ==========================================

def visualizar_chamados():

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
            SELECT id, tipo_problema, problema, status
            FROM chamados
        """

        cursor.execute(sql)

        chamados = cursor.fetchall()

        cursor.close()
        conexao.close()

        return chamados

    except Exception as erro:
        return [[f"Erro: {erro}", "", "", ""]]


# ==========================================
# VISUALIZAR USUÁRIOS
# ==========================================

def visualizar_usuarios():

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
            SELECT nome, email, numero
            FROM usuarios
        """

        cursor.execute(sql)

        usuarios = cursor.fetchall()

        cursor.close()
        conexao.close()

        return usuarios

    except Exception as erro:
        return [[f"Erro: {erro}", "", ""]]


# ==========================================
# ATUALIZAR STATUS
# ==========================================

def atualizar_status(id_chamado, novo_status):

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
            UPDATE chamados
            SET status = %s
            WHERE id = %s
        """

        cursor.execute(
            sql,
            (novo_status, id_chamado)
        )

        conexao.commit()

        if cursor.rowcount == 0:
            resultado = "❌ Chamado não encontrado."
        else:
            resultado = "✅ Status atualizado com sucesso!"

        cursor.close()
        conexao.close()

        return resultado

    except Exception as erro:
        return f"❌ Erro: {erro}"


# ==========================================
# BUSCAR CHAMADO
# ==========================================

def buscar_chamado(id_chamado):

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
            SELECT id, tipo_problema, problema, status
            FROM chamados
            WHERE id = %s
        """

        cursor.execute(
            sql,
            (id_chamado,)
        )

        chamado = cursor.fetchone()

        cursor.close()
        conexao.close()

        if chamado:
            return (
                f"ID: {chamado[0]}\n"
                f"Tipo: {chamado[1]}\n"
                f"Problema: {chamado[2]}\n"
                f"Status: {chamado[3]}"
            )

        return "❌ Chamado não encontrado."

    except Exception as erro:
        return f"❌ Erro: {erro}"


# ==========================================
# BUSCAR USUÁRIO
# ==========================================

def buscar_usuario(nome):

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
            SELECT nome, email, numero
            FROM usuarios
            WHERE nome = %s
        """

        cursor.execute(
            sql,
            (nome,)
        )

        usuario = cursor.fetchone()

        cursor.close()
        conexao.close()

        if usuario:

            return (
                f"Nome: {usuario[0]}\n"
                f"E-mail: {usuario[1]}\n"
                f"Telefone: {usuario[2]}"
            )

        return "❌ Usuário não encontrado."

    except Exception as erro:
        return f"❌ Erro: {erro}"


# ==========================================
# EDITAR CHAMADO
# ==========================================

def editar_chamado(id_chamado, tipo, problema, status):

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
            UPDATE chamados
            SET tipo_problema = %s,
                problema = %s,
                status = %s
            WHERE id = %s
        """

        cursor.execute(
            sql,
            (tipo, problema, status, id_chamado)
        )

        conexao.commit()

        if cursor.rowcount == 0:
            resultado = "❌ Chamado não encontrado."
        else:
            resultado = "✅ Chamado atualizado com sucesso!"

        cursor.close()
        conexao.close()

        return resultado

    except Exception as erro:
        return f"❌ Erro: {erro}"


# ==========================================
# EDITAR USUÁRIO
# ==========================================

def editar_usuario(nome_antigo, novo_nome, email, numero):

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
            UPDATE usuarios
            SET nome = %s,
                email = %s,
                numero = %s
            WHERE nome = %s
        """

        cursor.execute(
            sql,
            (novo_nome, email, numero, nome_antigo)
        )

        conexao.commit()

        if cursor.rowcount == 0:
            resultado = "❌ Usuário não encontrado."
        else:
            resultado = "✅ Usuário atualizado com sucesso!"

        cursor.close()
        conexao.close()

        return resultado

    except Exception as erro:
        return f"❌ Erro: {erro}"


# ==========================================
# INTERFACE
# ==========================================

with gr.Blocks(
    title="Sistema Help Desk"
) as app:

    gr.Markdown("""
    # 🛠️ Sistema Help Desk

    Gerenciamento de usuários e chamados.
    """)


    # ---------------- USUÁRIOS ----------------

    with gr.Tab("👤 Usuários"):

        with gr.Tab("Cadastrar usuário"):

            nome = gr.Textbox(
                label="Nome"
            )

            email = gr.Textbox(
                label="E-mail"
            )

            numero = gr.Textbox(
                label="Telefone"
            )

            botao_cadastrar_usuario = gr.Button(
                "Cadastrar Usuário"
            )

            resultado_usuario = gr.Textbox(
                label="Resultado"
            )

            botao_cadastrar_usuario.click(
                cadastrar_usuario,
                inputs=[nome, email, numero],
                outputs=resultado_usuario
            )


        with gr.Tab("Visualizar usuários"):

            botao_visualizar_usuarios = gr.Button(
                "Visualizar Usuários"
            )

            tabela_usuarios = gr.Dataframe(
                headers=[
                    "Nome",
                    "E-mail",
                    "Telefone"
                ]
            )

            botao_visualizar_usuarios.click(
                visualizar_usuarios,
                outputs=tabela_usuarios
            )


        with gr.Tab("Buscar usuário"):

            nome_busca = gr.Textbox(
                label="Nome do usuário"
            )

            botao_buscar_usuario = gr.Button(
                "Buscar"
            )

            resultado_busca_usuario = gr.Textbox(
                label="Resultado",
                lines=5
            )

            botao_buscar_usuario.click(
                buscar_usuario,
                inputs=nome_busca,
                outputs=resultado_busca_usuario
            )


        with gr.Tab("Editar usuário"):

            nome_antigo = gr.Textbox(
                label="Nome atual"
            )

            novo_nome = gr.Textbox(
                label="Novo nome"
            )

            novo_email = gr.Textbox(
                label="Novo e-mail"
            )

            novo_numero = gr.Textbox(
                label="Novo telefone"
            )

            botao_editar_usuario = gr.Button(
                "Atualizar Usuário"
            )

            resultado_editar_usuario = gr.Textbox(
                label="Resultado"
            )

            botao_editar_usuario.click(
                editar_usuario,
                inputs=[
                    nome_antigo,
                    novo_nome,
                    novo_email,
                    novo_numero
                ],
                outputs=resultado_editar_usuario
            )


    # ---------------- CHAMADOS ----------------

    with gr.Tab("🎫 Chamados"):

        with gr.Tab("Abrir chamado"):

            usuario_chamado = gr.Textbox(
                label="Nome do usuário"
            )

            tipo_chamado = gr.Dropdown(
                choices=[
                    "Problemas em dispositivos",
                    "Problemas em software",
                    "Dúvidas sobre os produtos",
                    "Falta de matéria-prima",
                    "Permissões"
                ],
                label="Tipo do chamado"
            )

            problema = gr.Textbox(
                label="Descrição do problema",
                lines=5
            )

            botao_criar_chamado = gr.Button(
                "Abrir Chamado"
            )

            resultado_chamado = gr.Textbox(
                label="Resultado"
            )

            botao_criar_chamado.click(
                cadastrar_chamado,
                inputs=[
                    usuario_chamado,
                    tipo_chamado,
                    problema
                ],
                outputs=resultado_chamado
            )


        with gr.Tab("Visualizar chamados"):

            botao_visualizar_chamados = gr.Button(
                "Visualizar Chamados"
            )

            tabela_chamados = gr.Dataframe(
                headers=[
                    "ID",
                    "Tipo",
                    "Problema",
                    "Status"
                ]
            )

            botao_visualizar_chamados.click(
                visualizar_chamados,
                outputs=tabela_chamados
            )


        with gr.Tab("Buscar chamado"):

            id_busca = gr.Number(
                label="ID do chamado",
                precision=0
            )

            botao_buscar_chamado = gr.Button(
                "Buscar Chamado"
            )

            resultado_busca_chamado = gr.Textbox(
                label="Resultado",
                lines=5
            )

            botao_buscar_chamado.click(
                buscar_chamado,
                inputs=id_busca,
                outputs=resultado_busca_chamado
            )


        with gr.Tab("Atualizar status"):

            id_status = gr.Number(
                label="ID do chamado",
                precision=0
            )

            novo_status = gr.Dropdown(
                choices=[
                    "aberto",
                    "em andamento",
                    "fechado"
                ],
                label="Novo status"
            )

            botao_status = gr.Button(
                "Atualizar Status"
            )

            resultado_status = gr.Textbox(
                label="Resultado"
            )

            botao_status.click(
                atualizar_status,
                inputs=[
                    id_status,
                    novo_status
                ],
                outputs=resultado_status
            )


        with gr.Tab("Editar chamado"):

            id_editar = gr.Number(
                label="ID do chamado",
                precision=0
            )

            tipo_editar = gr.Textbox(
                label="Tipo do problema"
            )

            problema_editar = gr.Textbox(
                label="Descrição do problema",
                lines=4
            )

            status_editar = gr.Dropdown(
                choices=[
                    "aberto",
                    "em andamento",
                    "fechado"
                ],
                label="Status"
            )

            botao_editar_chamado = gr.Button(
                "Atualizar Chamado"
            )

            resultado_editar_chamado = gr.Textbox(
                label="Resultado"
            )

            botao_editar_chamado.click(
                editar_chamado,
                inputs=[
                    id_editar,
                    tipo_editar,
                    problema_editar,
                    status_editar
                ],
                outputs=resultado_editar_chamado
            )


# INICIAR O SISTEMA

app.launch()