## INTEGRANTES:
Barbara Varela, Mariana Santos, Samara J. Gomes, Lídia Sena e Kleber Muniz

## DESCRIÇÃO:
Sistema de Gestão Forense e Necropsia (Django)

Aplicação web desenvolvida em Python e Django para o gerenciamento de procedimentos médico-legais e controle de laudos necroscópicos. O sistema modela o fluxo real de um Instituto Médico Legal (IML) através de três entidades principais:

`Legista`: Cadastro de médicos peritos, contendo informações pessoais, CRM, especialidade e dados de contato.
`Falecido`: Registro das informações de identificação dos falecidos, incluindo nome, CPF, sexo, datas de nascimento e falecimento.
`Autopsia`: Registro dos procedimentos realizados, estabelecendo a relação entre o médico legista responsável e o falecido examinado. Armazena informações como local, datas do procedimento, classificação e causa da morte, horário do óbito e relatório necroscópico.

Para melhorar a organização e facilitar a manutenção do código, os modelos foram modularizados, sendo separados em arquivos específicos (legista_models.py, falecido_models.py e autopsia_models.py), em vez de permanecerem concentrados em um único models.py.

## FUNCIONAMENTO DO SISTEMA

O sistema funciona em três passos básicos:

`Cadastro de Legistas`: Permite registrar os médicos responsáveis pelos procedimentos médico-legais, armazenando seus dados profissionais e informações de contato.
`Cadastro de Falecidos`: Permite registrar as informações de identificação dos falecidos recebidos pelo instituto.
`Registro de Autópsias`: Permite associar um legista a um falecido, registrando os dados do procedimento de autópsia e elaborando o respectivo relatório necroscópico.

Em todas as etapas, o usuário pode realizar operações de cadastro, consulta, edição e exclusão (CRUD), mantendo as informações organizadas e centralizadas. Os relacionamentos entre as entidades também permitem vincular os procedimentos aos respectivos profissionais e falecidos, mantendo a integridade dos registros.