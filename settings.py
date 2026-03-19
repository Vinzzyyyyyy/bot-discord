#VER 1.1
#    config = await get_config_data()
#    IDCH = config[str(guild.id)]["L_Ticket"]
#    logs = bot.get_channel(IDCH)
import traceback
from discord.ext import commands
from discord.utils import get
import discord
from discord import app_commands
from time import sleep
import datetime as dt
import asyncio
import json
import random

class Confirm(discord.ui.View):
    def __init__(self):
        super().__init__()
        self.value = None
    @discord.ui.button(label='Confirm', style=discord.ButtonStyle.green)
    async def confirm(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.value = True
        self.stop()

    # This one is similar to the confirmation button except sets the inner value to `False`
    @discord.ui.button(label='Cancel', style=discord.ButtonStyle.grey)
    async def cancel(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message('Cancelled', ephemeral=True)
        self.value = False
        self.stop()


async def get_whitelist():
    with open("data/whitelist.json", 'r') as f:
        try:
            wl = json.load(f)
        except ValueError:
            wl = {}
    return wl

async def get_config_data():
    with open("data/Config.json", 'r') as f:
        try:
            config = json.load(f)
        except ValueError:
            config = {}
    return config

async def load_blacklist():
    with open("data/blacklist.json", 'r') as f:
        try:
            config = json.load(f)
        except ValueError:
            config = {}
    return config

async def view_admin(user):
    users = await get_admin_data()

    if str(user.id) in users:
        return False
    else:
        users[str(user.id)] = {}
        users[str(user.id)]["Name"] = user.name
        users[str(user.id)]["Administrator"] = 0

    with open("data/permission.json", 'w') as f:
        json.dump(users, f, indent=4)

    return True

async def get_admin_data():
    with open("data/permission.json", 'r') as f:
        try:
            users = json.load(f)
        except ValueError:
            users = {}
    return users

bot = commands.Bot(command_prefix="v!", intents=discord.Intents.all())
bot.launch_time = dt.datetime.utcnow()

#--------------------------------------------------------------------------#
async def get_code_data():
    with open("data/Code.json", 'r') as f:
        try:
            code = json.load(f)
        except ValueError:
            code = {}
    return code

async def get_robloxusrnm():
    with open("data/Roblox.json", 'r') as f:
        try:
            users = json.load(f)
        except ValueError:
            users = {}
    return users

async def get_warn(user):
    users = await warn_json()

    if str(user.id) in users:
        return False
    else:
      users[str(user.id)] = {}
      users[str(user.id)]["Name"] = user.name
      users[str(user.id)]["TotalWarn"] = 0
      users[str(user.id)]["LastReason"] = "-"
      
    with open("data/warnings.json", 'w') as f:
        json.dump(users, f, indent=4)

    return True

async def warn_json():
    with open("data/warnings.json", 'r') as f:
        try:
            users = json.load(f)
        except ValueError:
            users = {}
    return users

async def load_verify():
    with open("Verification/verify.json", 'r') as f:
        try:
            users = json.load(f)
        except ValueError:
            users = {}
    return users
#--------------------------------# Color #---------------------------------#
async def open_user(user):
    users = await get_token()

    if str(user.id) in users:
        return False
    else:
        users[str(user.id)] = {}
        users[str(user.id)]["Name"] = user.name
        users[str(user.id)]["RoleAdd"] = "0"
        users[str(user.id)]["RoleIDAdd"] = 0
        users[str(user.id)]["RoleRemove"] = "0"
        users[str(user.id)]["RoleIDRemove"] = 0

    with open("data/RoleDatabase.json", 'w') as f:
        json.dump(users, f, indent=4)

    return True


async def get_token():
    with open("data/RoleDatabase.json", 'r') as f:
        try:
            users = json.load(f)
        except ValueError:
            users = {}
    return users


RedColor = 0xFF0000
BoostColor = 0xFE88FF
WarningColor = 0xFFA600
GreenColor = 0x008525
BlueColor = 0x0089ff
#------------------------------# ID & ROLES #------------------------------#

VINNID = 863635169021919252

#-------------------------------# Bot Info #-------------------------------#\


@bot.tree.error
async def on_app_command_error(interaction:discord.Interaction, error:app_commands.AppCommandError):
    if isinstance(error, app_commands.CommandOnCooldown):
        await interaction.response.send_message(f"Wait For {error.retry_after} Seconds!", ephemeral=True)
#--------------------------------# TOKEN #---------------------------------#


MAINBOTSSR = 'OTgyNDM1MDM3ODA0OTA4NTQ0.GmuPYv.ZEmZKio4LdM2tBuB-GSFpyCsNNwo1UHB5yuNoE'

#-----------------------------# VERIFICATION #-----------------------------#

