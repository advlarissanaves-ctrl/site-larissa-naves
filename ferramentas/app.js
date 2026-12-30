(() => {
  const WHATSAPP_BASE = 'https://wa.me/5591986359017?text=';

  const WA_MESSAGES = {
    inicio: 'Olá, Dra. Larissa! Acessei o portal de ferramentas informativas e gostaria de orientações.',
    pensao: 'Olá, Dra. Larissa! Usei a Calculadora de Custo dos Filhos e Pensão no seu portal e gostaria de orientações sobre o meu caso.',
    regime: 'Olá, Dra. Larissa! Fiz a simulação de Regime de Bens e Pacto Antenupcial no seu portal e gostaria de orientações.',
    inventario: 'Olá, Dra. Larissa! Usei o Simulador de Inventário e Prazo no seu portal e gostaria de orientações.',
    violencia: 'Olá, Dra. Larissa! Fiz a autoavaliação no Termômetro de Violência Patrimonial e preciso de orientação confidencial.',
    checklist: 'Olá, Dra. Larissa! Gerei meu Checklist de Documentos no seu portal e gostaria de orientações sobre os próximos passos.',
    reajuste: 'Olá, Dra. Larissa! Usei a Calculadora de Reajuste da Pensão pelo Salário Mínimo no seu portal e gostaria de orientações.'
  };

  function formatBRL(value) {
    return Number(value || 0).toLocaleString('pt-BR', {
      style: 'currency',
      currency: 'BRL'
    });
  }

  // Aviso obrigatório em todo resultado (pedido da Lary, 15/12/2026). Não remover.
  const AVISO = '<p class="aviso-info"><strong>Resultado informativo, que não dispensa a consulta jurídica.</strong> ' +
    'Ele se baseia só nas respostas e nos valores informados, pode não refletir todas as regras do seu caso e não é parecer, ' +
    'orientação jurídica nem garantia de resultado. Antes de decidir, pagar, cobrar ou assinar, consulte uma advogada ou um advogado.</p>';

  function mostrar(box, html) {
    box.innerHTML = html + AVISO;
    box.classList.remove('hidden');
  }

  function pedirDados(box, texto) {
    mostrar(box, `<span class="badge-status badge-warn">FALTAM DADOS PARA O CÁLCULO</span><p>${texto}</p>`);
  }

  const arred = (v) => Math.round((v + Number.EPSILON) * 100) / 100;

  // Mudou alguma resposta: o resultado antigo some, para não ficar na tela nem no PDF com dados diferentes.
  document.querySelectorAll('.view').forEach(v => v.addEventListener('input', () => {
    v.querySelector('.result-box')?.classList.add('hidden');
  }));

  // Navegação SPA por hash
  const views = document.querySelectorAll('.view');
  const navPills = document.querySelectorAll('.nav-pill');
  const ctaLink = document.getElementById('cta-whatsapp-link');

  function openView(targetId, updateHash = true) {
    const valid = ['inicio', 'pensao', 'regime', 'inventario', 'violencia', 'checklist', 'reajuste'];
    const viewName = valid.includes(targetId) ? targetId : 'inicio';

    // O teste de violência patrimonial só abre na página própria, que não tem rastreadores (15/12/2026).
    if (viewName === 'violencia' && !location.pathname.includes('teste-violencia-patrimonial')) {
      location.href = 'teste-violencia-patrimonial.html';
      return;
    }

    views.forEach(v => v.classList.toggle('active', v.id === `view-${viewName}`));
    navPills.forEach(p => p.classList.toggle('active', p.dataset.target === viewName));

    if (ctaLink) {
      ctaLink.href = WHATSAPP_BASE + encodeURIComponent(WA_MESSAGES[viewName] || WA_MESSAGES.inicio);
    }

    if (updateHash) {
      history.replaceState(null, '', `#${viewName}`);
    }
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  navPills.forEach(pill => {
    pill.addEventListener('click', () => openView(pill.dataset.target));
  });

  document.querySelectorAll('[data-open]').forEach(card => {
    card.addEventListener('click', () => openView(card.dataset.open));
  });

  document.querySelectorAll('[data-nav]').forEach(link => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      openView(link.dataset.nav);
    });
  });

  const initialHash = window.location.hash.replace('#', '');
  if (initialHash) openView(initialHash, false);

  window.addEventListener('hashchange', () => {
    const h = window.location.hash.replace('#', '');
    openView(h || 'inicio', false);
  });

  window.addEventListener('DOMContentLoaded', () => {
    const h = window.location.hash.replace('#', '');
    if (h) openView(h, false);
  });

  // =========================================================
  // 1. CALCULADORA DE CUSTO DOS FILHOS E ESTIMATIVA DE PENSÃO
  // =========================================================
  document.getElementById('btn-calc-pensao')?.addEventListener('click', () => {
    const inputs = document.querySelectorAll('.expense-input');
    let totalGastos = 0;
    const itens = [];

    inputs.forEach(inp => {
      const val = Math.max(0, parseFloat(inp.value) || 0);
      totalGastos += val;
      if (val > 0) itens.push({ label: inp.dataset.label, val });
    });

    const rendaGuardiao = Math.max(0, parseFloat(document.getElementById('renda-guardiao').value) || 0);
    const rendaAlimentante = Math.max(0, parseFloat(document.getElementById('renda-alimentante').value) || 0);
    const qtdFilhos = Math.max(1, parseInt(document.getElementById('qtd-filhos').value, 10) || 1);

    const box = document.getElementById('resultado-pensao');
    if (totalGastos <= 0) return pedirDados(box, 'Informe pelo menos uma despesa mensal da criança ou do adolescente.');
    if (document.getElementById('renda-guardiao').value === '' || rendaAlimentante <= 0) {
      return pedirDados(box, 'Informe a renda dos dois. Se quem guarda a criança não tem renda, digite 0. Sem a renda de quem vai pagar, não dá para calcular a proporção.');
    }

    const propAlimentante = rendaAlimentante / (rendaGuardiao + rendaAlimentante);
    const contribuicaoProporcional = arred(totalGastos * propAlimentante);
    const percentualRenda = (contribuicaoProporcional / rendaAlimentante) * 100;
    const umaCasa = (v) => v.toLocaleString('pt-BR', { minimumFractionDigits: 1, maximumFractionDigits: 1 });

    mostrar(box, `
      <span class="badge-status badge-warn">CONTA EDUCATIVA: NÃO É O VALOR DA PENSÃO</span>
      <h3>Resumo do Custo e Proporcionalidade (${qtdFilhos} ${qtdFilhos === 1 ? 'filho' : 'filhos'})</h3>
      <div class="kpi-grid">
        <div class="kpi">
          <span class="kpi-label">Custo mensal total informado</span>
          <span class="kpi-value">${formatBRL(totalGastos)}</span>
        </div>
        <div class="kpi">
          <span class="kpi-label">Parte de quem paga, na proporção das rendas (${umaCasa(propAlimentante * 100)}%)</span>
          <span class="kpi-value">${formatBRL(contribuicaoProporcional)}</span>
        </div>
        <div class="kpi">
          <span class="kpi-label">Quanto isso representa da renda de quem paga</span>
          <span class="kpi-value">${umaCasa(percentualRenda)}%</span>
        </div>
      </div>
      ${contribuicaoProporcional > rendaAlimentante ? '<p><strong>Atenção:</strong> a conta passou da renda de quem paga. Confira os valores: a pensão também é limitada pelo que a pessoa pode pagar.</p>' : ''}
      <p>
        <strong>O que esta conta faz:</strong> soma as despesas informadas e divide o total na proporção das duas rendas.
        É um exercício para organizar os números, e o valor que o juiz fixa <strong>pode ser bem diferente, para mais ou para menos</strong>.
      </p>
      <p>
        <strong>Como a Justiça analisa:</strong> a lei não traz percentual fixo. A pensão é fixada na proporção das
        <strong>necessidades de quem recebe e dos recursos de quem paga</strong> (art. 1.694, § 1º, do Código Civil),
        conforme as provas de cada caso. Os cuidados diários com a criança também podem ser considerados.
      </p>
      <ul class="result-list">
        ${itens.map(i => `<li><strong>${i.label}:</strong> ${formatBRL(i.val)}</li>`).join('')}
      </ul>
    `);
  });

  // =========================================================
  // 2. SIMULADOR DE REGIME DE BENS E PACTO ANTENUPCIAL
  // =========================================================
  document.getElementById('form-regime')?.addEventListener('submit', (e) => {
    e.preventDefault();
    const data = new FormData(e.target);
    const temBens = data.get('r1') === 'sim';
    const temEmpresa = data.get('r2') === 'sim';
    const temFilhosAnt = data.get('r3') === 'sim';
    const riscoDivida = data.get('r4') === 'sim';
    const querDividir = data.get('r5') === 'sim';
    const uniao = data.get('r6') === 'uniao';
    const mais70 = data.get('r7') === 'sim';
    const suspensiva = data.get('r8') === 'sim';

    // Conferido no Planalto em 15/12/2026: Código Civil, arts. 1.523, 1.639 a 1.641, 1.643, 1.644, 1.653, 1.657, 1.659, 1.660, 1.687, 1.723, 1.725, 1.829 e 1.845.
    let titulo = 'Comunhão Parcial de Bens';
    let badge = 'REGIME QUE VALE QUANDO NÃO HÁ ESCOLHA';
    let resumo = 'Em regra, o que for comprado durante a relação pertence aos dois. Ficam de fora, entre outros, os bens que cada um já tinha e os recebidos por herança ou doação (arts. 1.659 e 1.660 do Código Civil).';
    const pontos = [];

    if (mais70 || (suspensiva && !uniao)) {
      titulo = 'Separação Obrigatória de Bens';
      badge = 'ATENÇÃO: A LEI PODE IMPOR O REGIME';
      resumo = 'Pelas respostas, pode se aplicar a separação obrigatória de bens, prevista no art. 1.641 do Código Civil. Antes de escolher outro regime, é preciso tratar da situação que gera essa regra, como explicado abaixo.';
    } else if (!querDividir) {
      titulo = 'Separação Convencional (Total) de Bens';
      badge = 'REGIME COM PATRIMÔNIOS SEPARADOS';
      resumo = 'Cada um continua dono e administrador do que já tem e do que adquirir em seu nome (art. 1.687 do Código Civil). Em contrapartida, o que um comprar sozinho, em regra, não será dividido com o outro.';
    } else if (temEmpresa || riscoDivida) {
      titulo = 'Comunhão Parcial ou Separação Convencional';
      badge = 'DOIS CAMINHOS PARA COMPARAR';
      resumo = 'Vocês querem dividir o que for adquirido, o que combina com a Comunhão Parcial. Mas há empresa ou risco de dívidas, e a Separação Convencional pode reduzir essa exposição, com a desvantagem de não dividir automaticamente os bens. A escolha depende da análise do caso.';
    } else if (temBens || temFilhosAnt) {
      titulo = 'Comunhão Parcial, com atenção ao que já existe';
      badge = 'ATENÇÃO A BENS E HERDEIROS';
      resumo = 'A Comunhão Parcial separa, em regra, o que veio antes. Porém, os rendimentos desses bens durante a relação (como aluguéis) e as benfeitorias feitas neles entram na comunhão (art. 1.660, IV e V, do Código Civil). Um pacto ou contrato bem redigido pode tratar desses pontos.';
    }

    if (mais70) {
      pontos.push('Para pessoa com mais de 70 anos, o Código Civil prevê a separação obrigatória (art. 1.641, II), mas o STF decidiu que o casal pode afastá-la por vontade expressa em <strong>escritura pública</strong>, no casamento e na união estável (Tema 1.236).');
    }
    if (suspensiva && !uniao) {
      pontos.push('Divórcio sem partilha decidida, ou viuvez com filhos do falecido e sem inventário e partilha, são causas suspensivas do casamento (art. 1.523). Quem casa assim fica na separação obrigatória (art. 1.641, I), salvo se o juiz afastar a restrição por não haver prejuízo.');
    }
    if (suspensiva && uniao) {
      pontos.push('Partilha ou inventário pendente de relação anterior pode gerar discussão sobre o regime e misturar patrimônios. Esse ponto precisa de análise antes do contrato de união estável.');
    }
    if (!uniao) {
      pontos.push('No casamento, escolher regime diferente da Comunhão Parcial exige <strong>pacto antenupcial por escritura pública</strong>, feito antes do casamento (arts. 1.640, parágrafo único, e 1.653). Para valer perante terceiros, ele precisa ser registrado no Registro de Imóveis (art. 1.657).');
    } else {
      pontos.push('Na união estável, sem contrato escrito entre os companheiros, aplica-se, no que couber, a <strong>Comunhão Parcial de Bens</strong> (art. 1.725 do Código Civil). Morar junto não é, sozinho, o que define a união estável: a lei exige convivência pública, contínua e duradoura, com objetivo de constituir família (art. 1.723).');
    }
    if (temEmpresa || riscoDivida) {
      pontos.push('A Separação Convencional pode reduzir o risco de dívidas de um atingirem os bens do outro, mas <strong>não é proteção absoluta</strong>. As dívidas feitas para as despesas da casa, por exemplo, obrigam os dois (arts. 1.643 e 1.644).');
    }
    if (temFilhosAnt) {
      pontos.push('Havendo filhos de outro relacionamento, o regime de bens influencia a divisão da herança (art. 1.829).');
    }
    pontos.push('Regime de bens não é o mesmo que herança. Mesmo na Separação Convencional, o cônjuge é herdeiro necessário (art. 1.845) e, em regra, herda junto com os filhos.' + (uniao ? ' Para quem vive em união estável, os direitos na herança têm pontos discutidos na Justiça e precisam de análise própria.' : ''));
    pontos.push('A lei prevê ainda a Comunhão Universal e a Participação Final nos Aquestos, que este simulador não avalia.');

    mostrar(document.getElementById('resultado-regime'), `
      <span class="badge-status badge-warn">${badge}</span>
      <h3>Ponto de partida para a consulta: ${titulo}</h3>
      <p>${resumo}</p>
      <ul class="result-list">
        ${pontos.map(p => `<li>${p}</li>`).join('')}
      </ul>
    `);
  });

  // =========================================================
  // 3. SIMULADOR DE INVENTÁRIO E PRAZO LEGAL
  // =========================================================
  document.getElementById('form-inventario')?.addEventListener('submit', (e) => {
    e.preventDefault();
    const dataObitoStr = document.getElementById('inv-data').value;
    const acordo = document.getElementById('inv-acordo').value === 'sim';
    const menores = document.getElementById('inv-menores').value === 'sim';
    const testamento = document.getElementById('inv-testamento').value === 'sim';
    const valor = Math.max(0, parseFloat(document.getElementById('inv-valor').value) || 0);

    const obito = new Date(`${dataObitoStr}T00:00:00`);
    const hoje = new Date();
    const hojeZero = new Date(hoje.getFullYear(), hoje.getMonth(), hoje.getDate());
    const DIA = 1000 * 60 * 60 * 24;
    const diffDias = Math.round((hojeZero - obito) / DIA);
    const box = document.getElementById('resultado-inventario');
    if (Number.isNaN(obito.getTime()) || diffDias < 0) {
      return pedirDados(box, 'A data do falecimento está em branco ou no futuro. Confira a data na certidão de óbito.');
    }

    // Art. 611 do CPC: 2 meses da abertura da sucessão (data do óbito).
    // Art. 132, § 3º, do Código Civil: o prazo em meses vence no dia de igual número ou, se ele não existir, no dia
    // seguinte (óbito em 31/12 vence em 1º/03). Não somamos prorrogação por feriado ou fim de semana, por cautela.
    let limite = new Date(obito.getFullYear(), obito.getMonth() + 2, obito.getDate());
    if (limite.getDate() !== obito.getDate()) limite = new Date(limite.getFullYear(), limite.getMonth(), 1);
    const prazoRestante = Math.round((limite - hojeZero) / DIA);
    const limiteTxt = limite.toLocaleDateString('pt-BR');
    const limite60Txt = new Date(obito.getFullYear(), obito.getMonth(), obito.getDate() + 60).toLocaleDateString('pt-BR');
    const regraAntiga = obito < new Date(2016, 2, 18); // vigência do CPC/2015

    let prazoHtml = '';
    if (regraAntiga) {
      prazoHtml = '<span class="badge-status badge-high">FALECIMENTO ANTERIOR AO CPC ATUAL: PRAZO A CONFERIR COM ADVOGADA</span>';
    } else if (prazoRestante >= 0) {
      prazoHtml = `<span class="badge-status badge-ok">PRAZO DO CPC ATÉ ${limiteTxt} — ${prazoRestante === 0 ? 'ÚLTIMO DIA' : `RESTA${prazoRestante === 1 ? '' : 'M'} ${prazoRestante} DIA${prazoRestante === 1 ? '' : 'S'}`}</span>`;
    } else {
      prazoHtml = `<span class="badge-status badge-high">PRAZO DE 2 MESES VENCIDO EM ${limiteTxt}, HÁ ${Math.abs(prazoRestante)} DIA${Math.abs(prazoRestante) === 1 ? '' : 'S'} (VERIFIQUE A MULTA DO SEU ESTADO)</span>`;
    }

    let via = 'Inventário Extrajudicial (em Cartório)';
    let viaDesc = 'Quando todos os herdeiros são maiores, capazes e estão de acordo, o inventário pode ser feito em Cartório, com a assistência obrigatória de advogada ou advogado (art. 610, §§ 1º e 2º, do CPC). Costuma ser mais rápido.';
    if (!acordo) {
      via = 'Inventário Judicial';
      viaDesc = 'Como há divergência entre os herdeiros, o inventário precisa tramitar na Justiça. Se houver acordo depois, a via pode ser reavaliada.';
    } else if (testamento) {
      via = 'Cartório possível, após autorização do juiz';
      viaDesc = 'Se houver testamento, o inventário pode ser feito em Cartório se todos estiverem de acordo e representados por advogado, depois que o juiz autorizar, em sentença definitiva, na ação de abertura e cumprimento do testamento (Resolução CNJ 35/2007, art. 12-B, incluído pela Resolução 571/2024).'
        + (menores ? ' Havendo herdeiro menor ou incapaz, valem também as exigências do art. 12-A (parte paga em fração de cada bem e concordância do Ministério Público).' : '');
    } else if (menores) {
      via = 'Cartório possível, com manifestação do Ministério Público';
      viaDesc = 'Desde 2024, o inventário com herdeiro menor ou incapaz pode ser feito em Cartório, se a parte dele for paga em fração de cada bem e o Ministério Público concordar (Resolução CNJ 35/2007, art. 12-A, incluído pela Resolução 571/2024). Se houver impugnação, o caso vai ao juiz.';
    }

    mostrar(box, `
      ${prazoHtml}
      <h3>Via provável: ${via}</h3>
      <p>${viaDesc}</p>
      <div class="kpi-grid">
        ${valor > 0 ? `<div class="kpi">
          <span class="kpi-label">Patrimônio informado (não altera o prazo nem a via)</span>
          <span class="kpi-value">${formatBRL(valor)}</span>
        </div>` : ''}
        <div class="kpi">
          <span class="kpi-label">Dias desde o falecimento</span>
          <span class="kpi-value">${diffDias} ${diffDias === 1 ? 'dia' : 'dias'}</span>
        </div>
      </div>
      <ul class="result-list">
        <li><strong>Prazo legal (art. 611 do CPC):</strong> o inventário deve ser instaurado em até 2 (dois) meses a contar do falecimento. O CPC não prevê multa: a multa pelo atraso, quando existe, está na lei do ITCMD de cada estado.</li>
        <li><strong>Cuidado com o prazo do estado:</strong> ele pode ser contado de outro jeito. Em São Paulo, por exemplo, a regra do imposto fala em 60 dias, que podem acabar antes dos 2 meses${regraAntiga ? '' : ` (neste caso, 60 dias vão até ${limite60Txt})`}. Na dúvida, não deixe para os últimos dias. Esta conta não considera feriados, fins de semana nem recesso.</li>
        <li><strong>Custos envolvidos:</strong> Imposto estadual (ITCMD), taxas de cartório ou custas judiciais, certidões atualizadas e honorários advocatícios. A alíquota do ITCMD e a multa por atraso variam de estado para estado e mudam com frequência: a regra vigente precisa ser conferida no seu caso.</li>
        <li><strong>O que pode mudar a via:</strong> testamento descoberto depois, herdeiro que ainda vai nascer, união estável não reconhecida, bens no exterior ou herdeiro não localizado, por exemplo.</li>
        <li><strong>Dica prática:</strong> Mesmo sem todo o dinheiro do imposto hoje, é possível dar início ao inventário dentro do prazo. No Cartório, a escritura não depende mais do pagamento prévio do ITCMD (Resolução CNJ 35/2007, art. 15, com redação da Resolução 695/2026), mas o imposto continua devido conforme a lei do estado.</li>
      </ul>
    `);
  });

  // =========================================================
  // 4. TERMÔMETRO DE VIOLÊNCIA PATRIMONIAL
  // =========================================================
  document.getElementById('form-violencia')?.addEventListener('submit', (e) => {
    e.preventDefault();
    const marcados = document.querySelectorAll('#form-violencia input[name="vp"]:checked').length;

    let badge = '<span class="badge-status badge-warn">NENHUM SINAL MARCADO</span>';
    let titulo = 'Nenhum item da lista foi marcado';
    let texto = 'Isso não quer dizer que não exista violência: a lista é curta e não cobre todas as situações. Se algo incomoda ou assusta você, procure ajuda. Manter independência financeira, cópia de documentos e transparência patrimonial é sempre recomendado.';

    if (marcados >= 1 && marcados <= 2) {
      badge = '<span class="badge-status badge-high">SINAL DE ALERTA (' + marcados + (marcados === 1 ? ' item marcado' : ' itens marcados') + ')</span>';
      titulo = 'Atenção: um único item já pode ser grave';
      texto = 'A quantidade de itens não mede a gravidade. Dependendo do que aconteceu, uma única conduta, como reter dinheiro ou documentos, pode configurar violência patrimonial (Lei Maria da Penha, art. 7º, IV). Busque orientação.';
    } else if (marcados >= 3) {
      badge = '<span class="badge-status badge-high">SINAL DE ALERTA REFORÇADO (' + marcados + ' itens marcados)</span>';
      titulo = 'Vários sinais que podem indicar violência patrimonial';
      texto = 'Reter salário, destruir documentos, fazer dívidas no seu nome ou ocultar bens comuns pode configurar violência patrimonial, uma forma de violência doméstica e familiar prevista na Lei Maria da Penha (art. 7º, IV), mesmo sem agressão física. Só a análise do caso confirma se houve violência e quais medidas cabem.';
    }

    mostrar(document.getElementById('resultado-violencia'), `
      ${badge}
      <h3>${titulo}</h3>
      <p>${texto}</p>
      <ul class="result-list">
        <li><strong>O que a lei protege:</strong> É possível pedir ao juiz, com urgência, a restituição de bens, a proibição temporária de vender ou alugar bens comuns, a suspensão de procurações, entre outras medidas (Lei Maria da Penha, art. 24), além de alimentos provisionais ou provisórios (art. 22, V). Quem decide é o juiz, conforme o caso.</li>
        <li><strong>Como se resguardar hoje:</strong> Se for seguro para você, guarde fotos/prints de extratos, contratos, matrículas de imóveis e boletins de ocorrência se houver retenção de documentos.</li>
        <li><strong>Canais de emergência:</strong> Ligue <strong>180</strong> (Central da Mulher) ou <strong>190</strong> em caso de risco imediato.</li>
      </ul>
    `);
  });

  // =========================================================
  // 5. GERADOR DE CHECKLIST PERSONALIZADO DE DOCUMENTOS
  // =========================================================
  document.getElementById('form-checklist')?.addEventListener('submit', (e) => {
    e.preventDefault();
    const tipo = document.getElementById('chk-tipo').value;
    const filhos = document.getElementById('chk-filhos').checked;
    const imoveis = document.getElementById('chk-imoveis').checked;
    const empresa = document.getElementById('chk-empresa').checked;
    const urgencia = document.getElementById('chk-urgencia').checked;

    const titulos = {
      divorcio: 'Divórcio (Consensual ou Litigioso)',
      pensao: 'Pensão Alimentícia (Fixação ou Revisão)',
      guarda: 'Guarda e Convivência dos Filhos',
      uniao: 'Reconhecimento ou Dissolução de União Estável',
      inventario: 'Inventário e Partilha de Herança'
    };

    const pessoais = [
      'RG e CPF (ou CNH) de quem está requerendo',
      'Comprovante de residência atualizado (últimos 90 dias)',
      tipo === 'divorcio' ? 'Certidão de Casamento atualizada (emitida há no máximo 90 dias)' : null,
      tipo === 'uniao' ? 'Provas da convivência pública (fotos, contas no mesmo endereço, plano de saúde conjunto, escritura se houver)' : null,
      tipo === 'inventario' ? 'Certidão de Óbito, RG/CPF do falecido e certidão negativa de testamento (CENSEC)' : null,
      tipo === 'inventario' ? 'RG, CPF e certidões de nascimento/casamento de todos os herdeiros' : null
    ].filter(Boolean);

    const filhosDocs = filhos ? [
      'Certidão de nascimento ou RG/CPF de cada filho',
      'Planilha ou recibos dos gastos mensais dos filhos (escola, plano de saúde, farmácia, alimentação, transporte)',
      'Comprovantes de matrícula escolar e histórico médico/terapias (se aplicável)'
    ] : [];

    const patrimonioDocs = [];
    if (imoveis) {
      patrimonioDocs.push(
        'Matrícula atualizada dos imóveis (emitida pelo Cartório de Registro de Imóveis)',
        'Contratos de financiamento, compra e venda ou IPTU recente',
        'CRLV dos veículos e extrato de saldo de financiamento/consórcio'
      );
    }
    if (empresa) {
      patrimonioDocs.push(
        'Contrato Social e última alteração contratual (ou certificado MEI)',
        'Balanço patrimonial, faturamento recente e declarações fiscais da empresa (no MEI, a declaração anual)'
      );
    }
    if (tipo === 'pensao' || tipo === 'divorcio' || tipo === 'uniao') {
      patrimonioDocs.push(
        'Comprovantes de renda do requerente e indícios de renda/padrão de vida da outra parte (contracheques, IRPF, extratos, redes sociais)'
      );
    }

    const urgenciaDocs = urgencia ? [
      'Prints de conversas, ameaças ou recusas financeiras com data visível',
      'Boletim de Ocorrência (se houver violência física, psicológica ou patrimonial)',
      'Relação de contas bancárias conjuntas ou bens com risco de venda imediata'
    ] : [];

    let n = 1;
    mostrar(document.getElementById('resultado-checklist'), `
      <span class="badge-status badge-ok">CHECKLIST GERADO PARA IMPRESSÃO / PDF</span>
      <h3>Documentos para: ${titulos[tipo]}</h3>
      <p>Organize o que já tiver em mãos (não precisa ter 100% para fazer a primeira orientação jurídica). A lista traz os documentos mais pedidos: o cartório, o juiz ou a advogada podem pedir outros.</p>

      <h4 style="margin-top:16px;">${n++}. Documentos Pessoais e Básicos</h4>
      <ul class="result-list">${pessoais.map(d => `<li>☐ ${d}</li>`).join('')}</ul>

      ${filhosDocs.length ? `<h4 style="margin-top:16px;">${n++}. Sobre os Filhos</h4><ul class="result-list">${filhosDocs.map(d => `<li>☐ ${d}</li>`).join('')}</ul>` : ''}

      ${patrimonioDocs.length ? `<h4 style="margin-top:16px;">${n++}. Patrimônio e Renda</h4><ul class="result-list">${patrimonioDocs.map(d => `<li>☐ ${d}</li>`).join('')}</ul>` : ''}

      ${urgenciaDocs.length ? `<h4 style="margin-top:16px;">${n++}. Provas de Urgência / Proteção</h4><ul class="result-list">${urgenciaDocs.map(d => `<li>☐ ${d}</li>`).join('')}</ul>` : ''}
    `);
  });

  // =========================================================
  // 6. REAJUSTE DA PENSÃO PELO SALÁRIO MÍNIMO
  // Atualizar aqui quando sair o decreto do ano seguinte.
  // 2026: Decreto nº 12.797/2025 (R$ 1.621,00), conferido no Planalto.
  // 2027: Decreto nº 13.219/2026 (R$ 1.743,00, a partir de 1º/01/2027), conferido no Planalto. Em nova previsão, voltar novoOficial para false.
  // =========================================================
  const SM = { atualAno: 2026, atual: 1621.00, atualFonte: 'Decreto nº 12.797/2025',
               novoAno: 2027, novo: 1743.00, novoOficial: true, novoFonte: 'Decreto nº 13.219/2026, a partir de 1º de janeiro de 2027' };

  const rjAtual = document.getElementById('rj-sm-atual');
  const rjNovo = document.getElementById('rj-sm-novo');
  if (rjAtual && rjNovo) {
    rjAtual.value = SM.atual.toFixed(2);
    rjNovo.value = SM.novo.toFixed(2);
    document.getElementById('rj-label-atual').textContent = `Salário mínimo de ${SM.atualAno} (R$)`;
    document.getElementById('rj-label-novo').textContent = `Salário mínimo de ${SM.novoAno} (R$)`;
    document.getElementById('rj-aviso-sm').innerHTML = SM.novoOficial
      ? `Valores oficiais: ${SM.atualAno} – ${formatBRL(SM.atual)} (${SM.atualFonte}); ${SM.novoAno} – ${formatBRL(SM.novo)} (${SM.novoFonte}).`
      : `${SM.atualAno}: ${formatBRL(SM.atual)} (${SM.atualFonte}). ${SM.novoAno}: ${formatBRL(SM.novo)} é <strong>previsão</strong>, calculada com a inflação de novembro; o valor oficial sai por decreto no fim do ano. Você pode alterar os campos acima.`;
  }

  document.getElementById('form-reajuste')?.addEventListener('submit', (e) => {
    e.preventDefault();
    const pct = Math.max(0, parseFloat(document.getElementById('rj-percentual').value) || 0);
    const smAtual = Math.max(0, parseFloat(rjAtual.value) || 0);
    const smNovo = Math.max(0, parseFloat(rjNovo.value) || 0);
    const pagoStr = document.getElementById('rj-pago').value;
    const pago = Math.max(0, parseFloat(pagoStr) || 0);
    const meses = Math.max(0, parseInt(document.getElementById('rj-meses').value, 10) || 0);

    const r2 = arred;
    const box = document.getElementById('resultado-reajuste');
    if (pct <= 0 || smAtual <= 0 || smNovo <= 0) return pedirDados(box, 'Informe o percentual da pensão e os dois valores do salário mínimo.');
    const valorAtual = r2(smAtual * pct / 100);
    const valorNovo = r2(smNovo * pct / 100);
    const aumento = r2(valorNovo - valorAtual);
    const pctTxt = pct.toLocaleString('pt-BR', { maximumFractionDigits: 2 });
    const reajustePct = smAtual > 0 ? ((smNovo / smAtual - 1) * 100).toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) : '0';

    let difHtml = '';
    if (pagoStr !== '') {
      const dif = r2(valorNovo - pago);
      if (dif > 0) {
        difHtml = `
        <div class="kpi-grid">
          <div class="kpi"><span class="kpi-label">Diferença por mês</span><span class="kpi-value">${formatBRL(dif)}</span></div>
          ${meses > 0 ? `<div class="kpi"><span class="kpi-label">Diferença em ${meses} ${meses === 1 ? 'mês' : 'meses'}</span><span class="kpi-value">${formatBRL(r2(dif * meses))}</span></div>` : ''}
        </div>
        <p>O valor pago (${formatBRL(pago)}) está abaixo do valor reajustado. Se a pensão foi mesmo fixada assim, a diferença de cada mês fica em atraso e pode ser cobrada. ${meses > 0 ? 'O total acima é a soma simples das diferenças, sem correção monetária, sem juros e sem 13º. Ele supõe que todos os meses são posteriores ao reajuste e usam o mesmo salário mínimo.' : 'Informe há quantos meses isso acontece para ver o total.'}</p>`;
      } else {
        difHtml = `<p>O valor pago (${formatBRL(pago)}) já cobre o valor reajustado.</p>`;
      }
    }

    const editado = smAtual !== SM.atual || smNovo !== SM.novo;
    mostrar(box, `
      <span class="badge-status ${SM.novoOficial && !editado ? 'badge-ok' : 'badge-warn'}">${editado ? 'CÁLCULO COM VALORES DE SALÁRIO MÍNIMO DIGITADOS POR VOCÊ' : SM.novoOficial ? 'CÁLCULO COM O SALÁRIO MÍNIMO OFICIAL' : `CÁLCULO COM A PREVISÃO DO SALÁRIO MÍNIMO DE ${SM.novoAno}`}</span>
      <h3>Pensão de ${pctTxt}% do salário mínimo</h3>
      <div class="kpi-grid">
        <div class="kpi"><span class="kpi-label">Valor com o salário mínimo de ${SM.atualAno}</span><span class="kpi-value">${formatBRL(valorAtual)}</span></div>
        <div class="kpi"><span class="kpi-label">Valor com o salário mínimo de ${SM.novoAno}</span><span class="kpi-value">${formatBRL(valorNovo)}</span></div>
        <div class="kpi"><span class="kpi-label">Aumento por mês (${reajustePct}%)</span><span class="kpi-value">${formatBRL(aumento)}</span></div>
      </div>
      ${difHtml}
      <ul class="result-list">
        <li><strong>Quando vale:</strong> o novo valor é devido a partir de quando o novo salário mínimo entra em vigor (em regra, 1º de janeiro), sem precisar de nova ação, salvo se a decisão ou o acordo disser outra coisa.</li>${SM.novoOficial ? '' : `
        <li><strong>Ainda é previsão:</strong> o salário mínimo de ${SM.novoAno} só fica definido com o decreto. Não pague nem cobre com base neste valor antes disso.</li>`}
        <li><strong>Atenção:</strong> este cálculo só vale para pensão fixada em <strong>percentual do salário mínimo</strong>. Se foi fixada em valor fixo em reais ou em percentual do salário de quem paga, a atualização segue outra regra.</li>
        <li><strong>Guarde as provas:</strong> a decisão ou o acordo que fixou a pensão e os comprovantes de pagamento de cada mês.</li>
      </ul>
    `);
  });
})();
