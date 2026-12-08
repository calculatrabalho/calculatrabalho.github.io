import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/midia/lote20261208"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
PORT="Portaria MTE 2.041/2026"
V={
"V-20261208-01_12x36_media_do_mes":[
 ("v","12x36",MINT,"Trabalha 12x36?","Se a média do mês passar do limite semanal, vem compensação ou hora extra.",PORT+", art. 8º",3.8),
 ("c","42h",VERDE,"por semana","É o limite de 16/12/2026 a 15/12/2027. A conta é feita pela média do mês.","EC 141/2026; Portaria MTE 2.041",4.6),
 ("c","180 h",OURO,"mês de 30 dias","15 plantões de 12 horas dão média de 42 horas por semana. Fica no limite.","Cálculo: 180 ÷ 30 × 7 = 42",5.0),
 ("c","192 h",VERM,"mês de 31 dias","Com 16 plantões, a média é 43,35 horas por semana: 6 horas acima do limite no mês.","Cálculo: 192 ÷ 31 × 7 = 43,35",5.0),
 ("v",None,None,"Calcule o seu grátis","Como compensar ou pagar essas horas depende da convenção ou do acordo coletivo.",CTA,3.8)],
"V-20261208-02_turno_revezamento_6h":[
 ("v","6h",MINT,"Turno de revezamento?","Em turnos ininterruptos de revezamento, a jornada é de 6 horas por dia.","CF 7º, XIV; Portaria MTE 2.041, art. 7º",3.8),
 ("c","Exceção",VERDE,"negociação coletiva","Convenção ou acordo coletivo pode prever outra jornada.",PORT+", art. 7º",4.4),
 ("c","42h",OURO,"por semana","Em qualquer caso vale o limite semanal: 42 horas a partir de 16/12/2026.","EC 141/2026; Portaria MTE 2.041, art. 7º",4.6),
 ("c","2 folgas",VERDE,"por semana","Os dois dias de repouso semanal também têm de ser garantidos.",PORT+", arts. 4º e 7º",4.4),
 ("v",None,None,"Calcule o seu grátis","Confira com o sindicato a regra da sua categoria.",CTA,3.8)],
}
for n,c in V.items(): print(n, video(P,n,c),"s")
