---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: a versão Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Um painel da carteira mais claro, pagamentos mais fáceis, novas maneiras de cuidar das suas chaves e uma visão para a autocustódia de Bitcoin em 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Anúncio de lançamento</p>
    <h2 class="display-6 mb-3">Uma visão mais clara do seu Bitcoin. Uma visão maior para a autocustódia.</h2>
    <p class="lead mb-4">O Bitcoin-Safe 2.5.0 torna as tarefas cotidianas da carteira um pouco mais naturais. Também nos aproxima de um cenário em que pessoas, famílias e empresas possam gerenciar seu armazenamento a frio com confiança.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Baixar o Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Conhecer esta versão</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Uma nova visão da sua carteira</h2><p class="mb-0">Um painel redesenhado e um fluxo de envio mais simples destacam o que você precisa.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Ferramentas que crescem com você</h2><p class="mb-0">Plugins gratuitos de autocustódia e ferramentas empresariais pagas atendem a diferentes maneiras de usar Bitcoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Olhando para 2027</h2><p class="mb-0">Um lar de longo prazo para o armazenamento a frio, desenvolvido abertamente e sustentado pela comunidade.</p></div></div></a></div>
</div>

## Uma carteira que faz você se sentir em casa {#dashboard}

O armazenamento a frio é pensado para o longo prazo, mas você ainda deve se sentir em casa sempre que abrir sua carteira. O painel redesenhado reúne seu saldo, histórico e endereços de recebimento em uma visualização mais clara. As categorias ajudam a contextualizar esses números: uma meta de poupança familiar e uma reserva empresarial podem ter, cada uma, seu próprio espaço na visão geral.

![Painel redesenhado da carteira Bitcoin-Safe mostrando um gráfico de saldo, categorias, endereços de recebimento e histórico de transações](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Enviar também ficou mais simples. Escolha as categorias de gastos diretamente na tela Enviar e mantenha o painel de entradas recolhido quando quiser um fluxo de pagamento mais limpo. Quando quiser escolher moedas individualmente, expanda o painel para fazer uma seleção detalhada de UTXOs. As listas de carteiras, as consultas de endereços e os controles de categorias também estão mais rápidos.

## Pequenos detalhes fazem a diferença

Uma leitura mais fluida ou um backup mais claro talvez não pareçam mudanças impressionantes, mas são esses momentos que tornam a autocustódia mais confortável na prática.

- **Leitura de QR code aprimorada:** nos testes, a detecção aumentou de 25% para 46%, enquanto o uso da CPU caiu 44%.
- **Mais opções de hardware:** [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) e [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) agora são compatíveis. Você também pode verificar o firmware do dispositivo de assinatura e as atualizações disponíveis no menu do dispositivo.
- **Uma [folha de backup em PDF]({{< ref-fallback "library/pdf-export" >}}) redesenhada:** uma folha atualizada com informações que talvez sejam necessárias para recuperar uma carteira. Ela complementa a [exportação para herança]({{< ref-fallback "library/inheritance-export" >}}), que ajuda os herdeiros a entender suas carteiras, e o [extrato de saldo]({{< ref-fallback "library/balance-statement" >}}), que fornece uma visão geral do saldo em PDF.
- **Instalação mais fácil no macOS:** o [Homebrew]({{< ref-fallback "download" >}}#macos) oferece uma instalação simples do Bitcoin-Safe com um único comando, além das opções de download já existentes.

## Uma caixa de ferramentas para o seu jeito de usar Bitcoin {#plugins}

Na versão [2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}), apresentamos a base para os plugins. Essa base está se transformando em uma caixa de ferramentas: mantenha os recursos que ajudam você e deixe o Bitcoin-Safe se adaptar conforme suas necessidades mudam.

Para a autocustódia no dia a dia, os plugins gratuitos incluem [Key Health]({{< ref-fallback "plugins/key-health" >}}), que ajuda a acompanhar a atividade dos dispositivos de assinatura e testar se um dispositivo consegue assinar, e [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), que permite que dispositivos confiáveis compartilhem etiquetas, mensagens e transações para assinatura colaborativa. O [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) oferece outra maneira de explorar o histórico das suas moedas.

Empresas e pessoas com fluxos de trabalho mais complexos também podem escolher plugins pagos. O [Schedule]({{< ref-fallback "plugins/schedule" >}}) ajuda a organizar pagamentos únicos ou recorrentes; quando um pagamento vence, você mesmo o revisa, assina e transmite à rede. O [Notifications]({{< ref-fallback "plugins/notifications" >}}) pode enviar alertas selecionados da carteira e do aplicativo para canais como e-mail, calendários, Nostr ou webhooks. Juntos, eles ajudam a incorporar Bitcoin à rotina de trabalho sem tirar o seu controle.

## Uma conversa com uma pessoa quando você precisar

A autocustódia pode levantar dúvidas que merecem mais do que outra aba do navegador. Lançamos um serviço de [consultoria]({{< ref-fallback "consulting" >}}) com orientação individual sobre Bitcoin, segurança de carteiras e Bitcoin-Safe, seja para quem está começando ou para quem está pensando em uma configuração multisig mais avançada.

## O caminho à frente: 2027 e além {#vision}

Nossa visão é que o Bitcoin-Safe se torne um lugar central para gerenciar o armazenamento a frio: uma ferramenta que uma pessoa consiga entender, que uma família possa usar em conjunto e que uma empresa possa incorporar aos próprios processos. Ele deve ajudar as pessoas a visualizar o que possuem, coordenar ações quando necessário e cuidar das chaves e dos backups que tornam a autocustódia possível.

Em 2027, queremos continuar avançando nessa direção, tornando as tarefas cotidianas mais claras, fortalecendo as ferramentas de cuidado das chaves no longo prazo e de colaboração, e desenvolvendo fluxos de trabalho práticos para organizações. Também queremos que o Bitcoin-Safe alcance mais pessoas em seus próprios idiomas. Essas são direções para a jornada, não promessas de recursos ou datas específicas; sua experiência e seu feedback ajudarão a definir os próximos passos.

## Desenvolvido abertamente, apoiado em conjunto

Para durar, o software livre e de código aberto precisa de mais do que boas intenções. Precisa de tempo para desenvolvimento, revisão, manutenção, traduções e o trabalho paciente de ajudar as pessoas. Os plugins pagos e a consultoria fazem parte do nosso esforço para tornar esse trabalho sustentável, mantendo o Bitcoin-Safe e suas ferramentas essenciais de autocustódia acessíveis.

Há muitas maneiras de participar desse trabalho: ajudar alguém a começar, [contar o que poderia melhorar](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [relatar um bug](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [melhorar uma tradução](https://hosted.weblate.org/engage/bitcoin-safe/) ou [apoiar o projeto]({{< ref-fallback "donate" >}}). Cada contribuição ajuda a tornar possível o próximo capítulo.

Obrigado a todos que testaram, traduziram, contribuíram, doaram e compartilharam o Bitcoin-Safe. Vamos tornar a autocustódia um pouco mais acessível, juntos.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Pronto para conhecer o Bitcoin-Safe 2.5.0?</h2>
  <p class="mb-3">Experimente o novo painel e descubra as ferramentas que combinam com sua jornada de armazenamento a frio.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Baixar o Bitcoin-Safe</a>
</div>
