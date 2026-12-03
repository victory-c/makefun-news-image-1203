# SPDX-License-Identifier: MIT
"""Eight reports published on 3 December 2026. See SOURCES.md for provenance."""
from art import kyiv, globe, mountain, dove, summit, lock, boat, tower
INK='#172c35'
PAPER='#f6f1e7'
RED='#b63e32'
TEAL='#177d80'
MUTED='#586971'
RULE='#c9c9bb'

def tag(c,label,x,y,color=TEAL):
    c.rect(x,y+4,4,12,color)
    c.text(label,x+12,y,12,'bold',color)

def source(c,label,x,y):
    c.text(label,x,y,12,'sans',MUTED)

def draw(c):
    c.rect(0,0,1024,9,INK)
    c.text('AN INDEPENDENT SNAPSHOT OF A CONNECTED PLANET',32,25,12,'bold',TEAL)
    c.text('THURSDAY / 03 DEC 2026',756,25,14,'bold',INK,max_width=236)
    c.text('THE WORLD',29,47,60,'serif',INK)
    c.line(520,62,520,118,RULE,1)
    c.text('ONE DAY.',546,57,26,'bold',INK)
    c.text('EIGHT STORIES.',546,88,26,'bold',INK)
    c.line(32,135,992,135,INK,2)
    c.text('3 DECEMBER 2026',32,139,32,'bold',INK)
    c.text('WAR / CLIMATE / HUMAN LIVES / TECHNOLOGY',410,151,13,'sans',MUTED,max_width=582)
    # Lead: substantive report, with casualty numbers tied only to Thursday.
    c.rect(32,184,606,296,INK)
    tag(c,'01 / UKRAINE',54,202,'#dfb569')
    c.text('Kyiv under',53,224,40,'serif',PAPER)
    c.text('daytime attack',53,269,40,'serif',PAPER)
    kyiv(c,427,233)
    c.paragraph('Russian strikes hit a shopping centre; at least five people killed, the BBC reports.',
                54,326,355,18,'sans',PAPER,25)
    c.rect(54,414,4,39,'#dfb569')
    c.text('Germany summons Russian envoy',66,411,15,'bold',PAPER)
    c.text('after embassy damage in earlier strikes.',66,433,14,'sans','#c3d0cc')
    c.text('BBC / THE GUARDIAN  ·  3 DEC',54,460,12,'sans','#c3d0cc')
    # Climate: distinguish a monthly anomaly from the Paris long-term target.
    c.rect(654,184,338,296,'#efe0c8')
    tag(c,'02 / GLOBAL CLIMATE',674,202,RED)
    c.text('El Niño reaches',674,225,28,'serif',INK)
    c.text('record strength',674,258,28,'serif',INK)
    globe(c,929,346,43)
    c.text('+2.05°C',674,303,36,'bold',RED)
    c.text('November global warming',674,351,13,'bold',INK)
    c.text('vs. pre-industrial levels',674,370,13,'sans',INK)
    c.paragraph('UN agency: strongest El Niño since records began in 1950.',674,399,294,15,'sans',INK,20)
    source(c,'BBC / WMO  ·  MONTHLY DATA PROVISIONAL',674,460)
    # Middle tier: three distinct regions, no old disaster passed off as new.
    for x in (32,360,688): c.line(x,501,x+304,501,INK,2)
    tag(c,'03 / NEPAL',32,514)
    mountain(c,235,527)
    c.text('5,366',32,538,40,'serif',INK)
    c.text('August flood toll revised',32,590,20,'bold',INK,max_width=304)
    c.paragraph('Nearly 4,000 missing people declared dead. Families can now seek death certificates and aid.',32,620,300,16,'sans',INK,22)
    source(c,'BBC / AFP / THE GUARDIAN',32,716)
    tag(c,'04 / INDONESIA',360,514)
    dove(c,581,538)
    c.text('Papua unrest',360,537,28,'serif',INK)
    c.text('turns deadly',360,571,28,'serif',INK)
    c.paragraph('At least 38 killed amid violence linked to independence-anniversary protests, the Guardian reports.',360,620,300,16,'sans',INK,22)
    source(c,'THE GUARDIAN  ·  REPORTED TODAY',360,716)
    tag(c,'05 / G20 DIPLOMACY',688,514)
    summit(c,902,510)
    c.text('US excludes',688,537,28,'serif',INK)
    c.text('finance chiefs',688,571,28,'serif',INK)
    c.paragraph('US leaves IMF and World Bank chiefs off its summit invite list, Reuters reports, citing Bloomberg.',688,620,300,16,'sans',INK,22)
    source(c,'REUTERS / BLOOMBERG',688,716)
    # Bottom tier: technology, Africa-Europe migration and the Middle East.
    for x in (32,360,688): c.line(x,748,x+304,748,RULE,1)
    tag(c,'06 / CYBERSECURITY',32,762)
    lock(c,280,790)
    c.text('Encryption',32,786,28,'serif',INK)
    c.text('alert',32,819,28,'serif',INK)
    c.paragraph('Tech firms urge advanced encryption after an NSA warning over emerging threats.',32,863,296,16,'sans',INK,22)
    source(c,'BBC / CNBC  ·  3 DEC',32,938)
    tag(c,'07 / SENEGAL–EUROPE',360,762)
    boat(c,577,787)
    c.text('100+ feared',360,786,28,'serif',INK)
    c.text('dead at sea',360,819,28,'serif',INK)
    c.paragraph('Bargny families mourn losses on the Atlantic migrant route off Mauritania.',360,863,296,16,'sans',INK,22)
    source(c,'BBC  ·  FAMILIES INTERVIEWED TODAY',360,938)
    tag(c,'08 / SAUDI ARABIA',688,762)
    tower(c,933,790)
    c.text('Missile debris',688,786,28,'serif',INK)
    c.text('hits Riyadh',688,819,28,'serif',INK)
    c.paragraph('Four injured as debris from an intercepted Houthi missile hits an office tower, the Guardian reports.',688,863,296,16,'sans',INK,22)
    source(c,'THE GUARDIAN  ·  3 DEC',688,938)
    c.line(32,963,992,963,INK,2)
    c.text('THE DAY, NOT THE NOISE.',32,980,12,'bold',TEAL)
    c.text('Reports available 3 Dec 2026 / Figures may change / Illustrations are symbolic',343,980,12,'sans',MUTED,max_width=649)
