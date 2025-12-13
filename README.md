Workflow DSL
============

Uma DSL mínima para descrever workflows de terminal com etapas sequenciais, dependências explícitas e comandos shell, usando ANTLR4 + Python.

Exemplo rápido
--------------

```
workflow build_project {
  step install {
    run "npm install"
  }

  step lint {
    run "npm run lint"
    depends install
  }

  step test {
    run "npm test"
    depends lint
  }

  step build {
    run "npm run build"
    depends test
  }
}
```

Cada `step` tem pelo menos um comando `run "..."` e pode declarar dependências via `depends step_a, step_b`. Dependências são resolvidas recursivamente e detectamos ciclos.

Estrutura do projeto
--------------------

- `grammar/Workflow.g4`: gramática ANTLR da DSL.
- `scripts/generate_parser.sh`: gera o parser para Python em `workflow/generated/`.
- `workflow/parser.py`: frontend que envolve o parser gerado e constrói o modelo.
- `workflow/executor.py`: backend que roda os steps com ordenação topológica.
- `workflow/cli.py`: CLI para executar arquivos `.workflow`.
- `examples/basic.workflow`: exemplo de workflow.
- `requirements.txt`: dependências de runtime (`antlr4-python3-runtime`).

Arquitetura Python
-----------------------------------------

- `workflow/parser.py`: usa o código gerado em `workflow/generated/` (ANTLR) para transformar o arquivo `.workflow` em objetos Python (`Workflow`, `Step`) e valida duplicidade/ausência de steps e variáveis.
- `workflow/model.py`: define as estruturas de dados imutáveis `Workflow`, `Step` e `ConditionalRun`.
- `workflow/errors.py`: tipos de exceção específicos para parse, validação e execução.
- `workflow/executor.py`: recebe um `Workflow` do parser, resolve dependências, verifica condições `only_if`, faz substituição de variáveis e executa os comandos com `subprocess`.
- `workflow/cli.py`: cola tudo; faz parse do arquivo, escolhe o workflow, chama o executor e imprime saídas/erros.
- `workflow/__init__.py`: reexporta funções principais para uso via API (`parse_workflow_*`, `execute_workflow`).

Instalação e geração do parser
------------------------------

1) Instale o runtime Python:
```
pip install -r requirements.txt
```

1) Instale a ferramenta ANTLR 4 (jar ou script `antlr4` no PATH) e gere o parser:
```
scripts/generate_parser.sh
```
O script usa `antlr4` se estiver no PATH ou a variável `ANTLR_JAR` apontando para o jar.

Uso via CLI
-----------

Após gerar o parser:
```
python -m workflow.cli examples/basic.workflow --step build --dry-run
python -m workflow.cli examples/basic.workflow --workflow build_project
```
- Sem `--workflow`, o arquivo precisa ter apenas um `workflow`.
- `--step nome` executa só aquele step e suas dependências.
- `--dry-run` apenas imprime o plano.

Variáveis globais
-----------------

- Declare com `var nome = "valor"` no topo do arquivo (antes dos workflows).
- Use em comandos com `$nome`:
```
var project = "meu-app"
var build_dir = "dist"

workflow build_project {
  step build {
    run "npm run build --project $project"
  }

  step deploy {
    run "scp -r $build_dir server:/var/www/$project"
    depends build
  }
}
```
- Variáveis são resolvidas antes da execução; referências inexistentes geram erro de validação.

Condicionais (`only_if`)
------------------------

- Dentro de um `step`, você pode condicionar comandos:
```
step test {
  run "npm test"
  only_if ci {
    run "echo Enviando cobertura..."
    run "npm run coverage:upload"
  }
}
```
- Avaliação: a condição é um identificador; se existir como variável global, usa esse valor; caso contrário procura em variáveis de ambiente; se não achar, gera erro de validação.
- Verdadeiro/falso: só aceita strings booleanas (case-insensitive). Verdadeiro se em `{"1","true","yes","on"}`; falso se em `{"", "0","false","no","off"}`. Qualquer outro valor gera erro de validação.
- Escopo: a condição não enxerga variáveis locais de step, apenas globais ou de ambiente.
- Execução: os `run` do `only_if` são executados após os `run` diretos do step.
- Em `--dry-run`, comandos condicionais informam se foram executados ou pulados.

API Python
----------

```
from workflow import parse_workflow_file, execute_workflow

workflows = parse_workflow_file("examples/basic.workflow")
wf = workflows[0]
execute_workflow(wf, target_step="build")
```

Gramática (resumo)
------------------

- Arquivo contém zero ou mais `var nome = "valor"` seguidos de um ou mais `workflow <nome> { ... }`.
- Cada workflow contém steps: `step <nome> { ... }`.
- Cada step aceita: vários `run "<cmd>"`; opcional `depends a, b`; blocos condicionais `only_if cond { run "<cmd>" ... }`.
- Condição é um identificador; precisa estar em variável global ou de ambiente com valor booleano válido (`true/false/yes/no/on/off/1/0` ou vazio para falso); caso contrário, erro.
- Comentários `//` e `/* ... */` são ignorados.

Equipe
------

- João Victor Alves Silva
- Pedro Victor Silvestre de Melo Silva

Execução no Codespaces
----------------------

- Abra o Codespaces no repositório.
- No terminal, execute:
```
pip install -r requirements.txt
scripts/generate_parser.sh
python -m workflow.cli examples/basic.workflow --step deploy --dry-run
```
- O JAR do ANTLR está incluído em `scripts/`, então não é necessário baixar nada além do `pip install`.

Notas de implementação
----------------------

- `workflow/parser.py` levanta `WorkflowParseError` para erros léxicos/sintáticos e `WorkflowValidationError` para problemas semânticos (passo duplicado, step sem `run`).
- `workflow/executor.py` realiza ordenação topológica, valida dependências inexistentes e detecta ciclos antes de executar.
- Execução usa `subprocess.run` com `shell=True`; `env` pode ser sobreposto.
