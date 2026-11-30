import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/midia/lote20261130b"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
V={
"V-20261130-03_hora_noturna_52min30s":[("v","52min30s",MINT,"A hora da noite é mais curta","No trabalho urbano, das 22h às 5h, cada hora conta como 52min30s.",None,3.2),
 ("c","7h = 8h",VERDE,"7 horas no relógio","Das 22h às 5h são 7 horas de relógio, que contam como 8 horas noturnas pagas.","CLT, art. 73, §§ 1º e 2º",4.8),
 ("c","+20%",OURO,"em cada hora noturna","Além da hora mais curta, o trabalho noturno urbano tem adicional de pelo menos 20%.","CLT, art. 73, caput",4.6),
 ("c","!",VERDE,"Confira o holerite","Veja se as horas noturnas e o adicional noturno aparecem no pagamento.","CLT, art. 73",4.0),
 ("v",None,None,"Calcule o seu grátis","Calculadora de hora extra e adicional noturno",CTA,3.6)],
"V-20261130-04_40h_divisor_200":[("v","÷200",MINT,"Já trabalha 40h por semana?","O seu salário-hora já é calculado com divisor 200.",None,3.2),
 ("c","÷200",VERDE,"para quem faz 40h","Com jornada de 40 horas por semana, o salário-hora é o salário ÷ 200, e não ÷ 220.","Súmula 431 do TST",4.6),
 ("c","R$ 15,00",VERDE,"por hora, salário de R$ 3.000","Hora com ÷ 220: R$ 13,64.\nHora com ÷ 200: R$ 15,00.","Súmula 431 do TST",4.4),
 ("c","16/12",OURO,"seu divisor continua 200","O divisor 210 de 16/12 é para quem faz 42h. Quem já faz 40h segue com ÷ 200.","Decreto 13.173/2026, art. 5º",4.8),
 ("v",None,None,"Calcule o seu grátis","Calculadora de hora extra grátis",CTA,3.6)],
}
for n,c in V.items(): print(n, video(P,n,c),"s")
