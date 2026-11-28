const D = require(process.argv[2]);
let ok = 0, fail = 0;
const eq = (n, g, e, tol = 0.011) => { if (Math.abs(g - e) <= tol) ok++; else { fail++; console.log('FALHA', n, 'got', g, 'exp', e); } };
// Casos conferidos à mão em Python (INSS Portaria MPS/MF 13/2026; IR tabela 2026 + Lei 15.270 art. 3º-A §3º)
const casos = [
  // salario, meses, dep, bruto, inss, ir, 1a, 2a, liquido
  [3000, 12, 0, 3000, 248.60, 0, 1500, 1251.40, 2751.40],
  [6000, 12, 0, 6000, 641.51, 385.10, 3000, 1973.39, 4973.39],
  [4000, 9, 0, 3000, 248.60, 0, 1500, 1251.40, 2751.40],
  [10000, 12, 2, 10000, 988.09, 1465.27, 5000, 2546.64, 7546.64],
  [5000, 12, 1, 5000, 501.51, 0, 2500, 1998.49, 4498.49],
  [1621, 12, 0, 1621, 121.58, 0, 810.50, 688.92, 1499.42],
  [7000, 12, 0, 7000, 781.51, 754.75, 3500, 1963.74, 5463.74],
  [9000, 6, 0, 4500, 431.51, 0, 2250, 1818.49, 4068.49],
  [2500, 1, 0, 208.33, 15.62, 0, 104.17, 88.54, 192.71],
];
for (const [s, m, d, b, i, t, p1, p2, l] of casos) {
  const r = D.calcular({ salario: s, meses: m, dependentes: d });
  const k = `${s}/${m}/${d}`;
  eq(k + ' bruto', r.bruto, b); eq(k + ' inss', r.inss, i); eq(k + ' ir', r.ir, t);
  eq(k + ' 1a', r.primeira, p1); eq(k + ' 2a', r.segunda, p2); eq(k + ' liq', r.liquido, l);
}
// Casos-limite
eq('5000 exato IR zero', D.ir13(5000, 501.51, 0), 0);
eq('7350 sem redução', D.ir13(7350, 830.51, 0), Math.round(((7350 - 830.51) * 0.275 - 908.73) * 100) / 100);
eq('7351 sem redução', D.ir13(7351, 830.65, 0), Math.round(((7351 - 830.65) * 0.275 - 908.73) * 100) / 100);
eq('meses 0', D.calcular({ salario: 3000, meses: 0 }).bruto, 0);
eq('meses 13 limita a 12', D.calcular({ salario: 3000, meses: 13 }).bruto, 3000);
const rp = D.calcular({ salario: 3000, meses: 12, dependentes: 0, primeiraPaga: 1000 });
eq('1a informada', rp.primeira, 1000); eq('2a com 1a informada', rp.segunda, 3000 - 1000 - 248.60); eq('liq não muda', rp.liquido, 2751.40);
console.log(`13º · OK ${ok} · FALHAS ${fail}`); if (fail) process.exit(1);
