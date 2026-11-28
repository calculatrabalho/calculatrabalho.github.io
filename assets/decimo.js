/* LAB-001 · 13º salário 2026 (estimativa). Usa LabCalc.inss (Portaria Interministerial MPS/MF nº 13/2026).
   Lei 4.090/1962 (1/12 por mês com 15+ dias), Lei 4.749/1965 (1ª parcela até 30/11; 2ª até 20/12),
   Lei 8.134/1990 art. 16 (IR exclusivo na fonte, sobre o valor integral, na quitação),
   Lei 9.250/1995 art. 3º-A § 3º (redução da Lei 15.270/2025 também no 13º). Dependente: R$ 189,59. */
(function (root) {
  const Calc = (typeof module !== 'undefined') ? require('./calc.js') : root.LabCalc;
  const IR_2026 = [[2428.80, 0, 0], [2826.65, 0.075, 182.16], [3751.05, 0.15, 394.16], [4664.68, 0.225, 675.49], [Infinity, 0.275, 908.73]];
  const DEP = 189.59, SIMPLIFICADO = 607.20;
  const r2 = v => Math.round((v + Number.EPSILON) * 100) / 100;
  function ir13(bruto, inss13, dependentes) {
    if (!(bruto > 0)) return 0;
    const deducoes = Math.max(inss13 + DEP * (dependentes || 0), SIMPLIFICADO);
    const base = bruto - deducoes;
    let imp = 0;
    for (const [lim, aliq, ded] of IR_2026) { if (base <= lim) { imp = base * aliq - ded; break; } }
    imp = Math.max(0, imp);
    let red = 0;
    if (bruto <= 5000) red = imp;
    else if (bruto <= 7350) red = Math.max(0, 978.62 - 0.133145 * bruto);
    return r2(Math.max(0, imp - Math.min(imp, red)));
  }
  // salario = salário bruto (com média de horas extras/adicionais habituais); meses = 1..12 (mês com 15+ dias)
  function calcular({ salario, meses, dependentes, primeiraPaga }) {
    const m = Math.max(0, Math.min(12, Math.floor(Number(meses) || 0)));
    const bruto = r2(salario / 12 * m);
    const primeira = (primeiraPaga > 0) ? r2(primeiraPaga) : r2(bruto / 2);
    const inss = Calc.inss(bruto);
    const ir = ir13(bruto, inss, Number(dependentes) || 0);
    const segunda = r2(bruto - primeira - inss - ir);
    return { bruto, meses: m, primeira, inss, ir, segunda, liquido: r2(primeira + segunda) };
  }
  const api = { calcular, ir13 };
  if (typeof module !== 'undefined') module.exports = api; else root.Lab13 = api;
})(this);
