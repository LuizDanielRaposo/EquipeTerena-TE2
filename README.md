# EquipeTerena-TE2 
  - Luiz Daniel Raposo Nunes de Mello
  - Breno César Figueiredo
  -
  - Vitor Hugo Trovão de Moraes
  
Aplicação CRUD desenvolvida com SvelteKit, Prisma, PostgreSQL, Tailwind CSS e TypeScript, baseada no projeto [ronsen/sveltekit-starter](https://github.com/ronsen/sveltekit-starter). Consulte o arquivo [LICENSE](LICENSE) para os termos de uso e atribuição.

## Executar localmente

```bash
npm install
cp .env.example .env
npx prisma migrate dev --name init
npx prisma generate
npm run dev
```

Para validar os tipos e o projeto:

```bash
npm run check
npm run build
```

Execute `npx prisma generate` antes do build. Crie o diretório `static/images` quando necessário.

## Testes funcionais (Entrega Única)

[![Testes funcionais](https://github.com/LuizDanielRaposo/EquipeTerena-TE2/actions/workflows/testes-funcionais.yml/badge.svg)](https://github.com/LuizDanielRaposo/EquipeTerena-TE2/actions/workflows/testes-funcionais.yml)

UEA · Engenharia de Computação · Tópicos Especiais em Computação II · Equipe Terena

| Artefato | Cobertura |
| --- | --- |
| [Suíte de interface](tests/ui/test_fluxos.py) | 4 testes no Chromium, incluindo cadastro, login e logout, criação de publicação e senha inválida |
| [Suíte de API](tests/api/test_operacoes.py) | 8 testes com pytest e requests. Exercitam as operações HTTP de cadastro, login, criação, consulta, busca e logout, com verificações de status, corpo e erros de validação |
| [Matriz de rastreabilidade](tests/RASTREABILIDADE.md) | Casos manuais e requisitos da Entrega 1 associados a cada teste automatizado |
| Evidência de execução em 03/12/2026 | [JUnit de UI](tests/evidencias/ui.xml) · [JUnit de API](tests/evidencias/api.xml) · **12 testes aprovados** |

### Pré-requisitos

- Node.js 24 LTS com npm.
- Python 3.12 ou superior com pip.
- Docker com Compose v2 e o serviço do Docker em execução.
- Portas locais 4173 (aplicação) e 55432 (PostgreSQL) livres.

### Preparar o ambiente

Execute os comandos na raiz do repositório. O Compose cria um PostgreSQL descartável para a suíte. Cada caso cria dados com identificadores próprios, sem depender de seed ou de testes anteriores.

```sh
npm ci
python -m venv .venv
```

Use `./.venv/Scripts/python.exe` no PowerShell. No Linux ou macOS, substitua esse caminho por `./.venv/bin/python` nos comandos abaixo.

```sh
./.venv/Scripts/python.exe -m pip install -r tests/requirements.txt
./.venv/Scripts/python.exe -m playwright install chromium
docker compose -f compose.test.yml up -d --wait
```

No Linux, se faltarem bibliotecas do navegador, use `./.venv/bin/python -m playwright install --with-deps chromium`.

No terminal que ficará com a aplicação em execução, defina a conexão do banco de testes.

```powershell
$env:DATABASE_URL = 'postgresql://terena:terena_test@127.0.0.1:55432/terena_test?schema=public'
```

Em bash ou zsh, use `export DATABASE_URL='postgresql://terena:terena_test@127.0.0.1:55432/terena_test?schema=public'`.

```sh
npx prisma db push
npx prisma generate
npm run dev -- --host localhost --port 4173 --strictPort
```

### Executar as suítes

Quando o Vite indicar que está pronto em `http://localhost:4173`, abra outro terminal na raiz do projeto.

```sh
./.venv/Scripts/python.exe -m pytest tests/ui --browser chromium --tracing retain-on-failure --output=test-results/traces --junitxml=test-results/ui.xml
./.venv/Scripts/python.exe -m pytest tests/api -p no:playwright --junitxml=test-results/api.xml
```

A suíte de API chama diretamente os mesmos endpoints HTTP que a aplicação usa. As ações de formulário retornam redirecionamentos com corpo vazio ou mensagens de validação em HTML. Os testes também conferem o resultado observável depois de operações como login e criação.

Os relatórios JUnit XML em `test-results/` registram o resultado de cada caso. Se um teste de interface falhar, o Playwright mantém o `trace.zip` correspondente em `test-results/traces/`. Abra o arquivo com `python -m playwright show-trace CAMINHO_DO_TRACE` usando o Python do ambiente virtual.

Ao terminar, pare o Vite com Ctrl+C e execute `docker compose -f compose.test.yml down` para remover o contêiner e os dados descartáveis.

Se o pytest informar que a conexão foi recusada, confira a URL exibida pelo Vite e mantenha o terminal do servidor aberto. Se o Prisma informar que não conseguiu alcançar o banco, confira se o serviço está saudável com `docker compose -f compose.test.yml ps` e se `DATABASE_URL` foi definida no terminal do Prisma e do Vite.

### Extras

- **Pipeline de CI com GitHub Actions.** O [workflow](.github/workflows/testes-funcionais.yml) executa as duas suítes a cada push e pull request. Cada execução disponibiliza os relatórios e o log do Vite no artefato `testes-funcionais`.
- **Relatório de qualidade.** O [relatório](tests/RELATORIO-QUALIDADE.md) consolida os resultados, registra a situação dos defeitos da Entrega 1 e explicita os limites da cobertura.
