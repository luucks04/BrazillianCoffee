# Brazillian Coffee

Site de apresentação de um café brasileiro em Portugal. Esta pasta contém a continuação recuperada do projeto, incluindo a logo e as imagens criadas na sessão anterior.

## Abrir

Abre `index.html` diretamente no navegador ou, com Node.js instalado, executa:

```powershell
node build.cjs
node preview.cjs
```

Depois visita http://127.0.0.1:4175. Para escolher outra porta: `$env:PORT = '4176'` antes de iniciar o servidor.

O servidor apresenta apenas a pasta `dist`. Depois de alterar conteúdo, volta a executar `node build.cjs` e atualiza o navegador.

## Conteúdo

- `menu.cjs`: produtos, categorias, textos e imagens da ementa. Acrescenta produtos neste ficheiro.
- `business.cjs`: cidade, morada, telefone, Instagram e horários. Estes dados aguardam confirmação.
- `generate.cjs`: estrutura e textos das quatro páginas. Os HTML são gerados a partir deste ficheiro.
- `styles.css`: identidade visual e adaptação a diferentes tamanhos de ecrã.
- `app.js`: pesquisa, filtros, detalhes de produtos e navegação móvel.
- `branding/logo.png`: primeira proposta de logo.
- `assets/`: imagens de apresentação dos sete produtos.
- `.openai/hosting.json`: identidade do projeto Sites já registado. Preservar o `project_id`.

## Estado

As páginas Início, Ementa, O Café e Visita estão implementadas. A ementa permite filtrar por categoria, pesquisar sem distinguir acentos e abrir os detalhes de cada produto.

As imagens são ilustrativas. Preços, composição, alergénios, contactos, localização e horários devem ser confirmados antes de serem acrescentados. Não existe funcionalidade de encomenda ou pagamento.

Atualização visual de 18/11/2026: abertura em verde profundo, destaque circular para o hambúrguer, atalhos por categoria, novos cartões de produtos e tratamento consistente das páginas interiores. A ementa aceita links diretos como `ementa.html#burgers` e `ementa.html#kebabs`.

Compilação, sintaxe JavaScript, atalhos das categorias, codificação UTF-8 e referências locais verificados. A revisão visual e das interações no navegador continua pendente devido a uma falha na ligação de controlo do Chrome.

As fontes Google são opcionais: o desenho usa as fontes de sistema disponíveis quando não há ligação à Internet.
