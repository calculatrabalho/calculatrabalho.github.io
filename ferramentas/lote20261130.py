import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/midia/lote20261130"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
V={
"V-20261130-01_13o_nao_caiu":[("v","13º",MINT,"A 1ª parcela do 13º não caiu?","O prazo terminou em 30/11. Veja o que fazer.",None,3.2),
 ("c","1",VERDE,"Confira o holerite","Se você pediu em janeiro, a 1ª parcela pode ter vindo junto com as férias.","Lei 4.749/1965, art. 2º, § 2º",4.6),
 ("c","2",VERDE,"Fale com o RH","Peça a data do pagamento por escrito. O sindicato da categoria também pode ajudar.","Prazo: Lei 4.749/1965, art. 2º",4.6),
 ("c","3",VERDE,"Denuncie no gov.br","Canal Digital de Denúncias Trabalhistas. Seus dados ficam em sigilo.","gov.br · Realizar denúncia trabalhista",4.6),
 ("c","!",OURO,"A empresa pode ser multada","A fiscalização multa por trabalhador prejudicado, em dobro se repetir.","Lei 7.855/1989, art. 3º, I",4.2),
 ("v",None,None,"Calcule o seu grátis","Calculadora de 13º grátis",CTA,3.6)],
"V-20261130-02_adicional_noturno_sobe":[("v","+20%",MINT,"Trabalha à noite?","No trabalho urbano, das 22h às 5h, o adicional também sobe em 16/12.",None,3.4),
 ("c","÷210",VERDE,"o novo divisor","Com 42h por semana, o salário-hora passa a ser o salário ÷ 210 (antes, ÷ 220).","Decreto 13.173/2026, art. 5º",4.6),
 ("c","R$ 9,52",VERDE,"por hora, salário de R$ 2.000","Antes: R$ 9,09. A partir de 16/12: R$ 9,52.","Decreto 13.173/2026, art. 5º",4.4),
 ("c","R$ 1,90",OURO,"de adicional por hora noturna","Antes: R$ 1,82. São 20% sobre a hora, e a hora noturna tem 52min30s.","CLT, art. 73, caput e § 1º",4.8),
 ("v",None,None,"Calcule o seu grátis","Calculadora de hora extra e adicional noturno",CTA,3.6)],
}
F="Decreto 13.173/2026, art. 5º"
C={
"C-20261130-01_quanto_vale_sua_hora":[("v",None,None,None,"Quanto vale a sua hora depois de 16/12?","Veja a conta para 6 salários.","Arraste para o lado →"),
 ("c","A REGRA",VERDE,"÷ 210","em vez de ÷ 220","De 16/12/2026 a 15/12/2027, o salário-hora é o salário ÷ 210. A partir de 16/12/2027, ÷ 200.",F),
 ("c","HORA NORMAL",VERDE,None,"R$ 1.621 e R$ 2.000","Hora em R$: hoje → 16/12/2026 → 16/12/2027\nR$ 1.621: 7,37 → 7,72 → 8,11\nR$ 2.000: 9,09 → 9,52 → 10,00",F),
 ("c","HORA NORMAL",VERDE,None,"R$ 2.500 e R$ 3.000","Hora em R$: hoje → 16/12/2026 → 16/12/2027\nR$ 2.500: 11,36 → 11,90 → 12,50\nR$ 3.000: 13,64 → 14,29 → 15,00",F),
 ("c","HORA NORMAL",VERDE,None,"R$ 4.000 e R$ 5.000","Hora em R$: hoje → 16/12/2026 → 16/12/2027\nR$ 4.000: 18,18 → 19,05 → 20,00\nR$ 5.000: 22,73 → 23,81 → 25,00",F),
 ("c","HORA EXTRA",OURO,"+50%","no mínimo","Com salário de R$ 3.000, a hora extra vai de R$ 20,45 para R$ 21,43 em 16/12. Se a convenção tiver divisor menor, vale o dela.","CF, art. 7º, XVI · "+F),
 ("v",None,None,None,"Calcule a sua hora","Calculadora de hora extra grátis:\ncalculatrabalho.github.io\n/hora-extra",CTA)],
}
for n,c in V.items(): print(n, video(P,n,c),"s")
for n,s in C.items(): carrossel(f"{P}/{n}",s); print(n,len(s),"telas")
