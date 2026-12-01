(function(){
  const $ = id => document.getElementById(id);
  const brl = v => v.toLocaleString('pt-BR', {style:'currency', currency:'BRL'});
  const num = s => { s = (s||'').trim().replace(/[R$\s]/g,''); if (s.includes(',')) s = s.replace(/\./g,'').replace(',', '.'); return parseFloat(s); };
  const hoje = new Date(); const pad = n => String(n).padStart(2,'0');
  if (!$('data').value) $('data').value = `${hoje.getFullYear()}-${pad(hoje.getMonth()+1)}-${pad(hoje.getDate())}`;
  const fmtH = h => { const t = Math.round(h*60); return `${Math.floor(t/60)}h${pad(t%60)}`; };
  const periodo = d => d === 220 ? 'até 15/12/2026' : d === 210 ? '16/12/2026 a 15/12/2027' : 'a partir de 16/12/2027';
  $('f').addEventListener('submit', e => {
    e.preventDefault(); $('erro').textContent = ''; $('res').hidden = true;
    const salario = num($('salario').value), horas = LabHE.lerHoras($('horas').value), hn = LabHE.lerHoras($('noturnas').value);
    const adicional = $('adicional').value === 'outro' ? num($('adOutro').value) : Number($('adicional').value);
    const jornada = $('jornada').value, divisor = jornada === 'padrao' ? 0 : jornada === 'outro' ? num($('divOutro').value) : Number(jornada);
    if (!(salario > 0)) { $('erro').textContent = 'Informe o salário bruto mensal.'; return; }
    if (Number.isNaN(horas) || Number.isNaN(hn) || horas > 300 || hn > 300) { $('erro').textContent = 'Informe as horas como 10, 10,5 ou 10:30.'; return; }
    if (!(horas > 0) && !(hn > 0)) { $('erro').textContent = 'Informe as horas extras ou as horas noturnas do mês.'; return; }
    if (!(adicional >= 50 && adicional <= 300)) { $('erro').textContent = 'O adicional de hora extra é de no mínimo 50%.'; return; }
    if (jornada === 'outro' && !(divisor >= 100 && divisor <= 240)) { $('erro').textContent = 'Informe o divisor do seu contrato (entre 100 e 240).'; return; }
    if (!$('data').value) { $('erro').textContent = 'Informe a data das horas extras.'; return; }
    const r = LabHE.calcular({ salario, horas, adicional, data: $('data').value, divisor, horasNoturnas: hn });
    const linhasCmp = r.comparar.map(c => `<tr${c.divisor===r.divisor && !divisor ? ' class="total"' : ''}><td>${periodo(c.divisor)} (÷${c.divisor})</td><td>${brl(c.hora)}</td><td>${brl(c.total)}</td></tr>`).join('');
    $('res').innerHTML = `<div class="big">Total estimado no mês<strong>${brl(r.total)}</strong><span class="hint">Divisor ${r.divisor}${divisor ? ' (do seu contrato)' : ' · ' + periodo(r.divisor)}</span></div>
    <table><tr><td>Valor da sua hora normal (salário ÷ ${r.divisor})</td><td>${brl(r.hora)}</td></tr>
    <tr><td>Valor da hora extra (+${r.adicional}%)</td><td>${brl(r.horaExtra)}</td></tr>
    <tr><td>Horas extras: ${fmtH(r.horas)}</td><td>${brl(r.totalHE)}</td></tr>
    ${hn > 0 ? `<tr><td>Adicional noturno 20%: ${fmtH(hn)} de relógio = ${String(r.hnComputadas).replace('.', ',')} horas noturnas</td><td>${brl(r.adNoturno)}</td></tr>` : ''}
    <tr class="total"><td>Total bruto (antes de INSS e IR)</td><td>${brl(r.total)}</td></tr></table>
    ${r.dsr !== null ? `<p class="hint"><strong>Se essas horas se repetem toda semana (habituais)</strong>, elas também aumentam o pagamento das folgas (DSR): cerca de <strong>${brl(r.dsr)}</strong> a mais no mês, 1/6 do valor (Portaria MTE 2.041/2026, art. 11, § 7º). Esse valor não está somado ao total.</p>` : ''}
    ${horas > 0 && !divisor ? `<h3>Mesmas horas extras em cada fase</h3><table class="t4"><tr><td><strong>Período</strong></td><td><strong>Hora normal</strong></td><td><strong>Horas extras</strong></td></tr>${linhasCmp}</table>
    <p class="hint">O salário mensal não muda. Como a jornada diminui, cada hora vale mais, e a hora extra também.</p>` : ''}`;
    $('res').hidden = false; $('res').scrollIntoView({behavior:'smooth', block:'start'});
  });
  const toggle = () => { $('adOutroBox').hidden = $('adicional').value !== 'outro'; $('divOutroBox').hidden = $('jornada').value !== 'outro'; };
  $('adicional').addEventListener('change', toggle); $('jornada').addEventListener('change', toggle); toggle();
})();
