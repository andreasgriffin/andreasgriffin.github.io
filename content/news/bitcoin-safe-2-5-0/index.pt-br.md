---
title: "Bitcoin-Safe 2.5.0: a versão Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Um painel de carteira mais claro, pagamentos mais simples, novas formas de cuidar das suas chaves e uma visão para a autocustódia de Bitcoin em 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-0 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Anúncio de lançamento</p>
    <h2 class="display-6 mb-3">Uma visão mais clara do seu Bitcoin. Uma visão mais ampla para a autocustódia.</h2>
    <p class="lead mb-4">O Bitcoin-Safe 2.5.0 torna as tarefas do dia a dia da carteira mais naturais. Também nos aproxima de um lugar onde pessoas, famílias e empresas podem gerenciar sua custódia a frio com confiança.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Baixar Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Conheça a nova versão</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Um novo olhar sobre sua carteira</h2><p class="mb-0">Um painel renovado e um fluxo de envio mais simples colocam em destaque o que você precisa.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Ferramentas que crescem com você</h2><p class="mb-0">Plugins gratuitos de autocustódia e ferramentas pagas para negócios apoiam diferentes formas de usar Bitcoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">De olho em 2027</h2><p class="mb-0">Um lugar duradouro para a custódia a frio, desenvolvido de forma aberta e sustentado pela comunidade.</p></div></div></a></div>
</div>

## Uma carteira onde você se sente em casa {#dashboard}

A custódia a frio é feita para o longo prazo, mas você também deve se sentir à vontade sempre que abrir sua carteira. O painel renovado reúne seu saldo, histórico e endereços de recebimento em uma visualização mais clara. As categorias ajudam a dar contexto a esses números: uma meta de economia da família e uma reserva da empresa podem ter seu próprio lugar na tela.

![O painel renovado da carteira Bitcoin-Safe, mostrando um gráfico de saldo, categorias, endereços de recebimento e histórico de transações](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Enviar também ficou mais simples. Escolha as categorias de gasto diretamente na tela de envio e mantenha o painel de entradas recolhido quando quiser um fluxo de pagamento mais limpo. Quando quiser escolher moedas específicas, expanda-o para selecionar UTXOs em detalhes. As listas de carteiras, buscas de endereços e controles de categorias também estão mais rápidos.

## Os pequenos detalhes fazem diferença

Uma leitura mais fluida ou um backup mais claro podem parecer pequenas melhorias, mas são esses momentos que tornam a autocustódia mais confortável na prática.

- **Melhor leitura de QR:** nos testes, a taxa de detecção passou de 25% para 46%, enquanto o uso de CPU caiu 44%.
- **Mais opções de hardware:** [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) e [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) agora são compatíveis. Você também pode verificar o firmware do assinador e as atualizações disponíveis no menu do dispositivo.
- **Uma [folha de backup em PDF]({{< ref-fallback "library/pdf-export" >}}) renovada:** uma folha reformulada com as informações que você pode precisar ao recuperar uma carteira. Ela complementa a [exportação para herança]({{< ref-fallback "library/inheritance-export" >}}), que ajuda seus herdeiros a entender suas carteiras, e o [extrato de saldo]({{< ref-fallback "library/balance-statement" >}}), que apresenta uma visão do saldo em PDF.
- **Uma forma mais fácil de instalar no macOS:** o [Homebrew]({{< ref-fallback "download" >}}#macos) permite instalar o Bitcoin-Safe sem complicações com um único comando, além das opções de download existentes.

## Uma caixa de ferramentas para a sua forma de usar Bitcoin {#plugins}

Na [versão 2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}), lançamos as bases para os plugins. Essa base está se tornando uma caixa de ferramentas: mantenha os recursos que ajudam você e deixe o Bitcoin-Safe se adaptar conforme suas necessidades mudam.

Para a autocustódia no dia a dia, os plugins gratuitos incluem o [Key Health]({{< ref-fallback "plugins/key-health" >}}), que ajuda a acompanhar a atividade dos assinadores e testar se um dispositivo consegue assinar, e o [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), que ajuda dispositivos confiáveis a compartilhar rótulos, mensagens e transações para assinatura colaborativa. O [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) oferece outra forma de explorar o histórico das suas moedas.

Empresas e pessoas com fluxos de trabalho mais complexos também podem escolher plugins pagos. O [Schedule]({{< ref-fallback "plugins/schedule" >}}) ajuda a organizar pagamentos únicos ou recorrentes; quando chega a hora de pagar, você mesmo revisa, assina e transmite a transação. O [Notifications]({{< ref-fallback "plugins/notifications" >}}) pode enviar alertas selecionados da carteira e do aplicativo para canais como e-mail, calendários, Nostr ou webhooks. Juntos, eles ajudam a integrar o Bitcoin à rotina de trabalho, mantendo você no controle.

## Uma conversa humana quando você precisar

A autocustódia pode trazer dúvidas que merecem mais do que outra aba no navegador. Apresentamos a [consultoria]({{< ref-fallback "consulting" >}}), com orientação individual sobre Bitcoin, segurança de carteiras e Bitcoin-Safe, tanto para quem está começando quanto para quem está planejando uma configuração multisig mais avançada.

## O caminho à frente: 2027 e além {#vision}

Nossa visão é que o Bitcoin-Safe se torne um lugar central para gerenciar a custódia a frio: uma ferramenta que uma pessoa possa entender, uma família possa usar em conjunto e uma empresa possa integrar aos seus processos. Ela deve ajudar as pessoas a ver o que têm, se coordenar quando precisarem agir e cuidar das chaves e dos backups que tornam a autocustódia possível.

Em 2027, queremos continuar avançando nessa direção, tornando as tarefas cotidianas mais claras, fortalecendo as ferramentas de cuidado com as chaves e colaboração no longo prazo e desenvolvendo fluxos de trabalho práticos para organizações. Também queremos que o Bitcoin-Safe chegue a mais pessoas em seus próprios idiomas. Esses são caminhos para a jornada, sem promessas de recursos ou datas específicos; suas experiências e sugestões ajudarão a definir os próximos passos.

## Desenvolvido de forma aberta, sustentado em conjunto

Software livre e de código aberto precisa de mais do que boas intenções para durar. É preciso dedicar tempo ao desenvolvimento, à revisão, à manutenção, às traduções e ao trabalho paciente de ajudar as pessoas. Os plugins pagos e a consultoria fazem parte do nosso esforço para tornar esse trabalho sustentável, mantendo o Bitcoin-Safe e suas principais ferramentas de autocustódia acessíveis.

Há muitas formas de participar: conte o que podemos melhorar, relate um problema, ajude alguém a começar, [melhore uma tradução](https://hosted.weblate.org/engage/bitcoin-safe/) ou [apoie o projeto]({{< ref-fallback "donate" >}}). Cada contribuição ajuda a tornar possível o próximo capítulo.

Agradecemos a todas as pessoas que testaram, traduziram, contribuíram, fizeram doações e compartilharam o Bitcoin-Safe. Vamos tornar a autocustódia um pouco mais acessível, juntos.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Pronto para conhecer o Bitcoin-Safe 2.5.0?</h2>
  <p class="mb-3">Experimente o novo painel e descubra as ferramentas que combinam com sua jornada de custódia a frio.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Baixar Bitcoin-Safe</a>
</div>
