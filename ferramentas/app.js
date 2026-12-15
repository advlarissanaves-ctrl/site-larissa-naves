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

  // Navegação SPA por hash
  const views = document.querySelectorAll('.view');
  const navPills = document.querySelectorAll('.nav-pill');
  const ctaLink = document.getElementById('cta-whatsapp-link');

  function openView(targetId, updateHash = true) {
    const valid = ['inicio', 'pensao', 'regime', 'inventario', 'violencia', 'checklist', 'reajuste'];
    const viewName = valid.includes(targetId) ? targetId : 'inicio';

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

    const somaRendas = rendaGuardiao + rendaAlimentante;
    const propAlimentante = somaRendas > 0 ? (rendaAlimentante / somaRendas) : 0.5;
    const contribuicaoProporcional = totalGastos * propAlimentante;
    const percentualRenda = rendaAlimentante > 0 ? (contribuicaoProporcional / rendaAlimentante) * 100 : 0;

    const box = document.getElementById('resultado-pensao');
    box.innerHTML = `
      <span class="badge-status badge-ok">ESTIMATIVA EDUCATIVA CALCULADA</span>
      <h3>Resumo do Custo e Proporcionalidade (${qtdFilhos} ${qtdFilhos === 1 ? 'filho' : 'filhos'})</h3>
      <div class="kpi-grid">
        <div class="kpi">
          <span class="kpi-label">Custo mensal total informado</span>
          <span class="kpi-value">${formatBRL(totalGastos)}</span>
        </div>
        <div class="kpi">
          <span class="kpi-label">Proporção estimada de quem paga (${(propAlimentante * 100).toFixed(0)}%)</span>
          <span class="kpi-value">${formatBRL(contribuicaoProporcional)}</span>
        </div>
        <div class="kpi">
          <span class="kpi-label">Impacto na renda de quem paga</span>
          <span class="kpi-value">${percentualRenda.toLocaleString('pt-BR', { minimumFractionDigits: 1, maximumFractionDigits: 1 })}%</span>
        </div>
      </div>
      <p>
        <strong>Como a Justiça analisa:</strong> Não existe percentual fixo em lei. O juiz avalia o binômio
        <strong>necessidade da criança × possibilidade financeira de cada genitor</strong> (além dos cuidados diários
        de quem fica com a guarda).
      </p>
      <ul class="result-list">
        ${itens.map(i => `<li><strong>${i.label}:</strong> ${formatBRL(i.val)}</li>`).join('')}
      </ul>
    `;
    box.classList.remove('hidden');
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
    const tipoRelacao = data.get('r6');

    let titulo = 'Comunhão Parcial de Bens';
    let badge = 'REGIME LEGAL PADRÃO';
    let resumo = 'Tudo o que for adquirido de forma onerosa durante a relação pertence aos dois (50%/50%), enquanto bens anteriores e heranças ficam particulares.';
    const pontos = [];

    if (!querDividir || temEmpresa || riscoDivida) {
      titulo = 'Separação Convencional (Total) de Bens';
      badge = 'PROTEÇÃO PATRIMONIAL REFORÇADA';
      resumo = 'Cada um mantém administração e propriedade exclusiva do que já tem e do que adquirir no futuro — protegendo patrimônio pessoal contra riscos empresariais e dívidas do outro.';
    } else if (temBens || temFilhosAnt) {
      titulo = 'Comunhão Parcial com Pacto / Escritura Estratégica';
      badge = 'ATENÇÃO A BENS E HERDEIROS';
      resumo = 'A Comunhão Parcial separa o que veio antes, mas frutos, rendimentos (como aluguéis de imóveis antigos) e valorizações podem gerar discussão sem um Pacto Antenupcial ou Escritura bem redigida.';
    }

    if (tipoRelacao === 'casamento' && titulo !== 'Comunhão Parcial de Bens') {
      pontos.push('Exige <strong>Pacto Antenupcial</strong> lavrado em Cartório de Notas antes do casamento civil.');
    }
    if (tipoRelacao === 'uniao') {
      pontos.push('Na União Estável, sem contrato escrito entre os companheiros, aplica-se a <strong>Comunhão Parcial de Bens</strong> (art. 1.725 do Código Civil). Fazer o contrato por escritura pública em cartório dá mais segurança.');
    }
    if (temEmpresa || riscoDivida) {
      pontos.push('Se há CNPJ/sociedade, a Separação Convencional reduz o risco de bloqueio judicial atingir o patrimônio do outro cônjuge.');
    }
    if (temFilhosAnt) {
      pontos.push('Havendo filhos de outro relacionamento, o regime de bens impacta diretamente a divisão da herança (sucessão) no futuro.');
    }
    pontos.push('Mesmo na Separação Convencional, o cônjuge continua sendo herdeiro necessário (art. 1.845 do Código Civil) e, em regra, herda junto com os filhos. O planejamento sucessório organiza a parte disponível da herança, mas não retira a legítima (art. 1.846).');

    const box = document.getElementById('resultado-regime');
    box.innerHTML = `
      <span class="badge-status badge-warn">${badge}</span>
      <h3>Cenário indicado para análise: ${titulo}</h3>
      <p>${resumo}</p>
      <ul class="result-list">
        ${pontos.map(p => `<li>${p}</li>`).join('')}
      </ul>
    `;
    box.classList.remove('hidden');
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
    const diffDias = Math.floor((hoje - obito) / (1000 * 60 * 60 * 24));
    // Art. 611 do CPC: instaurar o inventário em até 2 (dois) meses da abertura da sucessão (data do óbito)
    const limite = new Date(obito);
    limite.setMonth(limite.getMonth() + 2);
    const hojeZero = new Date(hoje.getFullYear(), hoje.getMonth(), hoje.getDate());
    const prazoRestante = Math.round((limite - hojeZero) / (1000 * 60 * 60 * 24));

    let prazoHtml = '';
    if (diffDias < 0) {
      prazoHtml = '<span class="badge-status badge-warn">DATA FUTURA INFORMADA</span>';
    } else if (prazoRestante >= 0) {
      prazoHtml = `<span class="badge-status badge-ok">DENTRO DO PRAZO LEGAL — ${prazoRestante === 0 ? 'ÚLTIMO DIA DO PRAZO' : `RESTA${prazoRestante === 1 ? '' : 'M'} ${prazoRestante} DIA${prazoRestante === 1 ? '' : 'S'}`} (prazo de 2 meses)</span>`;
    } else {
      prazoHtml = `<span class="badge-status badge-high">PRAZO DE 2 MESES ULTRAPASSADO HÁ ${Math.abs(prazoRestante)} DIA${Math.abs(prazoRestante) === 1 ? '' : 'S'} (VERIFIQUE A MULTA DO ITCMD NO SEU ESTADO)</span>`;
    }

    let via = 'Inventário Extrajudicial (em Cartório)';
    let viaDesc = 'Quando todos os herdeiros são maiores, capazes e estão de acordo, o inventário pode ser feito em Cartório, com advogada, de forma bem mais rápida.';
    if (!acordo) {
      via = 'Inventário Judicial';
      viaDesc = 'Como há divergência entre os herdeiros, o inventário precisa tramitar na Justiça.';
    } else if (testamento) {
      via = 'Cartório possível, após autorização do juiz';
      viaDesc = 'Com testamento, o inventário pode ser feito em Cartório se todos estiverem de acordo e representados por advogado, depois que o juiz autorizar na ação de abertura e cumprimento do testamento (Resolução CNJ 35/2007, art. 12-B, incluído pela Resolução 571/2024).'
        + (menores ? ' Havendo herdeiro menor ou incapaz, valem também as exigências do art. 12-A (parte paga em fração de cada bem e concordância do Ministério Público).' : '');
    } else if (menores) {
      via = 'Cartório possível, com manifestação do Ministério Público';
      viaDesc = 'Desde 2024, o inventário com herdeiro menor ou incapaz pode ser feito em Cartório, se a parte dele for paga em fração de cada bem e o Ministério Público concordar (Resolução CNJ 35/2007, art. 12-A, incluído pela Resolução 571/2024). Se houver impugnação, o caso vai ao juiz.';
    }

    const box = document.getElementById('resultado-inventario');
    box.innerHTML = `
      ${prazoHtml}
      <h3>Via provável: ${via}</h3>
      <p>${viaDesc}</p>
      <div class="kpi-grid">
        <div class="kpi">
          <span class="kpi-label">Patrimônio informado</span>
          <span class="kpi-value">${formatBRL(valor)}</span>
        </div>
        <div class="kpi">
          <span class="kpi-label">Dias desde o falecimento</span>
          <span class="kpi-value">${diffDias >= 0 ? diffDias : 0} dias</span>
        </div>
      </div>
      <ul class="result-list">
        <li><strong>Prazo legal (art. 611 do CPC):</strong> o inventário deve ser instaurado em até 2 (dois) meses a contar do falecimento. O CPC não prevê multa: a multa pelo atraso, quando existe, está na lei do ITCMD de cada estado.</li>
        <li><strong>Custos envolvidos:</strong> Imposto estadual (ITCMD), taxas de cartório ou custas judiciais, certidões atualizadas e honorários advocatícios. A alíquota do ITCMD e a multa por atraso variam de estado para estado e mudam com frequência: a regra vigente é conferida no seu caso.</li>
        <li><strong>Dica prática:</strong> Mesmo sem todo o dinheiro do imposto hoje, é possível dar início ao inventário dentro do prazo. No Cartório, a escritura não depende mais do pagamento prévio do ITCMD (Resolução CNJ 35/2007, art. 15, com redação da Resolução 695/2026), mas o imposto continua devido conforme a lei do estado.</li>
      </ul>
    `;
    box.classList.remove('hidden');
  });

  // =========================================================
  // 4. TERMÔMETRO DE VIOLÊNCIA PATRIMONIAL
  // =========================================================
  document.getElementById('form-violencia')?.addEventListener('submit', (e) => {
    e.preventDefault();
    const marcados = document.querySelectorAll('#form-violencia input[name="vp"]:checked').length;

    let badge = '<span class="badge-status badge-ok">NENHUM SINAL MARCADO</span>';
    let titulo = 'Sem sinais evidentes marcados nesta triagem';
    let texto = 'Mesmo sem sinais marcados, manter independência financeira, cópia de documentos e transparência patrimonial é sempre recomendado.';

    if (marcados >= 1 && marcados <= 2) {
      badge = '<span class="badge-status badge-warn">SINAL DE ALERTA MODERADO (' + marcados + ' sinais)</span>';
      titulo = 'Atenção: há indícios que merecem cuidado';
      texto = 'Pequenos controles financeiros ou falta de transparência sobre bens costumam se agravar em momentos de crise conjugal. Documente movimentações e busque orientação sigilosa.';
    } else if (marcados >= 3) {
      badge = '<span class="badge-status badge-high">ALERTA ALTO DE VIOLÊNCIA PATRIMONIAL (' + marcados + ' sinais)</span>';
      titulo = 'Forte indício de Violência Patrimonial (Art. 7º, IV, Lei Maria da Penha)';
      texto = 'Reter salário, destruir documentos, fazer dívidas no seu nome ou ocultar bens comuns pode configurar violência patrimonial, uma forma de violência doméstica e familiar prevista na Lei Maria da Penha (art. 7º, IV), mesmo sem agressão física. Isso permite pedir medidas urgentes de proteção do patrimônio.';
    }

    const box = document.getElementById('resultado-violencia');
    box.innerHTML = `
      ${badge}
      <h3>${titulo}</h3>
      <p>${texto}</p>
      <ul class="result-list">
        <li><strong>O que a lei protege:</strong> É possível pedir ao juiz, com urgência, a restituição de bens, a proibição temporária de vender ou alugar bens comuns, a suspensão de procurações, entre outras medidas (Lei Maria da Penha, art. 24), além de alimentos provisionais.</li>
        <li><strong>Como se resguardar hoje:</strong> Guarde fotos/prints de extratos, contratos, matrículas de imóveis e boletins de ocorrência se houver retenção de documentos.</li>
        <li><strong>Canais de emergência:</strong> Ligue <strong>180</strong> (Central da Mulher) ou <strong>190</strong> em caso de risco imediato.</li>
      </ul>
    `;
    box.classList.remove('hidden');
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
        'Balanço patrimonial / faturamento recente e declaração de IRPJ'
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

    const box = document.getElementById('resultado-checklist');
    box.innerHTML = `
      <span class="badge-status badge-ok">CHECKLIST GERADO PARA IMPRESSÃO / PDF</span>
      <h3>Documentos para: ${titulos[tipo]}</h3>
      <p>Organize o que já tiver em mãos (não precisa ter 100% para fazer a primeira orientação jurídica).</p>

      <h4 style="margin-top:16px;">1. Documentos Pessoais e Básicos</h4>
      <ul class="result-list">${pessoais.map(d => `<li>☐ ${d}</li>`).join('')}</ul>

      ${filhosDocs.length ? `<h4 style="margin-top:16px;">2. Sobre os Filhos</h4><ul class="result-list">${filhosDocs.map(d => `<li>☐ ${d}</li>`).join('')}</ul>` : ''}

      ${patrimonioDocs.length ? `<h4 style="margin-top:16px;">3. Patrimônio e Renda</h4><ul class="result-list">${patrimonioDocs.map(d => `<li>☐ ${d}</li>`).join('')}</ul>` : ''}

      ${urgenciaDocs.length ? `<h4 style="margin-top:16px;">4. Provas de Urgência / Proteção</h4><ul class="result-list">${urgenciaDocs.map(d => `<li>☐ ${d}</li>`).join('')}</ul>` : ''}
    `;
    box.classList.remove('hidden');
  });

  // =========================================================
  // 6. REAJUSTE DA PENSÃO PELO SALÁRIO MÍNIMO
  // Atualizar aqui quando sair o decreto do ano seguinte.
  // 2026: Decreto nº 12.797/2025 (R$ 1.621,00), conferido no Planalto.
  // 2027: projeção com o INPC de novembro/2026 (R$ 1.743,00; o PLOA previa R$ 1.741,00); trocar novoOficial para true quando o decreto sair.
  // =========================================================
  const SM = { atualAno: 2026, atual: 1621.00, atualFonte: 'Decreto nº 12.797/2025',
               novoAno: 2027, novo: 1743.00, novoOficial: false, novoFonte: 'projeção com o INPC de novembro' };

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

    const r2 = (v) => Math.round(v * 100) / 100;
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
          ${meses > 0 ? `<div class="kpi"><span class="kpi-label">Diferença em ${meses} ${meses === 1 ? 'mês' : 'meses'}</span><span class="kpi-value">${formatBRL(dif * meses)}</span></div>` : ''}
        </div>
        <p>O valor pago (${formatBRL(pago)}) está abaixo do valor reajustado. A diferença de cada mês fica em atraso e pode ser cobrada. ${meses > 0 ? 'O total acima é a soma simples das diferenças, sem correção monetária e sem juros.' : 'Informe há quantos meses isso acontece para ver o total.'}</p>`;
      } else {
        difHtml = `<p>O valor pago (${formatBRL(pago)}) já cobre o valor reajustado.</p>`;
      }
    }

    const box = document.getElementById('resultado-reajuste');
    box.innerHTML = `
      <span class="badge-status ${SM.novoOficial ? 'badge-ok' : 'badge-warn'}">${SM.novoOficial ? 'CÁLCULO COM O SALÁRIO MÍNIMO OFICIAL' : `CÁLCULO COM A PREVISÃO DO SALÁRIO MÍNIMO DE ${SM.novoAno}`}</span>
      <h3>Pensão de ${pctTxt}% do salário mínimo</h3>
      <div class="kpi-grid">
        <div class="kpi"><span class="kpi-label">Valor com o salário mínimo de ${SM.atualAno}</span><span class="kpi-value">${formatBRL(valorAtual)}</span></div>
        <div class="kpi"><span class="kpi-label">Valor com o salário mínimo de ${SM.novoAno}</span><span class="kpi-value">${formatBRL(valorNovo)}</span></div>
        <div class="kpi"><span class="kpi-label">Aumento por mês (${reajustePct}%)</span><span class="kpi-value">${formatBRL(aumento)}</span></div>
      </div>
      ${difHtml}
      <ul class="result-list">
        <li><strong>Quando vale:</strong> o novo valor é devido a partir de quando o novo salário mínimo entra em vigor (em regra, 1º de janeiro), sem precisar de nova ação.</li>
        <li><strong>Atenção:</strong> este cálculo só vale para pensão fixada em <strong>percentual do salário mínimo</strong>. Se foi fixada em valor fixo em reais ou em percentual do salário de quem paga, a atualização segue outra regra.</li>
        <li><strong>Guarde as provas:</strong> a decisão ou o acordo que fixou a pensão e os comprovantes de pagamento de cada mês.</li>
      </ul>
    `;
    box.classList.remove('hidden');
  });
})();
