import discord
from discord.ext import commands
from discord import app_commands
import os
from flask import Flask
from threading import Thread

# ── Keep-alive ───────────────────────────────────────────────────────────────
app = Flask(__name__)

@app.route('/')
def home():
    return "Heartless Bot is alive!"

Thread(target=lambda: app.run(host='0.0.0.0', port=8080), daemon=True).start()

# ── Config bot ───────────────────────────────────────────────────────────────
intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ── IDs des rôles ─────────────────────────────────────────────────────────────
ROLES = {
    # Genre
    "Female":  1508151270958170277,
    "Male":    1508151336594575522,
    "Others":  1508151473110913185,
    # Pronoms
    "She":     1508151007904006144,
    "Him":     1508151191404548227,
    "Any":     1508151521156796667,
    # Âge
    "Mineur":  1508151580053213396,
    "Majeur":  1508151643126894793,
}

# ── Select Menus ─────────────────────────────────────────────────────────────

class GenreSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Female",  emoji="🌸", value="Female"),
            discord.SelectOption(label="Male",    emoji="🌊", value="Male"),
            discord.SelectOption(label="Others",  emoji="✨", value="Others"),
        ]
        super().__init__(placeholder="Sélectionne ton genre", options=options, custom_id="select_genre", min_values=1, max_values=3)

    async def callback(self, interaction: discord.Interaction):
        all_keys = ["Female", "Male", "Others"]
        for key in all_keys:
            role = interaction.guild.get_role(ROLES[key])
            if role and role in interaction.user.roles:
                await interaction.user.remove_roles(role)
        for key in self.values:
            role = interaction.guild.get_role(ROLES[key])
            if role:
                await interaction.user.add_roles(role)
        await interaction.response.send_message("✅ Genre mis à jour !", ephemeral=True)


class PronounsSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="She",  emoji="💜", value="She"),
            discord.SelectOption(label="Him",  emoji="💙", value="Him"),
            discord.SelectOption(label="Any",  emoji="🌈", value="Any"),
        ]
        super().__init__(placeholder="Sélectionne tes pronoms", options=options, custom_id="select_pronouns", min_values=1, max_values=3)

    async def callback(self, interaction: discord.Interaction):
        all_keys = ["She", "Him", "Any"]
        for key in all_keys:
            role = interaction.guild.get_role(ROLES[key])
            if role and role in interaction.user.roles:
                await interaction.user.remove_roles(role)
        for key in self.values:
            role = interaction.guild.get_role(ROLES[key])
            if role:
                await interaction.user.add_roles(role)
        await interaction.response.send_message("✅ Pronoms mis à jour !", ephemeral=True)


class AgeSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Mineur", emoji="🔒", value="Mineur"),
            discord.SelectOption(label="Majeur", emoji="🔓", value="Majeur"),
        ]
        super().__init__(placeholder="Sélectionne ton âge", options=options, custom_id="select_age", min_values=1, max_values=1)

    async def callback(self, interaction: discord.Interaction):
        for key in ["Mineur", "Majeur"]:
            role = interaction.guild.get_role(ROLES[key])
            if role and role in interaction.user.roles:
                await interaction.user.remove_roles(role)
        role = interaction.guild.get_role(ROLES[self.values[0]])
        if role:
            await interaction.user.add_roles(role)
        await interaction.response.send_message("✅ Âge mis à jour !", ephemeral=True)


# ── Vues persistantes ─────────────────────────────────────────────────────────

class GenreView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(GenreSelect())

class PronounsView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(PronounsSelect())

class AgeView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(AgeSelect())


# ── Events & commandes ────────────────────────────────────────────────────────

@bot.event
async def on_ready():
    bot.add_view(GenreView())
    bot.add_view(PronounsView())
    bot.add_view(AgeView())
    await bot.tree.sync()
    print(f"✅ {bot.user} est en ligne !")


@bot.tree.command(name="setup_roles", description="Envoie les panels de sélection de rôles")
@app_commands.checks.has_permissions(administrator=True)
async def setup_roles(interaction: discord.Interaction):
    await interaction.response.defer(ephemeral=True)

    await interaction.channel.send(embed=discord.Embed(title="♂️ ➜ Ton genre", color=0x2b2d31), view=GenreView())
    await interaction.channel.send(embed=discord.Embed(title="🏷️ ➜ Tes pronoms", color=0x2b2d31), view=PronounsView())
    await interaction.channel.send(embed=discord.Embed(title="🎂 ➜ Ton âge", color=0x2b2d31), view=AgeView())

    await interaction.followup.send("✅ Panels envoyés !", ephemeral=True)


# ── Lancement ─────────────────────────────────────────────────────────────────
bot.run(os.environ["DISCORD_TOKEN"])

