## INTEGRANTES:
Barbara Varela, Mariana Santos, Samara J. Gomes, Lídia Sena e Kleber Muniz

## DESCRIÇÃO:
Sistema de Gestão Forense e Necropsia (Django)

Aplicação web desenvolvida em Python e Django para o gerenciamento de procedimentos médico-legais e controle de laudos necroscópicos. O sistema modela o fluxo real de um Instituto Médico Legal (IML) através de três entidades principais:

`Legista`: Cadastro de médicos peritos com validação de registro profissional (CRM), especialidade e informações de contato.
`Morto`: Registro de identificação dos cadáveres recebidos
`Autópsia`: Entidade associativa que conecta o médico legista ao cadáver examinado, armazenando os dados técnicos do procedimento, data, natureza do óbito, causa médica da morte e observações detalhadas do laudo.

O projeto tem como objetivo aplicar conceitos de modelagem de banco de dados relacional (relacionamentos 1:1 e 1:N), integridade referencial e operações completas de CRUD no ecossistema Django.

## FUNCIONAMENTO DO SISTEMA

O sistema funciona em três passos básicos:

`Cadastro de Legistas`: Registra os médicos responsáveis pelos exames (com CRM, contato e especialidade).
`Cadastro de Corpos (Mortos)`: Registra os dados de quem deu entrada no necrotério.
`Registro de AutópsiaS`: Conecta um Legista a um Morto para gerar o laudo, guardando a data, a causa da morte e as observações do exame.

Em todas essas telas, o usuário pode cadastrar, visualizar, editar e excluir as informações de forma simples, garantindo que nenhum médico seja apagado se já tiver laudos vinculados a ele.