# Café com Briefing

Este fluxo mantém estudantes de economia atualizados sem precisar abrir dez sites por dia. Todo dia de manhã, ele reúne notícias de economia, política e geopolítica, a cotação do dólar, o Ibovespa e as projeções do Boletim Focus do Banco Central, e envia um resumo curto para o Telegram. Os dados vêm de fontes públicas, e o texto é escrito por um modelo de IA a partir apenas desses dados.

O resumo não traz opinião de investimento. Ele serve para acompanhar o que está acontecendo e para ter contexto nas aulas e nas leituras.

## Conteúdo do resumo

- Principais notícias de economia e mercado, com links para a fonte.
- O que mudou na política brasileira em relação ao dia anterior.
- Notícias sobre guerras e geopolítica.
- Expectativas de PIB, IPCA e Selic da pesquisa Focus mais recente.
- Dólar (venda, pelo Banco Central) e Ibovespa.

Se algum dado não estiver disponível, o texto indica "sem dado" em vez de inventar um número.

## Como o fluxo funciona

O gatilho dispara todo dia às 06:30, no horário de Brasília. Quatro fontes rodam em paralelo: a lista de feeds de notícias (que passa pelo leitor RSS e por um filtro das últimas 24 horas), a cotação do dólar, o Focus e o Ibovespa. O nó Merge espera as quatro. Depois disso, um código monta o prompt, o Gemini gera o texto, e outro nó limpa a formatação e divide o resultado em blocos de até 4.000 caracteres, que é o limite do Telegram. Por fim, cada bloco é enviado ao chat.

Os nós, na ordem de execução:

| Nó | Função |
|---|---|
| Schedule Trigger | Dispara o fluxo às 06:30 (America/Sao_Paulo). |
| 2 Code | Lista os feeds RSS a ler. |
| 3 RSS Read | Lê cada feed. Se um falhar, o fluxo continua com os demais. |
| 4 Filtro | Mantém notícias das últimas 24 horas, sem repetição, até 25 itens. |
| 5a Dolar BCB | Cotação de venda do dólar (série 1 do SGS, Banco Central). |
| 5b brapi | Cotação do Ibovespa (`^BVSP`) pela brapi.dev. |
| 6 Focus | Expectativas de PIB, IPCA e Selic (API Olinda, Banco Central). |
| Merge | Junta as quatro fontes. |
| Code in JavaScript | Monta o prompt com notícias, preços e Focus. |
| HTTP Request | Envia o prompt ao Gemini e recebe o texto. |
| Code in JavaScript1 | Limpa a formatação e divide o texto em blocos. |
| Send a text message | Envia cada bloco ao Telegram. |

## Antes de começar

Você vai precisar de:

- Uma instância do n8n, self-hosted ou na nuvem, com o fuso do workflow em `America/Sao_Paulo`.
- Um bot do Telegram, criado pelo @BotFather. Guarde o token e o seu chat ID.
- Uma chave de API do Gemini, criada no Google AI Studio.
- Um token gratuito da brapi.dev, criado no painel da brapi.

O Banco Central e os feeds RSS são públicos e não exigem cadastro.

## Instalação

1. No n8n, importe o arquivo JSON do workflow com a opção *Import from File*.
2. Crie as credenciais. Os tokens devem ficar só nas credenciais, nunca em campos de URL ou de parâmetros.

   | Credencial | Tipo | Configuração |
   |---|---|---|
   | Telegram | Telegram API | Token do bot |
   | Gemini | Header Auth | Name: `x-goog-api-key`. Value: a chave do Gemini. |
   | brapi | Header Auth | Name: `Authorization`. Value: `Bearer ` seguido do token da brapi. |

3. Associe cada credencial ao nó correspondente. O nó *Send a text message* usa a credencial do Telegram, o *HTTP Request* do Gemini usa a do Gemini, e o *5b brapi* usa a da brapi. Se aparecer "Credentials not found", o nó está sem credencial selecionada.
4. No nó *Send a text message*, preencha o campo *Chat ID* com o seu número. Para descobri-lo, envie uma mensagem ao bot e abra `https://api.telegram.org/bot<TOKEN>/getUpdates`. O número aparece em `"chat":{"id":...}`.
5. Confira no Schedule Trigger se o horário está em 06:30.

## Testes antes de ativar

Teste o fluxo antes de publicá-lo, para não receber mensagens com erro:

1. Clique em **Execute workflow**. A mensagem deve chegar ao Telegram.
2. Veja a saída de cada fonte. Os nós 5a, 5b e 6 devem trazer dados, e o nó 4 deve trazer notícias.
3. Veja a saída do nó *Code in JavaScript*. O campo `prompt` deve conter notícias, preços e Focus. Muitos "sem dado" indicam que alguma fonte falhou.
4. Só então ative o workflow.

## Erros comuns

| Mensagem | Causa provável | Solução |
|---|---|---|
| "Credentials not found" | O nó não tem credencial selecionada. | Selecione a credencial no nó. |
| "Token de autenticação não fornecido" (brapi) | O header não chegou, ou a credencial está errada. | Confira o `Authorization` e o prefixo `Bearer `. |
| "Invalid token" ou "Quota exceeded" | Chave incorreta, ou limite de uso atingido por IP. | Confira a chave. Se o limite for por IP, aguarde e tente de novo. |
| "resource not found" no Gemini | O nome do modelo mudou. | Troque o modelo na URL por um que esteja na lista do AI Studio. |
| "Bad request ... data: required oneof" | O prompt chegou vazio ao Gemini. | Confira a saída do nó *Code in JavaScript*. |
| "can't parse entities" no Telegram | O texto contém formatação que o Telegram tenta interpretar. | Deixe o *Parse Mode* vazio e mantenha o código de limpeza do nó *Code in JavaScript1*. |
| Preço aparece como "sem dado" | A fonte está fora do ar ou mudou de formato. | Confira a saída da fonte. O resumo segue sem aquele dado. |
| O resumo não chega às 06:30 | O workflow está inativo, ou o cron está errado. | Confira se o workflow está ativo e se o agendamento é `30 6 * * *`. |

## Limitações

Os preços que aparecem de manhã são do fechamento do dia anterior, porque as bolsas ainda não abriram. O Focus é publicado uma vez por semana, então nos outros dias os números se repetem. As notícias dependem dos feeds, e se um deles sair do ar, o resumo terá menos conteúdo.

## Segurança

Guarde tokens e chaves apenas nas credenciais do n8n. Antes de exportar o fluxo ou compartilhar um print, confira se nenhum token aparece em URLs ou parâmetros. Se um token vazar, revogue-o e gere outro.

## Próximos passos

- Incluir euro e bitcoin, com fontes que não exijam chave.
- Incluir ouro, petróleo e S&P 500.
- Criar um segundo workflow com Error Trigger, que avise no Telegram quando o resumo falhar.
- Ajustar a quantidade de notícias e os feeds conforme o uso.
