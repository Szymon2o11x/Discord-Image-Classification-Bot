from unittest import result

from flask import ctx

import discord
from discord.ext import commands
import model 
from model import detect 
from PIL import Image


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Cześć! Jestem botem, {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def detect(ctx):
    attachments = ctx.message.attachments #(attachment1, attachment2, ...)
    #[] - False
    #(attachment1, attachment2, ...) - True
    if attachments:
        for attachment in attachments:
            file_name = attachment.filename
            await attachment.save(file_name)
            await ctx.send('Zapisano plik')

            result, confidence = model.detect(Image.open(file_name))

            if confidence < 0.80:
                print("[==============================]")
                print("Nie wykryto klasy lub zdjęcie ma złą jakość.")
                print(f"Wynik detekcji: {result}")
                print(f"Pewność rozpoznania: {confidence * 100:.2f}%")
                print("[==============================]")

                await ctx.send("Nie wykryto klasy lub zdjęcie ma złą jakość.")

            else:
                print("[==============================]")
                print(f"Wynik detekcji: {result}")
                print(f"Pewność rozpoznania: {confidence * 100:.2f}%")
                print("[==============================]")

                await ctx.send(
                    f'Wynik detekcji: {result}\n'
                    f'Pewność rozpoznania: {confidence * 100:.2f}%'
                )

                # Informacje o segregacji odpadów
                if result.lower() == "bio":
                    await ctx.send("Jak segregować?\n"
                                   "Wyrzucaj resztki owoców i warzyw, obierki, fusy z kawy i herbaty, skorupki jaj oraz zwiędłe kwiaty.\n"
                                   "Nie wrzucaj mięsa, kości, tłuszczu, oleju ani odchodów zwierząt.\n\n"
                                   "Ciekawostki:\n"
                                   "Odpady BIO mogą zostać przekształcone w naturalny kompost.\n"
                                   "Kompost dostarcza glebie składników odżywczych.\n"
                                   "Dżdżownice pomagają rozkładać materię organiczną.")

                elif result.lower() == "metal":
                    await ctx.send("Jak segregować?\n"
                                   "Wyrzucaj puszki po napojach i konserwach, aluminiowe tacki, folię aluminiową, metalowe kapsle i zakrętki.\n"
                                   "Nie wrzucaj baterii, akumulatorów, sprzętu elektronicznego ani puszek po farbach i lakierach.\n\n"
                                   "Ciekawostki:\n"
                                   "Aluminium można wielokrotnie przetwarzać.\n"
                                   "Recykling aluminium wymaga znacznie mniej energii niż produkcja z rudy.\n"
                                   "Z odzyskanego metalu można produkować nowe puszki i opakowania.")

                elif result.lower() == "paper":
                    await ctx.send("Jak segregować?\n"
                                   "Wyrzucaj gazety, czasopisma, książki, zeszyty, kartony, tekturę i papier biurowy.\n"
                                   "Nie wrzucaj papieru mokrego, zatłuszczonego, mocno zabrudzonego ani powlekanego folią.\n\n"
                                   "Ciekawostki:\n"
                                   "Papier można przetwarzać kilka razy.\n"
                                   "Recykling papieru ogranicza zużycie drewna i wody.\n"
                                   "Ze starych gazet można wyprodukować nowy papier.")

                elif result.lower() == "plastic":
                    await ctx.send("Jak segregować?\n"
                                   "Wyrzucaj plastikowe butelki, opakowania po produktach spożywczych, folie, reklamówki i plastikowe zakrętki.\n"
                                   "Nie wrzucaj baterii, zabawek, sprzętu elektronicznego ani opakowań zawierających niebezpieczne substancje.\n"
                                   "Opakowania opróżnij, a butelki zgnieć.\n\n"
                                   "Ciekawostki:\n"
                                   "Plastik może rozkładać się w środowisku przez bardzo długi czas.\n"
                                   "Z przetworzonego plastiku można produkować nowe przedmioty i włókna do ubrań.\n"
                                   "Segregacja plastiku pomaga ograniczać ilość odpadów w środowisku.")

                elif result.lower() == "glass":
                    await ctx.send("Jak segregować?\n"
                                   "Wyrzucaj szklane butelki po napojach, słoiki po żywności i szklane opakowania po kosmetykach.\n"
                                   "Nie wrzucaj luster, szyb okiennych, żarówek, porcelany, ceramiki ani szkła żaroodpornego.\n"
                                   "Opakowania wystarczy opróżnić, nie trzeba ich dokładnie myć.\n\n"
                                   "Ciekawostki:\n"
                                   "Szkło opakowaniowe można przetwarzać wielokrotnie bez utraty podstawowych właściwości.\n"
                                   "Ze starych butelek i słoików mogą powstać nowe opakowania szklane.\n"
                                   "Recykling szkła pozwala oszczędzać surowce naturalne i energię.")

                elif result.lower() == "carton":
                    await ctx.send("Jak segregować?\n"
                                   "Wyrzucaj kartony po mleku, sokach i innych napojach.\n"
                                   "Przed wyrzuceniem opróżnij opakowanie i najlepiej je zgnieć.\n"
                                   "Kartony po napojach wrzucaj do żółtego pojemnika na metale i tworzywa sztuczne, a nie do papieru.\n\n"
                                   "Ciekawostki:\n"
                                   "Kartony po napojach są opakowaniami wielomateriałowymi.\n"
                                   "Składają się głównie z papieru, ale zawierają też warstwy plastiku, a niektóre również aluminium.\n"
                                   "Podczas recyklingu można odzyskać z nich papierowe włókna.")

    else:
        await ctx.send('Brak załącznika lub zły format')



bot.run("ur token but not the pirate token from fortnite")