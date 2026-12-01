const H = require(process.argv[2]);
let ok = 0, fail = 0;
const eq = (n, g, e, tol = 0.005) => { if ((Number.isNaN(e) && Number.isNaN(g)) || Math.abs(g - e) <= tol) ok++; else { fail++; console.log('FALHA', n, 'got', g, 'exp', e); } };
// Casos conferidos à mão em Python (30/11/2026). Caso oficial gov.br/MTE: R$ 3.000 -> hora 13,64 / 14,29 / 15,00
const casos = [
  // salario, horas, adicional, data, horasNoturnas, divisor esperado, hora, horaExtra, totalHE, adNoturno, total
  [3000, 10, 50, '2026-12-15', 0, 220, 13.64, 20.45, 204.55, 0, 204.55],
  [3000, 10, 50, '2026-12-16', 0, 210, 14.29, 21.43, 214.29, 0, 214.29],
  [3000, 10, 50, '2027-12-16', 0, 200, 15.00, 22.50, 225.00, 0, 225.00],
  [2500, 20, 50, '2026-11-30', 0, 220, 11.36, 17.05, 340.91, 0, 340.91],
  [2500, 20, 50, '2027-01-10', 0, 210, 11.90, 17.86, 357.14, 0, 357.14],
  [1621, 8, 100, '2027-03-01', 0, 210, 7.72, 15.44, 123.50, 0, 123.50],
  [4000, 15.5, 60, '2027-06-01', 0, 210, 19.05, 30.48, 472.38, 0, 472.38],
  [3000, 0, 50, '2027-02-01', 35, 210, 14.29, 21.43, 0, 114.29, 114.29],
  [3000, 10, 50, '2027-02-01', 7, 210, 14.29, 21.43, 214.29, 22.86, 237.14],
  [5000, 12.5, 50, '2028-01-01', 0, 200, 25.00, 37.50, 468.75, 0, 468.75],
];
for (const [s, h, a, d, hn, dv, hr, he, t, an, tot] of casos) {
  const r = H.calcular({ salario: s, horas: h, adicional: a, data: d, horasNoturnas: hn });
  const k = `${s}/${h}h/${a}%/${d}`;
  eq(k + ' divisor', r.divisor, dv); eq(k + ' hora', r.hora, hr); eq(k + ' HE', r.horaExtra, he);
  eq(k + ' totalHE', r.totalHE, t); eq(k + ' noturno', r.adNoturno, an); eq(k + ' total', r.total, tot);
}
// Casos-limite de data
eq('15/12/2026 = 220', H.divisorPorData('2026-12-15'), 220);
eq('16/12/2026 = 210', H.divisorPorData('2026-12-16'), 210);
eq('15/12/2027 = 210', H.divisorPorData('2027-12-15'), 210);
eq('16/12/2027 = 200', H.divisorPorData('2027-12-16'), 200);
eq('data vazia = 220', H.divisorPorData(''), 220);
// Divisor do contrato prevalece (40 h = 200, Súmula 431 TST)
eq('divisor 200 informado antes de 16/12', H.calcular({ salario: 3000, horas: 10, data: '2026-11-30', divisor: 200 }).totalHE, 225);
// Adicional vazio = 50%
eq('adicional padrão 50', H.calcular({ salario: 3000, horas: 10, data: '2026-12-16' }).totalHE, 214.29);
// Comparação lado a lado
const cmp = H.calcular({ salario: 3000, horas: 10, adicional: 50, data: '2026-11-30' }).comparar;
eq('cmp 220', cmp[0].total, 204.55); eq('cmp 210', cmp[1].total, 214.29); eq('cmp 200', cmp[2].total, 225);
// Leitura de horas
eq('ler 10', H.lerHoras('10'), 10); eq('ler 10,5', H.lerHoras('10,5'), 10.5); eq('ler 10:30', H.lerHoras('10:30'), 10.5);
eq('ler 7h45', H.lerHoras('7h45'), 7.75); eq('ler vazio', H.lerHoras(''), 0); eq('ler 10:75 inválido', H.lerHoras('10:75'), NaN); eq('ler abc', H.lerHoras('abc'), NaN);
// Reflexo no DSR (Portaria MTE 2.041/2026 art. 11 § 7º): 1/6, só para datas a partir de 16/12/2026 (conferido em Python 01/12)
eq('dsr 3000/10h/16-12', H.calcular({ salario: 3000, horas: 10, data: '2026-12-16' }).dsr, 35.71);
eq('dsr +7h noturnas', H.calcular({ salario: 3000, horas: 10, data: '2027-02-01', horasNoturnas: 7 }).dsr, 39.52);
eq('dsr 2000/20h/100%', H.calcular({ salario: 2000, horas: 20, adicional: 100, data: '2027-03-10' }).dsr, 63.49);
eq('dsr 40h divisor 200 em 2028', H.calcular({ salario: 5000, horas: 12.5, data: '2028-01-01' }).dsr, 78.13);
const antes = H.calcular({ salario: 3000, horas: 10, data: '2026-12-15' }).dsr; if (antes === null) ok++; else { fail++; console.log('FALHA dsr antes de 16/12 deveria ser null', antes); }
const vazio = H.calcular({ salario: 3000, horas: 10, data: '' }).dsr; if (vazio === null) ok++; else { fail++; console.log('FALHA dsr data vazia', vazio); }
console.log(`Hora extra · OK ${ok} · FALHAS ${fail}`); if (fail) process.exit(1);
