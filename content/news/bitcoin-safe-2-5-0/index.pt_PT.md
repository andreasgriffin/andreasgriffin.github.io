---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: a versão Proof-of-Keys"
date: "2026-12-30"
draft: false
description: "Um painel da carteira mais claro, pagamentos mais simples, novas formas de cuidar das suas chaves e uma visão para a autocustódia de Bitcoin em 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Anúncio de lançamento</p>
    <h2 class="display-6 mb-3">Uma visão mais clara do seu Bitcoin. Uma visão mais ambiciosa para a autocustódia.</h2>
    <p class="lead mb-4">O Bitcoin-Safe 2.5.0 torna as tarefas quotidianas da carteira um pouco mais naturais. Aproxima-nos também de um cenário em que pessoas, famílias e empresas podem gerir o seu armazenamento offline com confiança.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Transferir o Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Explorar esta versão</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Uma nova perspetiva sobre a sua carteira</h2><p class="mb-0">Um painel redesenhado e um processo de envio mais simples destacam aquilo de que precisa.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Ferramentas que crescem consigo</h2><p class="mb-0">Plugins gratuitos de autocustódia e ferramentas empresariais pagas apoiam diferentes formas de utilizar Bitcoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">A olhar para 2027</h2><p class="mb-0">Um espaço duradouro para armazenamento offline, desenvolvido em aberto e sustentado pela sua comunidade.</p></div></div></a></div>
</div>

## Uma carteira onde se sente em casa {#dashboard}

O armazenamento offline foi concebido para o longo prazo, mas deve continuar a sentir-se em casa sempre que abre a sua carteira. O painel redesenhado reúne o seu saldo, histórico e endereços de receção numa vista mais clara. As categorias ajudam a contextualizar esses valores: uma meta de poupança familiar e uma reserva empresarial podem ter, cada uma, o seu próprio lugar.

![Painel redesenhado da carteira Bitcoin-Safe, com um gráfico do saldo, categorias, endereços de receção e histórico de transações](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Enviar também ficou mais simples. Escolha as categorias de despesa diretamente no ecrã Enviar e mantenha o painel de entradas recolhido quando pretender um processo de pagamento mais simples. Quando quiser escolher moedas individuais, expanda-o para aceder à seleção detalhada de UTXO. As listas de carteiras, as pesquisas de endereços e os controlos de categorias também estão mais rápidos.

## Os pequenos detalhes fazem a diferença

Uma leitura mais fluida ou uma cópia de segurança mais clara podem não parecer mudanças dramáticas, mas são estes momentos que tornam a autocustódia mais confortável na prática.

- **Melhor leitura de códigos QR:** nos testes, a deteção melhorou de 25% para 46%, enquanto a utilização do CPU diminuiu 44%.
- **Mais opções de hardware:** o [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) e o [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) são agora compatíveis. Também pode verificar o firmware do dispositivo de assinatura e as atualizações disponíveis no respetivo menu.
- **Uma [folha de cópia de segurança em PDF]({{< ref-fallback "library/pdf-export" >}}) redesenhada:** uma folha renovada com informações de que poderá precisar para recuperar uma carteira. Complementa a [exportação para herança]({{< ref-fallback "library/inheritance-export" >}}), que ajuda os herdeiros a compreender as suas carteiras, e o [extrato de saldo]({{< ref-fallback "library/balance-statement" >}}), que fornece uma visão geral do seu saldo em PDF.
- **Uma forma mais fácil de instalar no macOS:** o [Homebrew]({{< ref-fallback "download" >}}#macos) permite instalar o Bitcoin-Safe de forma simples, com um único comando, além das opções de transferência já existentes.

## Uma caixa de ferramentas para a forma como utiliza Bitcoin {#plugins}

Na versão [2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}), apresentámos a base para os plugins. Essa base está a transformar-se numa caixa de ferramentas: mantenha as funcionalidades que lhe são úteis e deixe o Bitcoin-Safe adaptar-se à evolução das suas necessidades.

Para a autocustódia do dia a dia, os plugins gratuitos incluem o [Key Health]({{< ref-fallback "plugins/key-health" >}}), que ajuda a acompanhar a atividade dos dispositivos de assinatura e a testar se um dispositivo consegue assinar, e o [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), que permite a dispositivos de confiança partilhar etiquetas, mensagens e transações para assinatura colaborativa. O [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) oferece outra forma de explorar o histórico das suas moedas.

As empresas e as pessoas com fluxos de trabalho mais complexos também podem optar por plugins pagos. O [Schedule]({{< ref-fallback "plugins/schedule" >}}) ajuda a organizar pagamentos pontuais ou recorrentes; quando chega a data de um pagamento, é o próprio utilizador que o revê, assina e transmite. O [Notifications]({{< ref-fallback "plugins/notifications" >}}) pode enviar alertas selecionados da carteira e da aplicação para canais como o correio eletrónico, calendários, Nostr ou webhooks. Em conjunto, ajudam a integrar Bitcoin na rotina de trabalho, mantendo o controlo nas suas mãos.

## Uma conversa com uma pessoa, quando precisar

A autocustódia pode suscitar perguntas que merecem mais do que abrir outro separador no navegador. Lançámos um serviço de [consultoria]({{< ref-fallback "consulting" >}}) para orientação pessoal, individual, sobre Bitcoin, segurança de carteiras e Bitcoin-Safe — quer esteja a começar, quer esteja a ponderar uma configuração multisig mais avançada.

## O caminho a seguir: 2027 e além {#vision}

A nossa visão é que o Bitcoin-Safe se torne um ponto central para gerir o armazenamento offline: uma ferramenta que uma pessoa consiga compreender, que uma família possa utilizar em conjunto e que uma empresa consiga integrar nos seus próprios processos. Deverá ajudar as pessoas a ver o que têm, a coordenarem-se quando for necessário agir e a cuidar das chaves e cópias de segurança que tornam a autocustódia possível.

Em 2027, queremos continuar a avançar nessa direção, tornando as tarefas quotidianas mais claras, reforçando as ferramentas para a proteção das chaves a longo prazo e para a colaboração, e desenvolvendo fluxos de trabalho práticos para organizações. Queremos também que o Bitcoin-Safe chegue a mais pessoas nas suas próprias línguas. Estas são orientações para o percurso, não promessas de funcionalidades ou datas específicas; a sua experiência e o seu feedback ajudarão a definir o que vem a seguir.

## Desenvolvido em aberto, apoiado em conjunto

O software livre e de código aberto precisa de mais do que boas intenções para perdurar. Precisa de tempo para desenvolvimento, revisão, manutenção, traduções e para o trabalho paciente de ajudar as pessoas. Os plugins pagos e a consultoria fazem parte do nosso esforço para tornar esse trabalho sustentável, mantendo o Bitcoin-Safe e as suas ferramentas essenciais de autocustódia acessíveis.

Há muitas formas de participar: ajudar alguém a começar, [dizer-nos o que poderia ser melhorado](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [comunicar um erro](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [melhorar uma tradução](https://hosted.weblate.org/engage/bitcoin-safe/), ou [apoiar o projeto]({{< ref-fallback "donate" >}}). Cada contribuição ajuda a tornar possível o próximo capítulo.

Obrigado a todos os que testaram, traduziram, contribuíram, fizeram donativos e partilharam o Bitcoin-Safe. Vamos tornar a autocustódia um pouco mais acessível, em conjunto.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Pronto para explorar o Bitcoin-Safe 2.5.0?</h2>
  <p class="mb-3">Experimente o novo painel e descubra as ferramentas que se adequam ao seu percurso de armazenamento offline.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Transferir o Bitcoin-Safe</a>
</div>
