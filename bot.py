import discord

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

# ----- Car sınıfı -----
class Car:
    def __init__(self, renk, marka):
        self.renk = renk
        self.marka = marka

    def info(self):
        return f"🚗 Bu araba {self.renk} renkli bir {self.marka}!"

# ----- Bot olayları -----
@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    # Basit selamlama işleyicisi
    if message.content.startswith('! sa'):
        await message.channel.send('as canim')

    # Yeni işleyici: /car renk marka
    if message.content.startswith('/car'):
        try:
            # Komutun parçalarını ayır
            parts = message.content.split()
            if len(parts) < 3:
                await message.channel.send("🚘 Kullanım: `/car renk marka` şeklinde olmalı!")
                return

            renk = parts[1]
            marka = parts[2]

            # Car nesnesi oluştur
            car = Car(renk, marka)

            # Bilgiyi gönder
            await message.channel.send(car.info())

        except Exception as e:
            await message.channel.send(f"Bir hata oluştu: {e}")

client.run('tokeninizi_buraya_yapıştırın')
