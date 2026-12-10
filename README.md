<<<<<<< HEAD
# Gestão de Inscrições em Oficinas e Eventos do Campus

Avaliação Paralela de Programação I - IF Baiano, Campus Senhor do Bonfim - Curso Técnico em Informática

Aluno: Oscar Samuel Pereira da Silva

## 1. Situação-problema escolhida

Opção 2: Gestão de Inscrições em Oficinas e Eventos do Campus.

A Coordenação de Extensão organiza palestras, minicursos e oficinas durante os eventos acadêmicos, mas as inscrições feitas em planilhas avulsas ultrapassam a lotação máxima dos auditórios e laboratórios. O usuário do sistema é o servidor organizador do evento, que precisa cadastrar atividades com suas vagas, consultar as atividades e os inscritos, atualizar dados e cancelar atividades que não atingiram quórum.

Regras de negócio principais:

- Uma atividade não pode ser cadastrada com capacidade menor ou igual a zero.
- Um participante não pode ser inscrito em uma atividade cujas vagas disponíveis tenham chegado a zero.

Regras complementares adotadas na abstração do problema:

- A capacidade de uma atividade não pode ser reduzida para um valor menor que o número de participantes já inscritos.
- O mesmo participante não pode ser inscrito duas vezes na mesma atividade.

## 2. Levantamento de requisitos

### Requisitos Funcionais (RF)

- RF01 - Cadastrar atividade (título, tipo, data e capacidade), recebendo um id único.
- RF02 - Consultar atividades: listar todas, listar somente as que possuem vagas e exibir os detalhes e inscritos de uma atividade.
- RF03 - Atualizar os dados de uma atividade (título, tipo, data e capacidade).
- RF04 - Excluir (cancelar) uma atividade, com confirmação do usuário.
- RF05 - Inscrever um participante em uma atividade, reduzindo uma vaga disponível.
- RF06 - Impedir o cadastro de atividade com capacidade menor ou igual a zero.
- RF07 - Impedir a inscrição em atividade sem vagas disponíveis.
- RF08 - Impedir a redução da capacidade abaixo do número de inscritos.
- RF09 - Impedir a inscrição duplicada do mesmo participante na mesma atividade.
- RF10 - Validar entradas: campos vazios, valores numéricos incorretos, datas inválidas, tipo de atividade inválido e ID inexistente.

### Requisitos Não Funcionais (RNF)

- RNF01 - Modularização em arquitetura MVC funcional (model.py, view.py, controller.py e main.py).
- RNF02 - Persistência automática em arquivo oficinas.json após cada modificação.
- RNF03 - Interface em terminal com saída colorida (sucesso em verde, alertas em amarelo e erros em vermelho).
- RNF04 - Tratamento de exceções e de entradas inválidas sem encerrar o programa.
- RNF05 - Código escrito em Python 3, utilizando apenas a biblioteca padrão.

## 3. Divisão MVC

- model.py: camada de dados. Contém as funções de carregar e salvar o arquivo JSON e as funções de criar, buscar, atualizar e remover registros na lista de dicionários, atribuindo um id único a cada atividade. Não utiliza input() nem print().
- view.py: camada de apresentação. Contém a função colorir, os menus, a listagem em formato de tabela, as mensagens de feedback e a leitura das entradas do usuário. Não acessa o arquivo JSON e não possui regras de negócio.
- controller.py: camada de controle. Aciona a view para pedir os dados, valida as entradas, aplica as regras de negócio e, quando os dados são válidos, aciona o model e salva o arquivo JSON. Em caso de erro, exibe a mensagem em vermelho e permite nova tentativa sem perder os dados já informados.
- main.py: ponto de entrada. Carrega o estado inicial dos dados e executa o laço principal do menu até o usuário escolher sair.

## 4. Estrutura do projeto

```
crud_mvc_funcional/
    model.py
    view.py
    controller.py
    main.py
    oficinas.json   (gerado automaticamente na execução)
docs/
    wireframe.png
    diagrama_casos_de_uso.png
    diagrama_atividades.png
README.md
```

## 5. Como executar

1. Instale o Python 3 (versão 3.8 ou superior).
2. Clone o repositório e acesse a pasta do projeto:

```

Os dados ficam gravados no arquivo oficinas.json, criado automaticamente na primeira gravação, e são carregados novamente toda vez que o sistema é iniciado.

## 6. Artefatos de modelagem

- Wireframe da interface: docs/wireframe.png (arquivo editável: docs/wireframe.drawio)
- Diagrama de casos de uso (UML, draw.io): docs/diagrama_casos_de_uso.png (arquivo editável: docs/diagrama_casos_de_uso.drawio)
- Diagrama de atividades (UML, draw.io): docs/diagrama_atividades.png (arquivo editável: docs/diagrama_atividades.drawio)
git clone <link-do-repositorio>
cd <nome-do-repositorio>/crud_mvc_funcional
```

3. Execute o sistema pelo arquivo principal:

```
python main.py
```

No Linux ou macOS, utilize python3 main.py.

4. Use o menu numérico para cadastrar, consultar, atualizar, excluir e inscrever participantes. Em qualquer campo de cadastro, inscrição ou atualização, digite "voltar" para cancelar a operação.

Os dados ficam gravados no arquivo oficinas.json, criado automaticamente na primeira gravação, e são carregados novamente toda vez que o sistema é iniciado.

## 6. Artefatos de modelagem

- Wireframe da interface: docs/wireframe.png (arquivo editável: docs/wireframe.drawio)
- Diagrama de casos de uso (UML, draw.io): docs/diagrama_casos_de_uso.png (arquivo editável: docs/diagrama_casos_de_uso.drawio)
- Diagrama de atividades (UML, draw.io): docs/diagrama_atividades.png (arquivo editável: docs/diagrama_atividades.drawio)
=======
# Paralela-Programacao
Repositório destinado à realização e organização da atividade de recuperação da disciplina de Programação I, com o objetivo de demonstrar o aprendizado, a dedicação e o desenvolvimento das habilidades adquiridas ao longo da disciplina.
>>>>>>> 9751a7b506877db19e5738185caa6c8a09244b9f
