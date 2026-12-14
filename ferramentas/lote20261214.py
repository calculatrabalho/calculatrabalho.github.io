import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/midia/lote20261214"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
V={
"V-20261214-01_13o_segunda_parcela_18_12":[
 ("v","18/12",MINT,"2ª parcela do 13º","O prazo legal é 20/12, mas cai no domingo. O TST orienta pagar até sexta, 18/12.","Lei 4.749/1965, art. 1º; TST, 30/11/2026",4.4),
 ("c","20/12",OURO,"é o limite da lei","A 2ª parcela deve ser paga até 20 de dezembro. Em 2026, esse dia é domingo.","Lei 4.749/1965, art. 1º",4.4),
 ("c","18/12",VERDE,"sexta-feira","A lei não prevê adiar para segunda. O TST indica depósito até sexta, 18 de dezembro.","TST, notícia de 30/11/2026",4.8),
 ("c","Confira",VERM,"a data com o RH","Convenção ou acordo da categoria pode ter data própria. Guarde o holerite.","Lei 4.749/1965, art. 1º",4.4),
 ("v",None,None,"Calcule o seu grátis","Quanto cai no seu 13º? Use a calculadora.",CTA,3.8)],
}
for n,c in V.items(): print(n, video(P,n,c),"s")
