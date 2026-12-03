# Rastreabilidade dos testes funcionais

Os identificadores CT e RF vêm do documento *Entrega 1 — Plano de Testes e Casos de Teste Manuais* da Equipe Terena. Os cenários novos estão vinculados ao requisito funcional correspondente.

| Caso automatizado | Entrega 1 | Verificação |
| --- | --- | --- |
| `test_ui_01_cadastro` | Novo · RF14, RF06 | Cadastro pela tela, redirecionamento e autenticação com a nova conta |
| `test_ui_02_login_e_logout` | CT-13, CT-14, CT-10 · RF06, RF07, RF08, RF12 | Login pela tela, saída e redirecionamento ao acessar a tela de criação sem sessão |
| `test_ui_03_publicacao` | CT-15 (etapa de criação) · RF08, RF14 | Criação e exibição do título, conteúdo e tag na página de detalhes após recarregar |
| `test_ui_04_login_invalido` | Novo · RF06 | Mensagem de erro e permanência na tela de login sem sessão |
| `test_api_01_cadastro` | Novo · RF14 | `POST /register` retorna 303 com corpo vazio e destino `/login`, que retorna 200 com o formulário |
| `test_api_02_login` | CT-13 · RF06 | `POST /login` retorna 302 com corpo vazio e cookie, permitindo abrir `GET /add` |
| `test_api_03_criacao` | CT-15 (etapa de criação) · RF08, RF14 | `POST /add` retorna 302 com corpo vazio e URL da publicação, que exibe título e conteúdo |
| `test_api_04_consulta_publica` | CT-08 · RF04 | `GET /{id}/{slug}` retorna 200 com título, conteúdo e tag |
| `test_api_05_busca` | CT-05, CT-06 · RF03, RF13 | `GET /search?q=...` retorna 200 com o link correspondente ou mensagem de lista vazia |
| `test_api_06_logout` | CT-14, CT-10 · RF07, RF08, RF12 | `POST /logout` retorna 302 com corpo vazio e o acesso seguinte a `/add` retorna 303 para login |
| `test_api_07_login_invalido` | Novo · RF06 | `POST /login` retorna 400 com mensagem e sem emitir cookie |
| `test_api_08_cadastro_duplicado` | Novo · RF14 | `POST /register` retorna 400 com mensagem de duplicidade |
