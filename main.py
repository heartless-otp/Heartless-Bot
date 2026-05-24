import discord
from discord.ext import commands
from discord import app_commands
import os
from flask import Flask
from threading import Thread

# ── Keep-alive pour Railway ──────────────────────────────────────────────────
app = Flask(__name__)

@app.route('/')
def home():
    return "Heartless Bot is alive!"

def run_flask():
    app.run(host='0.0.0.0', port=8080)

Thread(target=run_flask, daemon=True).start()

# ── Config bot ───────────────────────────────────────────────────────────────
intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ── IDs des rôles (à remplir avec tes vrais IDs) ─────────────────────────────
ROLES = {
    # Genre
    "Female":      1508151270958170277,  # Remplace par l'ID du rôle
    "Male":        1508151336594575522,
    "Others":   1508151473110913185,
    # Pronoms
    "She":     1508151007904006144,
    "Him":      1508151191404548227,
    "Any":         1508151521156796667,
    # Âge
    "Mineur":      1508151580053213396,
    "Majeur":      1508151643126894793,
}

# ── Emojis custom (format : <:nom:ID> ou un emoji classique) ─────────────────
EMOJIS = {
    "female":      "🌸",
    "male":        "🌊",
    "nonbinary":   "🌿",
    "genderfluid": "🎨",
    "other":       "✨",
    "she_her":     "💜",
    "he_him":      "💙",
    "they_them":   "💚",
    "she_they":    "🤍",
    "he_they":     "🖤",
    "any":         "🌈",
    "mineur":      "🔒",
    "majeur":      "🔓",
}

# ── Vues (boutons) ───────────────────────────────────────────────────────────

class GenreView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    async def toggle_role(self, interaction: discord.Interaction, role_key: str):
        guild = interaction.guild
        role = guild.get_role(ROLES[role_key])
        if role is None:
            await interaction.response.send_message("❌ Rôle introuvable. Contacte un admin.", ephemeral=True)
            return
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Rôle **{role.name}** retiré !", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Rôle **{role.name}** ajouté !", ephemeral=True)

    @discord.ui.button(label="Female", emoji="🌸", style=discord.ButtonStyle.secondary, custom_id="genre_female", row=0)
    async def female(self, interaction, button): await self.toggle_role(interaction, "female")

    @discord.ui.button(label="Male", emoji="🌊", style=discord.ButtonStyle.secondary, custom_id="genre_male", row=0)
    async def male(self, interaction, button): await self.toggle_role(interaction, "male")

    @discord.ui.button(label="Non-Binary", emoji="🌿", style=discord.ButtonStyle.secondary, custom_id="genre_nonbinary", row=1)
    async def nonbinary(self, interaction, button): await self.toggle_role(interaction, "nonbinary")

    @discord.ui.button(label="Genderfluid", emoji="🎨", style=discord.ButtonStyle.secondary, custom_id="genre_genderfluid", row=1)
    async def genderfluid(self, interaction, button): await self.toggle_role(interaction, "genderfluid")

    @discord.ui.button(label="Other", emoji="✨", style=discord.ButtonStyle.secondary, custom_id="genre_other", row=2)
    async def other(self, interaction, button): await self.toggle_role(interaction, "other")


class PronounsView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    async def toggle_role(self, interaction: discord.Interaction, role_key: str):
        guild = interaction.guild
        role = guild.get_role(ROLES[role_key])
        if role is None:
            await interaction.response.send_message("❌ Rôle introuvable. Contacte un admin.", ephemeral=True)
            return
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Rôle **{role.name}** retiré !", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Rôle **{role.name}** ajouté !", ephemeral=True)

    @discord.ui.button(label="she/her", emoji="💜", style=discord.ButtonStyle.secondary, custom_id="pronoun_she_her", row=0)
    async def she_her(self, interaction, button): await self.toggle_role(interaction, "she_her")

    @discord.ui.button(label="he/him", emoji="💙", style=discord.ButtonStyle.secondary, custom_id="pronoun_he_him", row=0)
    async def he_him(self, interaction, button): await self.toggle_role(interaction, "he_him")

    @discord.ui.button(label="they/them", emoji="💚", style=discord.ButtonStyle.secondary, custom_id="pronoun_they_them", row=1)
    async def they_them(self, interaction, button): await self.toggle_role(interaction, "they_them")

    @discord.ui.button(label="she/they", emoji="🤍", style=discord.ButtonStyle.secondary, custom_id="pronoun_she_they", row=1)
    async def she_they(self, interaction, button): await self.toggle_role(interaction, "she_they")

    @discord.ui.button(label="he/they", emoji="🖤", style=discord.ButtonStyle.secondary, custom_id="pronoun_he_they", row=2)
    async def he_they(self, interaction, button): await self.toggle_role(interaction, "he_they")

    @discord.ui.button(label="any/all", emoji="🌈", style=discord.ButtonStyle.secondary, custom_id="pronoun_any", row=2)
    async def any_all(self, interaction, button): await self.toggle_role(interaction, "any")


class AgeView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    async def toggle_role(self, interaction: discord.Interaction, role_key: str):
        guild = interaction.guild
        role = guild.get_role(ROLES[role_key])
        if role is None:
            await interaction.response.send_message("❌ Rôle introuvable. Contacte un admin.", ephemeral=True)
            return
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"Rôle **{role.name}** retiré !", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"Rôle **{role.name}** ajouté !", ephemeral=True)

    @discord.ui.button(label="Mineur", emoji="🔒", style=discord.ButtonStyle.secondary, custom_id="age_mineur", row=0)
    async def mineur(self, interaction, button): await self.toggle_role(interaction, "mineur")

    @discord.ui.button(label="Majeur", emoji="🔓", style=discord.ButtonStyle.secondary, custom_id="age_majeur", row=0)
    async def majeur(self, interaction, button): await self.toggle_role(interaction, "majeur")


# ── Commandes slash ──────────────────────────────────────────────────────────

@bot.event
async def on_ready():
    # Enregistre les vues persistantes
    bot.add_view(GenreView())
    bot.add_view(PronounsView())
    bot.add_view(AgeView())
    await bot.tree.sync()
    print(f"✅ {bot.user} est en ligne !")


@bot.tree.command(name="setup_roles", description="Envoie les panels de sélection de rôles")
@app_commands.checks.has_permissions(administrator=True)
async def setup_roles(interaction: discord.Interaction):
    await interaction.response.defer(ephemeral=True)

    # Panel Genre
    embed_genre = discord.Embed(
        title="💫 Ton genre",
        description="Clique sur un bouton pour obtenir ou retirer le rôle correspondant.\nTu peux en choisir plusieurs !",
        color=0x2b2d31
    )
    embed_genre.set_footer(text="Heartless Bot • Sélection de rôles")
    await interaction.channel.send(embed=embed_genre, view=GenreView())

    # Panel Pronoms
    embed_pronoms = discord.Embed(
        title="🏷️ Tes pronoms",
        description="Clique pour choisir tes pronoms. Plusieurs choix possibles !",
        color=0x2b2d31
    )
    embed_pronoms.set_footer(text="Heartless Bot • Sélection de rôles")
    await interaction.channel.send(embed=embed_pronoms, view=PronounsView())

    # Panel Âge
    embed_age = discord.Embed(
        title="🎂 Ton âge",
        description="Majeur ou mineur ? Un seul choix.",
        color=0x2b2d31
    )
    embed_age.set_footer(text="Heartless Bot • Sélection de rôles")
    await interaction.channel.send(embed=embed_age, view=AgeView())

    await interaction.followup.send("✅ Panels envoyés !", ephemeral=True)


# ── Lancement ────────────────────────────────────────────────────────────────
bot.run(os.environ["DISCORD_TOKEN"])
