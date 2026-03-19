import discord
from discord import app_commands, ui
from discord.ext import commands
import json
import random
import os
from supabase import create_client, Client
from settings import *

# --- CONFIGURATION (CONSTANTS) ---
ROLE_VERIFIED = 1365625711918055455  
CHANNEL_LOG_VERIFY = 1360216572333129869  

# --- KONFIGURASI SUPABASE ---
url: str = "https://ydnaqkpkmgsjiokznysn.supabase.co"
key: str = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InlkbmFxa3BrbWdzamlva3pueXNuIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzM1NjQ2MzcsImV4cCI6MjA4OTE0MDYzN30.qSrp_ACQF_elww4FEVjHGOq9FKGkyZENeMkSNxlV6Zs"
supabase: Client = create_client(url, key)

async def load_verify():
    if not os.path.exists("Verification/verify.json"):
        os.makedirs("Verification", exist_ok=True)
        with open("Verification/verify.json", 'w') as f:
            json.dump({}, f)
    with open("Verification/verify.json", 'r') as f:
        return json.load(f)

# --- MODAL: INPUT VERIFIKASI ---
class Verify(discord.ui.Modal, title="Enter Your Verification Number"):
    verify_input = discord.ui.TextInput(
        style=discord.TextStyle.short,
        label="Verify Code",
        min_length=6,
        max_length=6,
        required=True,
        placeholder="000000"
    )
    
    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        users = await load_verify()
        user_id = str(interaction.user.id)
        
        if user_id in users and int(self.verify_input.value) == users[user_id]["Code"]:
            role = interaction.guild.get_role(ROLE_VERIFIED)
            if role and role not in interaction.user.roles:
                await interaction.user.add_roles(role)
                users[user_id]["Status"] = 1
                with open("Verification/verify.json", 'w') as f:
                    json.dump(users, f, indent=4)
                em = discord.Embed(title="Verification Success", color=GreenColor)
                em.add_field(name="", value="You've Been Successfully Verified!")
                await interaction.followup.send(embed=em, ephemeral=True)
                
                log_channel = bot.get_channel(CHANNEL_LOG_VERIFY)
                if log_channel:
                    em_log = discord.Embed(title="Verification", color=GreenColor)
                    em_log.add_field(name="", value=f"{interaction.user.mention} Berhasil Terverifikasi")
                    await log_channel.send(embed=em_log)
            else:
                await interaction.followup.send("You're already verified!", ephemeral=True)
        else:
            await interaction.followup.send("Code doesn't match!", ephemeral=True)

# --- MODAL: INPUT ROBLOX ---
class RobloxRegistration(discord.ui.Modal, title="Roblox Username Registration"):
    roblox_user = discord.ui.TextInput(
        label="Username Roblox",
        placeholder="Input your roblox username...",
        min_length=3,
        max_length=20,
        required=True
    )

    async def on_submit(self, interaction: discord.Interaction):
        # Kita tidak defer di sini agar bisa send modal
        admin_channel = bot.get_channel(CHANNEL_LOG_VERIFY) 
        
        em = discord.Embed(title="🚀 Roblox Request", color=BlueColor)
        em.add_field(name="User Discord", value=interaction.user.mention, inline=False)
        em.add_field(name="Username Roblox", value=self.roblox_user.value, inline=False)
        em.set_footer(text=f"ID: {interaction.user.id}")
        
        # Kirim dengan View yang punya target data
        view = AdminRobloxApprove(interaction.user.id, self.roblox_user.value)
        if admin_channel:
            await admin_channel.send(embed=em, view=view)
            await interaction.response.send_message(f"Request for `{self.roblox_user.value}` sent to admins!", ephemeral=True)
        else:
            await interaction.response.send_message("Log channel not found!", ephemeral=True)

# --- VIEW: APPROVAL ADMIN (PERSISTENT) ---
class AdminRobloxApprove(discord.ui.View):
    def __init__(self, target_user_id=None, roblox_name=None):
        super().__init__(timeout=None) # WAJIB None agar tidak expire
        self.target_user_id = target_user_id
        self.roblox_name = roblox_name

    @discord.ui.button(label="Approve", style=discord.ButtonStyle.success, custom_id="approve_rbx_persistent")
    async def approve(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(ephemeral=True)
        users_admin = await get_admin_data()
        
        if users_admin.get(str(interaction.user.id), {}).get("Administrator") == 1:
            if self.target_user_id is None:
                embed = interaction.message.embeds[0]
                self.target_user_id = embed.footer.text.replace("ID: ", "")
                self.roblox_name = embed.fields[1].value

            try:
                supabase.table("roblox_users").upsert({
                    "discord_id": str(self.target_user_id),
                    "roblox_username": self.roblox_name,
                    "status": "approved"
                }).execute()

                await interaction.followup.send(f"✅ Approved By <@{self.target_user_id}>", ephemeral=False)
            except Exception as e:
                await interaction.followup.send(f"DB Error: {e}", ephemeral=True)
        else:
            await interaction.followup.send("No Permission!", ephemeral=True)

    @discord.ui.button(label="Deny", style=discord.ButtonStyle.danger, custom_id="deny_rbx_persistent")
    async def deny(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(ephemeral=True)
        users_admin = await get_admin_data()
        if users_admin.get(str(interaction.user.id), {}).get("Administrator") == 1:
            await interaction.followup.send(f"Request Denied By <@{self.target_user_id}>.", ephemeral=True)
        else:
            await interaction.followup.send("No Permission!", ephemeral=True)

# --- VIEW: TOMBOL VERIFIKASI (PERSISTENT) ---
# class Verification(discord.ui.View):
#     def __init__(self):
#         super().__init__(timeout=None)

#     @discord.ui.button(label="Get Code", custom_id="gc_persistent", style=discord.ButtonStyle.blurple)
#     async def get_code(self, interaction: discord.Interaction, button):
#         users = await load_verify()
#         code = random.randint(111111, 999999)
#         await interaction.response.defer(ephemeral=True)
        
#         if ROLE_VERIFIED not in [y.id for y in interaction.user.roles]:
#             users[str(interaction.user.id)] = {"Username": str(interaction.user), "Code": code, "Status": 0}
#             with open("Verification/verify.json", 'w') as f:
#                 json.dump(users, f, indent=4)
#             try:
#                 em = discord.Embed(title="Verification", description=f"Your Code: **{code}**", color=GreenColor)
#                 await interaction.user.send(embed=em)
#                 await interaction.followup.send("Check DMs!", ephemeral=True)
#             except:
#                 await interaction.followup.send("Open your DMs!", ephemeral=True)
#         else:
#             await interaction.followup.send("Already verified!", ephemeral=True)

#     @discord.ui.button(label="Verify", custom_id="verify_modal_persistent", style=discord.ButtonStyle.success)
#     async def verify_now(self, interaction, button):
#         await interaction.response.send_modal(Verify())

class Verification(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Register Roblox Username", custom_id="verify_modal_persistent", style=discord.ButtonStyle.success)
    async def verify_now(self, interaction, button):
        await interaction.response.defer(ephemeral=True)
        
        if ROLE_VERIFIED not in [y.id for y in interaction.user.roles]: 
            await interaction.response.send_modal(Verify())
        else:
            await interaction.followup.send("Already verified!", ephemeral=True)
        

# --- COMMANDS ---
@bot.tree.command(name="verification", description="Verification System Setup")
@app_commands.choices(choice=[
    app_commands.Choice(name="Setup", value="setup"),
    app_commands.Choice(name="Update", value="update")])
async def verification(interaction: discord.Interaction, choice: str, message_id: str = None):
    await interaction.response.defer(ephemeral=True)
    users_admin = await get_admin_data()
    
    if users_admin.get(str(interaction.user.id), {}).get("Administrator") == 1:
        em = discord.Embed(title="Verification", color=BlueColor)
        em.add_field(name="", value="Click Button Below To Verify!")
        em.set_thumbnail(url=f"{interaction.guild.icon.url if interaction.guild.icon else ''}")

        if choice == "setup":
            await interaction.channel.send(embed=em, view=Verification())
            await interaction.followup.send("Successfully Sent!", ephemeral=True)
        elif choice == "update" and message_id:
            msg = await interaction.channel.fetch_message(int(message_id))
            await msg.edit(embed=em, view=Verification())
            await interaction.followup.send("Successfully Updated!", ephemeral=True)
    else:
        await interaction.followup.send("No Permission!", ephemeral=True)

@bot.tree.command(name="add-roblox", description="Register Roblox")
async def add_roblox(interaction: discord.Interaction):
    if ROLE_VERIFIED in [y.id for y in interaction.user.roles]:
        await interaction.response.send_modal(RobloxRegistration())
    else:
        await interaction.response.send_message("Verify first!", ephemeral=True)