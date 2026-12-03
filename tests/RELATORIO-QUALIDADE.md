# Relatório de qualidade

## Execução de 3 de dezembro de 2026

As suítes foram executadas no Windows com Node.js 24.23.0, Python 3.14.8, pytest 9.0.2, Chromium do Playwright 1.65.3 e uma instância local descartável de PostgreSQL 16.16. A execução local usou o PostgreSQL nativo porque o serviço Docker estava indisponível. O Compose do README foi validado quanto à configuração.

| Suíte | Aprovados | Falhas | Erros | Evidência |
| --- | ---: | ---: | ---: | --- |
| UI | 4 | 0 | 0 | [JUnit UI](evidencias/ui.xml) |
| API | 8 | 0 | 0 | [JUnit API](evidencias/api.xml) |
| Total | 12 | 0 | 0 | 12 executados, nenhum ignorado |

Os relatórios preservam os resultados produzidos pelo pytest. O nome da estação foi removido.

## Defeitos acompanhados da Entrega 1

| ID | Comportamento registrado na Entrega 1 | Situação nesta entrega |
| --- | --- | --- |
| BUG-01 · CT-18 | A área de configurações fica acessível sem sessão. | Aberto. A inspeção do hook confirmou que `/settings` segue fora da lista de rotas protegidas. |
| BUG-02 · CT-17 | A senha atualizada não autentica no login seguinte. | Aberto. A inspeção confirmou que a ação de configuração grava a senha diretamente, enquanto o login usa bcrypt para compará-la. |

## Análise da cobertura

A automação cobre três fluxos críticos na interface e seis operações HTTP principais. A busca sem resultado, o cadastro duplicado e o login com senha incorreta exercitam comportamentos negativos. Cada teste cria os próprios dados e o Playwright usa as condições de visibilidade e navegação para aguardar a interface.

O CT-15 está coberto na etapa de criação. Edição, exclusão, paginação e alteração de senha ficam fora da suíte atual. A aprovação dos 12 casos se aplica aos comportamentos registrados na [matriz](RASTREABILIDADE.md). CT-17 e CT-18 continuam pendentes de correção e confirmação.
