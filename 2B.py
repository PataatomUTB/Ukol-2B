#Magician
# konfigurace
kostkaX, kostkaY = 197, 39  # Pozice první kostky v řadě
vezX, vezY = 219, -1        # Pozice věže
z_podlaha = -50.5           # Zvýšeno o 2 mm (původně -52.5)
z_bezpecna = 60             # Výška pro přejezdy
vyska_kostky = 25           # Výška jedné kostky
pocet_kostek = 4
cekani = 500
rozestupY = 27              # Mezera mezi kostkami v řadě

dType.SetPTPCommonParams(api, 30, 30, isQueued=1)

# Postavení věže
for i in range(pocet_kostek):
    z_aktualni_kostky = z_podlaha + (i * vyska_kostky)
    targetY = kostkaY + (i * rozestupY)

    # Sebrání z řady
    dType.SetPTPCmd(api, 1, kostkaX, targetY, z_bezpecna, 0, isQueued=1)
    dType.SetPTPCmd(api, 1, kostkaX, targetY, z_podlaha, 0, isQueued=1)
    dType.SetEndEffectorSuctionCup(api, 1, 1, isQueued=1)
    dType.SetWAITCmd(api, cekani, isQueued=1)
    dType.SetPTPCmd(api, 1, kostkaX, targetY, z_bezpecna, 0, isQueued=1)

    # Stavba věže
    dType.SetPTPCmd(api, 1, vezX, vezY, z_bezpecna, 0, isQueued=1)
    dType.SetPTPCmd(api, 1, vezX, vezY, z_aktualni_kostky, 0, isQueued=1)
    dType.SetEndEffectorSuctionCup(api, 1, 0, isQueued=1)
    dType.SetWAITCmd(api, cekani, isQueued=1)
    dType.SetPTPCmd(api, 1, vezX, vezY, z_bezpecna, 0, isQueued=1)

# Rozebrání věže
for i in reversed(range(pocet_kostek)):
    z_aktualni_kostky = z_podlaha + (i * vyska_kostky)
    targetY = kostkaY + (i * rozestupY)

    # Sebrání z věže
    dType.SetPTPCmd(api, 1, vezX, vezY, z_bezpecna, 0, isQueued=1)
    dType.SetPTPCmd(api, 1, vezX, vezY, z_aktualni_kostky, 0, isQueued=1)
    dType.SetEndEffectorSuctionCup(api, 1, 1, isQueued=1)
    dType.SetWAITCmd(api, cekani, isQueued=1)
    dType.SetPTPCmd(api, 1, vezX, vezY, z_bezpecna, 0, isQueued=1)

    # Položení do řady
    dType.SetPTPCmd(api, 1, kostkaX, targetY, z_bezpecna, 0, isQueued=1)
    dType.SetPTPCmd(api, 1, kostkaX, targetY, z_podlaha, 0, isQueued=1)
    dType.SetEndEffectorSuctionCup(api, 1, 0, isQueued=1)
    dType.SetWAITCmd(api, cekani, isQueued=1)
    dType.SetPTPCmd(api, 1, kostkaX, targetY, z_bezpecna, 0, isQueued=1)

# Návrat do výchozí pozice
dType.SetPTPCmd(api, 1, 209, 1, z_bezpecna, 0, isQueued=1)
