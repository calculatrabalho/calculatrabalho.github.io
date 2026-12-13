import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/midia/lote20261213"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
PORT="Portaria MTE 2.041/2026"
V={
"V-20261213-01_quarta_16_12_comeca":[
 ("v","16/12",MINT,"Quarta-feira, nova jornada","A jornada máxima cai para 42 horas por semana, com 2 dias de repouso.","EC 141/2026; Portaria 2.041, art. 16",3.8),
 ("c","42h",VERDE,"por semana","É o limite de 16/12/2026 a 15/12/2027. Em 16/12/2027 passa a ser 40 horas.",PORT+", art. 16",4.6),
 ("c","2 folgas",OURO,"por semana","Todo empregado tem 2 dias de repouso semanal, um deles preferencialmente no domingo.",PORT+", art. 4º",4.6),
 ("c","0%",VERM,"de redução no salário","A mudança não reduz o salário nem os pisos salariais.","EC 141, art. 2º; Portaria 2.041, art. 6º",4.4),
 ("v",None,None,"Calcule o seu grátis","Confira o que muda no seu holerite.",CTA,3.8)],
"V-20261213-02_mensalista_folgas_pagas":[
 ("v","2 folgas",MINT,"Ganha por mês?","As 2 folgas já entram no seu salário mensal.",PORT+", art. 11, § 3º",3.8),
 ("c","30 dias",VERDE,"base do cálculo","Vale quando o salário e o desconto por falta são calculados pelo número de dias do mês ou por 30 diárias.",PORT+", art. 11, § 3º",5.2),
 ("c","1/6",OURO,"das horas extras da semana","Com hora extra habitual, o reflexo no pagamento das folgas é 1/6 do valor da semana.",PORT+", art. 11, § 7º",5.0),
 ("v",None,None,"Calcule o seu grátis","Dúvida sobre o holerite? Procure o sindicato ou um advogado.",CTA,3.8)],
}
for n,c in V.items(): print(n, video(P,n,c),"s")
