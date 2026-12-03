# EquipeTerena-TE2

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
