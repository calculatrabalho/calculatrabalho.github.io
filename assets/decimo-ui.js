(function(){
  const $ = id => document.getElementById(id);
  const brl = v => v.toLocaleString('pt-BR', {style:'currency', currency:'BRL'});
  const num = s => { s = (s||'').trim().replace(/[R$\s]/g,''); if (s.includes(',')) s = s.replace(/\./g,'').replace(',', '.'); return parseFloat(s); };
  $('f').addEventListener('submit', e => {
    e.preventDefault(); $('erro').textContent = '';
    const salario = num($('salario').value), meses = parseInt($('meses').value, 10);
    const dependentes = parseInt($('dep').value || '0', 10), primeiraPaga = num($('primeira').value);
    if (!(salario > 0) || !(meses >= 1 && meses <= 12) || !(dependentes >= 0 && dependentes <= 20)) { $('erro').textContent = 'Informe o salário, os meses trabalhados (1 a 12) e os dependentes (0 a 20).'; return; }
    const r = Lab13.calcular({ salario, meses, dependentes, primeiraPaga: primeiraPaga > 0 ? primeiraPaga : 0 });
    if (r.segunda < 0) { $('erro').textContent = 'A 1ª parcela informada é maior que o 13º líquido. Confira o valor.'; return; }
    $('res').innerHTML = `<div class="big">13º líquido estimado<strong>${brl(r.liquido)}</strong><span class="hint">13º bruto de ${brl(r.bruto)} · ${r.meses}/12 avos</span></div>
    <table><tr><td>1ª parcela (até seg, 30/11/2026), sem descontos</td><td>${brl(r.primeira)}</td></tr>
    <tr><td>INSS sobre o 13º inteiro</td><td class="neg">− ${brl(r.inss)}</td></tr>
    <tr><td>Imposto de Renda sobre o 13º inteiro</td><td class="neg">− ${brl(r.ir)}</td></tr>
    <tr class="total"><td>2ª parcela (até sex, 18/12/2026)</td><td>${brl(r.segunda)}</td></tr></table>
    <p class="hint">${r.ir === 0 && r.bruto <= 5000 ? 'Sem Imposto de Renda: em 2026, o 13º de até R$ 5.000 tem o imposto zerado pela Lei 15.270/2025.' : 'O IR do 13º é calculado separado do salário de dezembro e descontado só na 2ª parcela.'}</p>`;
    $('res').hidden = false; $('res').scrollIntoView({behavior:'smooth', block:'start'});
  });
})();
