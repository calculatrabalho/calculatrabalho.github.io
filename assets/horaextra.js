/* LAB-001 · Hora extra 2026/2027 (estimativa). Divisor do salário-hora pela data da hora extra:
   até 15/12/2026 = 220 (44 h); de 16/12/2026 a 15/12/2027 = 210 (42 h); desde 16/12/2027 = 200 (40 h)
   (EC 141/2026, Decreto 13.173/2026, Portaria MTE 2.041/2026). Adicional mínimo de 50% (CF art. 7º, XVI; CLT art. 59, § 1º).
   Adicional noturno urbano: 20% sobre a hora diurna, hora noturna de 52 min 30 s (CLT art. 73, caput e § 1º).
   Reflexo no repouso (DSR) a partir de 16/12/2026: 1/6 do valor das horas extras habituais e demais parcelas variáveis
   apurado na semana (Portaria MTE 2.041/2026, art. 11, § 7º). Estimativa sobre o total do mês; não somado ao total. */
(function (root) {
  const r2 = v => Math.round((v + Number.EPSILON) * 100) / 100;
  function divisorPorData(iso) {
    const d = String(iso || '').slice(0, 10);
    if (!/^\d{4}-\d{2}-\d{2}$/.test(d)) return 220;
    if (d < '2026-12-16') return 220;
    if (d < '2027-12-16') return 210;
    return 200;
  }
  // "10" | "10,5" | "10.5" | "10:30" | "10h30" -> horas decimais (NaN se inválido)
  function lerHoras(s) {
    s = String(s == null ? '' : s).trim().toLowerCase().replace(/\s/g, '');
    if (s === '') return 0;
    let m = s.match(/^(\d{1,3})[:h](\d{1,2})?m?(in)?$/);
    if (m) { const min = m[2] ? Number(m[2]) : 0; return min < 60 ? Number(m[1]) + min / 60 : NaN; }
    if (/^\d{1,3}([.,]\d{1,2})?$/.test(s)) return Number(s.replace(',', '.'));
    return NaN;
  }
  // salario mensal; horas = horas extras no mês; adicional em % (>= 50); data ISO; divisor opcional (contrato/convenção)
  function calcular({ salario, horas, adicional, data, divisor, horasNoturnas }) {
    const div = (divisor > 0) ? Number(divisor) : divisorPorData(data);
    const ad = (adicional > 0) ? Number(adicional) : 50;
    const h = Math.max(0, Number(horas) || 0);
    const hora = salario / div;
    const horaExtra = hora * (1 + ad / 100);
    const totalHE = horaExtra * h;
    const hnRelogio = Math.max(0, Number(horasNoturnas) || 0);
    const hnComputadas = hnRelogio * 60 / 52.5;
    const adNoturno = hora * 0.20 * hnComputadas;
    const dataISO = String(data || '').slice(0, 10);
    const dsr = (/^\d{4}-\d{2}-\d{2}$/.test(dataISO) && dataISO >= '2026-12-16') ? r2((totalHE + adNoturno) / 6) : null;
    const comparar = [220, 210, 200].map(d => ({ divisor: d, hora: r2(salario / d), horaExtra: r2(salario / d * (1 + ad / 100)), total: r2(salario / d * (1 + ad / 100) * h) }));
    return { divisor: div, adicional: ad, horas: h, hora: r2(hora), horaExtra: r2(horaExtra), totalHE: r2(totalHE),
      hnComputadas: r2(hnComputadas), adNoturno: r2(adNoturno), total: r2(totalHE + adNoturno), dsr, comparar };
  }
  const api = { calcular, divisorPorData, lerHoras };
  if (typeof module !== 'undefined') module.exports = api; else root.LabHE = api;
})(this);
