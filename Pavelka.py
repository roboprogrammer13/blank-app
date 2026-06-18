import pygame
import random
import sys

# Inicializace
pygame.init()
SIRKA, VYSKA = 800, 600
screen = pygame.display.set_mode((SIRKA, VYSKA))
pygame.display.set_caption("Skákající kolečko (Flappy styl)")

# Barvy
BILA = (255, 255, 255)
CERNA = (0, 0, 0)
MODRA = (50, 150, 255)
ZELENA = (50, 200, 50)
CERVENA = (255, 50, 50)

# Písma
font_velky = pygame.font.Font(None, 100)
font_maly = pygame.font.Font(None, 40)

clock = pygame.time.Clock()

# Nastavení fyziky
kolecko_x = 150
kolecko_r = 20
gravitace = 0.5
sila_skoku = -8
rychlost_steny = 5
sirka_steny = 70


# Funkce pro reset hry do základního stavu
def reset_hry():
    kolecko_y = VYSKA // 2
    rychlost = 0
    skore = 0
    # Seznam překážek: každá stěna má svou X pozici, výšku horní stěny a velikost mezery
    steny = [{'x': 800, 'horni_vyska': random.randint(100, 350), 'mezera': 180}]
    return kolecko_y, rychlost, skore, steny


# Načtení počátečního stavu
kolecko_y, rychlost, skore, steny = reset_hry()
konec_hry = False

# Hlavní herní smyčka
bezi = True
while bezi:
    screen.fill(BILA)

    # Zpracování událostí (klikání atd.)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            bezi = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if konec_hry:
                # Pokud je konec, kliknutím hru restartujeme
                kolecko_y, rychlost, skore, steny = reset_hry()
                konec_hry = False
            else:
                # Kolečko vyskočí
                rychlost = sila_skoku

    if not konec_hry:
        # Fyzika kolečka
        rychlost += gravitace
        kolecko_y += rychlost

        # Přidávání nových stěn, když je ta poslední už dost daleko
        if steny[-1]['x'] < 450:
            steny.append({'x': 800, 'horni_vyska': random.randint(100, 350), 'mezera': 160})

        # Pomocný obdélník pro kolečko (kvůli detekci nárazu)
        rect_kolecka = pygame.Rect(kolecko_x - kolecko_r, kolecko_y - kolecko_r, kolecko_r * 2, kolecko_r * 2)

        for stena in steny:
            # Pohyb stěny doleva
            stena['x'] -= rychlost_steny

            # Vytvoření obdélníků pro horní a dolní část stěny
            rect_horni = pygame.Rect(stena['x'], 0, sirka_steny, stena['horni_vyska'])
            rect_dolni = pygame.Rect(stena['x'], stena['horni_vyska'] + stena['mezera'], sirka_steny, VYSKA)

            # Vykreslení stěn
            pygame.draw.rect(screen, ZELENA, rect_horni)
            pygame.draw.rect(screen, ZELENA, rect_dolni)
            pygame.draw.rect(screen, CERNA, rect_horni, 2)  # Černý obrys
            pygame.draw.rect(screen, CERNA, rect_dolni, 2)  # Černý obrys

            # Detekce nárazu kolečka do stěny
            if rect_kolecka.colliderect(rect_horni) or rect_kolecka.colliderect(rect_dolni):
                konec_hry = True

            # Přidání bodu (když stěna mine kolečko)
            if stena['x'] == kolecko_x:
                skore += 1

        # Odstranění starých stěn, které už odjely z obrazovky
        if steny[0]['x'] < -100:
            steny.pop(0)

        # Náraz do stropu nebo do podlahy
        if kolecko_y - kolecko_r <= 0 or kolecko_y + kolecko_r >= VYSKA:
            konec_hry = True

    else:
        # Vykreslení zmrazené obrazovky po smrti
        for stena in steny:
            rect_horni = pygame.Rect(stena['x'], 0, sirka_steny, stena['horni_vyska'])
            rect_dolni = pygame.Rect(stena['x'], stena['horni_vyska'] + stena['mezera'], sirka_steny, VYSKA)
            pygame.draw.rect(screen, ZELENA, rect_horni)
            pygame.draw.rect(screen, ZELENA, rect_dolni)
            pygame.draw.rect(screen, CERNA, rect_horni, 2)
            pygame.draw.rect(screen, CERNA, rect_dolni, 2)

        # Nápis Konec hry
        text_konec = font_velky.render("KONEC HRY", True, CERVENA)
        screen.blit(text_konec, (200, 200))
        text_restart = font_maly.render("Klikni myší pro novou hru", True, CERNA)
        screen.blit(text_restart, (230, 280))

    # Vykreslení kolečka
    pygame.draw.circle(screen, MODRA, (int(kolecko_x), int(kolecko_y)), kolecko_r)
    pygame.draw.circle(screen, CERNA, (int(kolecko_x), int(kolecko_y)), kolecko_r, 3)  # Obrys

    # Vykreslení aktuálního skóre nahoře uprostřed
    text_skore = font_velky.render(str(skore), True, CERNA)
    screen.blit(text_skore, (SIRKA // 2 - 20, 50))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()