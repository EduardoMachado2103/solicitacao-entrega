import os
import requests
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# URL do Power Automate
POWER_AUTOMATE_URL = os.environ.get("POWER_AUTOMATE_URL")

# Locais permitidos
LOCAIS = {
    "KLABIN VALMET": "VILMA BRITO",
    "USIMINAS IPATINGA": "JOAO FARIAS",
    "HYDRO BARCARENA": "SAMARAH OLIVEIRA",
    "MATRIZ SEDE CURITIBA": "EDUARDO MACHADO",
    "TERNIUM RIO DE JANEIRO": "ANA FORTUNA"
}

HTML = """
<!DOCTYPE html>
<html lang="pt-BR">

<head>

<meta charset="UTF-8">

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Solicitação de Entrega</title>

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    min-height: 100vh;
    font-family: Arial, sans-serif;

    background: linear-gradient(
        135deg,
        #331230,
        #415786
    );

    display: flex;
    align-items: center;
    justify-content: center;

    padding: 20px;
}

.container {
    width: 100%;
    max-width: 600px;
}

.card {
    background: white;
    border-radius: 18px;
    padding: 35px;

    box-shadow:
        0 20px 60px
        rgba(0, 0, 0, 0.30);
}

.header {
    text-align: center;
    margin-bottom: 30px;
}

.logo {
    display: inline-block;

    background: #331230;
    color: white;

    padding: 8px 18px;

    border-radius: 8px;

    font-size: 11px;
    font-weight: bold;

    letter-spacing: 1px;

    margin-bottom: 15px;
}

h1 {
    color: #331230;
    margin: 0 0 8px 0;
    font-size: 27px;
}

.descricao {
    color: #666;
    font-size: 14px;
}

.campo {
    margin-bottom: 20px;
}

label {
    display: block;

    color: #331230;

    font-size: 12px;

    font-weight: bold;

    margin-bottom: 7px;
}

input,
select {

    width: 100%;

    height: 48px;

    border: 1px solid #d5d5d5;

    border-radius: 9px;

    padding: 0 14px;

    font-size: 15px;

    outline: none;
}

input:focus,
select:focus {

    border-color: #006411;

    box-shadow:
        0 0 0 3px
        rgba(0, 100, 17, 0.12);
}

button {

    width: 100%;

    height: 50px;

    border: none;

    border-radius: 9px;

    background: #006411;

    color: white;

    font-size: 14px;

    font-weight: bold;

    cursor: pointer;
}

button:hover {
    background: #007b16;
}

button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}

.mensagem {

    margin-top: 18px;

    padding: 14px;

    border-radius: 9px;

    font-size: 13px;

    text-align: center;

    font-weight: bold;
}

.sucesso {

    background: #e8f5ea;

    color: #006411;

    border: 1px solid #b8dfbd;
}

.erro {

    background: #fbeaea;

    color: #a00000;

    border: 1px solid #edbaba;
}

@media (max-width: 600px) {

    .card {
        padding: 25px 20px;
    }

    h1 {
        font-size: 23px;
    }

}

</style>

</head>

<body>

<div class="container">

<div class="card">

<div class="header">

<div class="logo">
SOLICITAÇÃO
</div>

<h1>
Solicitação de Entrega
</h1>

<p class="descricao">
Preencha os dados para solicitar a entrega
</p>

</div>

<form id="formulario">

<div class="campo">

<label for="cadastro">
CADASTRO
</label>

<input
    type="text"
    id="cadastro"
    maxlength="5"
    inputmode="numeric"
    placeholder="Digite o cadastro"
>

</div>


<div class="campo">

<label for="cpf">
CPF
</label>

<input
    type="text"
    id="cpf"
    maxlength="14"
    inputmode="numeric"
    placeholder="000.000.000-00"
>

</div>


<div class="campo">

<label for="nome">
NOME
</label>

<input
    type="text"
    id="nome"
    placeholder="Digite o nome completo"
>

</div>


<div class="campo">

<label for="local">
LOCAL ENTREGA
</label>

<select id="local">

<option value="">
Selecione o local de entrega
</option>

{% for local, responsavel in locais.items() %}

<option value="{{ local }}">
{{ local }} - {{ responsavel }}
</option>

{% endfor %}

</select>

</div>


<button
    type="submit"
    id="botao"
>
SOLICITAR
</button>


<div
    id="mensagem"
    class="mensagem"
    style="display:none;"
>
</div>

</form>

</div>

</div>


<script>

const formulario =
    document.getElementById("formulario");

const cadastro =
    document.getElementById("cadastro");

const cpf =
    document.getElementById("cpf");

const nome =
    document.getElementById("nome");

const local =
    document.getElementById("local");

const botao =
    document.getElementById("botao");

const mensagem =
    document.getElementById("mensagem");


/* CADASTRO */

cadastro.addEventListener(
    "input",
    function () {

        let valor = cadastro.value;

        valor = valor.replace(
            /\\D/g,
            ""
        );

        cadastro.value =
            valor.substring(0, 5);
    }
);


/* CPF */

cpf.addEventListener(
    "input",
    function () {

        let valor = cpf.value;

        valor = valor.replace(
            /\\D/g,
            ""
        );

        valor = valor.substring(
            0,
            11
        );

        if (valor.length > 9) {

            valor =
                valor.substring(0, 3)
                + "."
                + valor.substring(3, 6)
                + "."
                + valor.substring(6, 9)
                + "-"
                + valor.substring(9, 11);

        } else if (valor.length > 6) {

            valor =
                valor.substring(0, 3)
                + "."
                + valor.substring(3, 6)
                + "."
                + valor.substring(6);

        } else if (valor.length > 3) {

            valor =
                valor.substring(0, 3)
                + "."
                + valor.substring(3);
        }

        cpf.value = valor;
    }
);


/* MENSAGEM */

function mostrarMensagem(texto, sucesso) {

    mensagem.style.display = "block";

    mensagem.textContent = texto;

    if (sucesso) {

        mensagem.className =
            "mensagem sucesso";

    } else {

        mensagem.className =
            "mensagem erro";
    }
}


/* ENVIO */

formulario.addEventListener(
    "submit",
    async function (event) {

        event.preventDefault();

        const valorCadastro =
            cadastro.value.trim();

        const valorCPF =
            cpf.value.trim();

        const valorNome =
            nome.value.trim();

        const valorLocal =
            local.value.trim();


        if (!valorCadastro) {

            mostrarMensagem(
                "Informe o cadastro.",
                false
            );

            return;
        }


        const cpfNumeros =
            valorCPF.replace(
                /\\D/g,
                ""
            );


        if (cpfNumeros.length !== 11) {

            mostrarMensagem(
                "Informe um CPF válido.",
                false
            );

            return;
        }


        if (!valorNome) {

            mostrarMensagem(
                "Informe o nome.",
                false
            );

            return;
        }


        if (!valorLocal) {

            mostrarMensagem(
                "Selecione o local de entrega.",
                false
            );

            return;
        }


        botao.disabled = true;

        botao.textContent =
            "ENVIANDO...";


        try {

            const resposta =
                await fetch(
                    "/solicitar",
                    {

                        method: "POST",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body: JSON.stringify({

                            cadastro:
                                valorCadastro,

                            cpf:
                                valorCPF,

                            nome:
                                valorNome,

                            local:
                                valorLocal

                        })
                    }
                );


            const resultado =
                await resposta.json();


            mostrarMensagem(
                resultado.mensagem,
                resultado.ok
            );


            if (resultado.ok) {
                formulario.reset();
            }


        } catch (erro) {

            console.error(erro);

            mostrarMensagem(
                "Erro ao conectar ao sistema.",
                false
            );
        }


        botao.disabled = false;

        botao.textContent =
            "SOLICITAR";

    }
);

</script>

</body>

</html>
"""


# ============================================================
# ENVIA PARA O POWER AUTOMATE
# ============================================================

def enviar_power_automate(
    cadastro,
    cpf,
    nome,
    local
):

    if not POWER_AUTOMATE_URL:

        print(
            "POWER_AUTOMATE_URL não configurada."
        )

        return False


    responsavel = LOCAIS.get(local)


    if not responsavel:

        print(
            "Local inválido."
        )

        return False


    dados = {

        "cadastro": cadastro,

        "cpf": cpf,

        "nome": nome,

        "local": local,

        "responsavel": responsavel
    }


    print()
    print("=" * 50)
    print("ENVIANDO AO POWER AUTOMATE")
    print("=" * 50)
    print(dados)
    print("=" * 50)


    try:

        resposta = requests.post(

            POWER_AUTOMATE_URL,

            json=dados,

            timeout=30
        )


        print(
            "Status:",
            resposta.status_code
        )


        print(
            "Resposta:",
            resposta.text
        )


        return resposta.ok


    except Exception as erro:

        print(
            "Erro:",
            erro
        )

        return False


# ============================================================
# PÁGINA INICIAL
# ============================================================

@app.route("/")
def inicio():

    return render_template_string(
        HTML,
        locais=LOCAIS
    )


# ============================================================
# RECEBE SOLICITAÇÃO
# ============================================================

@app.route(
    "/solicitar",
    methods=["POST"]
)
def solicitar():

    dados = request.get_json(
        silent=True
    )


    if not dados:

        return jsonify({

            "ok": False,

            "mensagem":
                "Dados inválidos."

        }), 400


    cadastro = str(
        dados.get(
            "cadastro",
            ""
        )
    ).strip()


    cpf = str(
        dados.get(
            "cpf",
            ""
        )
    ).strip()


    nome = str(
        dados.get(
            "nome",
            ""
        )
    ).strip()


    local = str(
        dados.get(
            "local",
            ""
        )
    ).strip()


    if not cadastro:

        return jsonify({

            "ok": False,

            "mensagem":
                "Informe o cadastro."

        }), 400


    if len(cadastro) > 5:

        return jsonify({

            "ok": False,

            "mensagem":
                "Cadastro deve possuir no máximo 5 caracteres."

        }), 400


    cpf_numeros = "".join(

        caractere

        for caractere in cpf

        if caractere.isdigit()
    )


    if len(cpf_numeros) != 11:

        return jsonify({

            "ok": False,

            "mensagem":
                "CPF inválido."

        }), 400


    if not nome:

        return jsonify({

            "ok": False,

            "mensagem":
                "Informe o nome."

        }), 400


    if local not in LOCAIS:

        return jsonify({

            "ok": False,

            "mensagem":
                "Local de entrega inválido."

        }), 400


    sucesso = enviar_power_automate(

        cadastro,

        cpf,

        nome,

        local

    )


    if not sucesso:

        return jsonify({

            "ok": False,

            "mensagem":
                "Não foi possível enviar a solicitação."

        }), 500


    return jsonify({

        "ok": True,

        "mensagem":
            "Solicitação enviada com sucesso!"

    })


# ============================================================
# INICIAR
# ============================================================

if __name__ == "__main__":

    port = int(
        os.environ.get(
            "PORT",
            5000
        )
    )


    print()
    print("=" * 50)
    print("SISTEMA DE SOLICITAÇÃO DE ENTREGA")
    print("=" * 50)
    print()
    print(
        f"Acesse: http://127.0.0.1:{port}"
    )
    print()


    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )