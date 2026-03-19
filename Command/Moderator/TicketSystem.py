import discord
import json
from settings import *

import asyncio
from discord.ui import Button, button, View

class CloseReason(discord.ui.Modal, title="Ticket Close Panel"):
    reason = discord.ui.TextInput(
        style=discord.TextStyle.long,
        label="Reason",
        required=True,
        placeholder="Reason Close The Ticket?"
    )
    async def on_submit(self, interaction: discord.Interaction):
        print('Execute Closed Ticket With Reason Script')
        await asyncio.sleep(3)
        config = await get_config_data()
        category: discord.CategoryChannel = discord.utils.get(interaction.guild.categories, id = config["C_Ticket_Close"])
        TICKET_HANDLER : discord.Role = interaction.guild.get_role(config["TicketHandler"])
        overwrites = {
            interaction.guild.default_role: discord.PermissionOverwrite(read_messages=False),
            TICKET_HANDLER: discord.PermissionOverwrite(read_messages=True, send_messages=True, manage_messages=True)}
        
        await send_log(
            title="Ticket Closed",
            description=f"Closed by {interaction.user.mention}\nTicket: {interaction.channel.mention}\nReason: {self.reason.value}",
            color=RedColor,
            guild=interaction.guild)
        
        await interaction.channel.edit(category=category, overwrites=overwrites)
        em = discord.Embed(title="Ticket Closed!", color=RedColor)
        em.add_field(name="Closed By", value=f"{interaction.user.mention}", inline=False)
        em.add_field(name="Reason", value=f"{self.reason.value}", inline=False)
        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
        await interaction.channel.send(embed=em, view = TrashButton() )
        print(f"-> [Ticket] Closed Ticket ChannelID: {interaction.channel.id} | Request: {interaction.user} | UserID: {interaction.user.id}")
        
        ticket_json[str(interaction.channel.id)] = {}
        ticket_json[str(interaction.channel.id)]['User'] = f"{interaction.channel.name}"
        ticket_json[str(interaction.channel.id)]['Status'] = "Ticket Closed"
        ticket_json[str(interaction.channel.id)]['TicketOption'] = "Report Ticket"
        ticket_json[str(interaction.channel.id)]['ClosedBy'] = f"{interaction.user.id}"
        with open('data/Ticket.json','w+') as f:
            json.dump(ticket_json, f, indent=4)

with open('data/Ticket.json', encoding='utf-8') as f:
  try:
    ticket_json = json.load(f)
  except ValueError:
    ticket_json = {}

async def send_log(title: str, guild: discord.Guild, description: str, color: discord.Color):
    config = await get_config_data()
    IDCH = config["L_Ticket"]
    logs = bot.get_channel(IDCH)
    embed = discord.Embed(
        title=title,
        description=description,
        color=color
    )
    await logs.send(embed=embed)

class CreateTicketClose(View):
    def __init__(self):
        super().__init__(timeout=None)
    
    @button(label="Create Ticket",style=discord.ButtonStyle.blurple, emoji="🎫",custom_id="c1", disabled=True)
    async def button1(self, interaction: discord.Interaction, button: Button):
        await interaction.response.defer(ephemeral=True)
    @button(label="Report Ticket",style=discord.ButtonStyle.blurple, emoji="🎫",custom_id="c2", disabled=True)
    async def button2(self, interaction: discord.Interaction, button: Button):
        await interaction.response.defer(ephemeral=True)
class CreateTicket(View):
    def __init__(self):
        super().__init__(timeout=None)
    
    @button(label="Support Ticket",style=discord.ButtonStyle.blurple, emoji="🎫",custom_id="support")
    async def button1(self, interaction: discord.Interaction, button: Button):
        await interaction.response.defer(ephemeral=True)
        config = await get_config_data()
        category: discord.CategoryChannel = discord.utils.get(interaction.guild.categories, id=config["C_Ticket_Open"])
        for ch in category.text_channels:
            if ch.name == f"{interaction.user}":
                await interaction.followup.send("You already have a ticket in {0}".format(ch.mention), ephemeral=True)
                return

        TICKET_HANDLER : discord.Role = interaction.guild.get_role(config["TicketHandler"])
        overwrites = {
            interaction.guild.default_role: discord.PermissionOverwrite(read_messages=False),
            TICKET_HANDLER: discord.PermissionOverwrite(read_messages=True, send_messages=True, manage_messages=True),
            interaction.user: discord.PermissionOverwrite(read_messages = True, send_messages=True)}
        channel = await category.create_text_channel(
            name=str(interaction.user),
            overwrites=overwrites
        )
        ticket_json[str(interaction.user.id)] = {}
        ticket_json[str(interaction.user.id)]['User'] = f"{interaction.user.name}"
        ticket_json[str(interaction.user.id)]['Status'] = "Create Ticket"
        ticket_json[str(interaction.user.id)]['TicketOption'] = "Suport Ticket"
        with open('data/Ticket.json','w+') as f:
            json.dump(ticket_json, f, indent=4)

        print(f"-> [Ticket] Create New Ticket ChannelID: {channel.id} | User: {interaction.user} | UserID: {interaction.user.id}")
        em = discord.Embed(title=f"Ticket System || {ticket_json[str(interaction.user.id)]['TicketOption']}", description="Don't ping a staff member, they will be here soon. \n Explain What Do You Want To Create Ticket?", color=BlueColor)
        await channel.send(f"**SUPPORT TICKET**\nBy {interaction.user.mention}\n<@&1337327252089864224>",
            embed=em, view = CloseButton()
        )
        await interaction.followup.send(
            embed=discord.Embed(
                title="Ticket Created!",
                description=f"{channel.mention}",
                color = GreenColor),
            ephemeral=True
        )

        await send_log(
            title=f"Ticket Has Created || {ticket_json[str(interaction.user.id)]['TicketOption']}",
            description="Created by {0}".format(interaction.user.mention),
            color=GreenColor,
            guild=interaction.guild
        )
    @button(label="Report Ticket",style=discord.ButtonStyle.blurple, emoji="🎫",custom_id="report")
    async def button2(self, interaction: discord.Interaction, button: Button):
        await interaction.response.defer(ephemeral=True)
        config = await get_config_data()
        category: discord.CategoryChannel = discord.utils.get(interaction.guild.categories, id=config["C_Ticket_Open"])
        for ch in category.text_channels:
            if ch.name == f"{interaction.user}":
                await interaction.followup.send("You already have a ticket in {0}".format(ch.mention), ephemeral=True)
                return

        TICKET_HANDLER : discord.Role = interaction.guild.get_role(config["TicketHandler"])
        overwrites = {
            interaction.guild.default_role: discord.PermissionOverwrite(read_messages=False),
            TICKET_HANDLER: discord.PermissionOverwrite(read_messages=True, send_messages=True, manage_messages=True),
            interaction.user: discord.PermissionOverwrite(read_messages = True, send_messages=True)}
        channel = await category.create_text_channel(
            name=str(interaction.user),
            overwrites=overwrites
        )
        ticket_json[str(interaction.channel.id)] = {}
        ticket_json[str(interaction.channel.id)]['User'] = f"{interaction.user.name}"
        ticket_json[str(interaction.channel.id)]['Status'] = "Create Ticket"
        ticket_json[str(interaction.channel.id)]['TicketOption'] = "Report Ticket"
        ticket_json[str(interaction.channel.id)]['ClosedBy'] = "-"
        ticket_json[str(interaction.channel.id)]['DeletedBy'] = "-"
        with open('data/Ticket.json','w+') as f:
            json.dump(ticket_json, f, indent=4)

        print(f"-> [Ticket] Create New Ticket ChannelID: {channel.id} | User: {interaction.user} | UserID: {interaction.user.id}")
        em = discord.Embed(title=f"Ticket System || {ticket_json[str(interaction.channel.id)]['TicketOption']}", description="Don't ping a staff member, they will be here soon. \n Explain What Do You Want To Create Ticket?", color=BlueColor)
        await channel.send(f"**TICKET REPORT**\nBy {interaction.user.mention}\n<@&1337327252089864224>",
            embed=em, view = CloseButton()
        )
        await interaction.followup.send(
            embed=discord.Embed(
                title="Ticket Created!",
                description=f"{channel.mention}",
                color = GreenColor),
            ephemeral=True
        )

        await send_log(
            title=f"Ticket Has Created || {ticket_json[str(interaction.channel.id)]['TicketOption']}",
            description="Created by {0}".format(interaction.user.mention),
            color=GreenColor,
            guild=interaction.guild
        )
class CloseButton(View):
    def __init__(self):
        super().__init__(timeout=None)
    
    @button(label="Close Ticket With Reason",style=discord.ButtonStyle.primary,custom_id="ctwreason",emoji="🔒")
    async def closereason(self, interaction: discord.Interaction, button: Button):
        if 1337327252089864224 in [y.id for y in interaction.user.roles]:
            Modal = CloseReason()
            Modal.user = interaction.user
            await interaction.response.send_modal(Modal)
        else:
            await interaction.response.defer(ephemeral=True)
            em = discord.Embed(title="Permission Not Found!", color=RedColor)
            em.add_field(name="", value=f"You Dont Have Any Permissions!")
            await interaction.followup.send(embed=em, ephemeral=True)
            print(f"-> {interaction.user} Don't Have Permission | Close Ticket Button")
    @button(label="Close Ticket",style=discord.ButtonStyle.red,custom_id="closeticket1",emoji="🔒")
    async def close(self, interaction: discord.Interaction, button: Button):
        config = await get_config_data()
        if 1337327252089864224 in [y.id for y in interaction.user.roles]:
            view = Confirm()
            await interaction.response.send_message("Do you want to continue?", view=view, ephemeral=True)
            await view.wait()
            if view.value:
                await interaction.delete_original_response()
                await interaction.channel.send("Close In 3 Second")
                print('Confirmed Close Ticket...')
                await asyncio.sleep(3)
                config = await get_config_data()
                category: discord.CategoryChannel = discord.utils.get(interaction.guild.categories, id = config["C_Ticket_Close"])
                TICKET_HANDLER : discord.Role = interaction.guild.get_role(config["TicketHandler"])
                overwrites = {
                    interaction.guild.default_role: discord.PermissionOverwrite(read_messages=False),
                    TICKET_HANDLER: discord.PermissionOverwrite(read_messages=True, send_messages=True, manage_messages=True)}
                
                await send_log(
                    title="Ticket Closed",
                    description=f"Closed by {interaction.user.mention}\nTicket: {interaction.channel.mention}\nReason: *||Closed Without Reason||*",
                    color=RedColor,
                    guild=interaction.guild)
                
                await interaction.channel.edit(category=category, overwrites=overwrites)
                em = discord.Embed(title="Ticket Closed!", color=RedColor)
                em.add_field(name="Closed By", value=f"{interaction.user.mention}", inline=False)
                em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                await interaction.channel.send(embed=em, view = TrashButton() )
                print(f"-> [Ticket] Closed Ticket ChannelID: {interaction.channel.id} | Request: {interaction.user} | UserID: {interaction.user.id}")
                
                ticket_json[str(interaction.channel.id)] = {}
                ticket_json[str(interaction.channel.id)]['User'] = f"{interaction.channel.name}"
                ticket_json[str(interaction.channel.id)]['Status'] = "Ticket Closed"
                ticket_json[str(interaction.channel.id)]['TicketOption'] = "Report Ticket"
                ticket_json[str(interaction.channel.id)]['ClosedBy'] = f"{interaction.user.id}"
                with open('data/Ticket.json','w+') as f:
                    json.dump(ticket_json, f, indent=4)
            else:
                await interaction.delete_original_response()
                print('Cancelled Close Ticket...')

        else:
            await interaction.response.defer(ephemeral=True)
            em = discord.Embed(title="Permission Not Found!", color=RedColor)
            em.add_field(name="", value=f"You Dont Have Any Permissions!")
            await interaction.followup.send(embed=em, ephemeral=True)
            print(f"-> {interaction.user} Don't Have Permission | Close Ticket Button")

class TrashButton(View):
    def __init__(self):
        super().__init__(timeout=None)
    @button(label="Delete Ticket", style=discord.ButtonStyle.red, emoji="🚮", custom_id="trash")
    async def trash(self, interaction: discord.Interaction, button: Button):
        if 1337327252089864224 in [y.id for y in interaction.user.roles]:
            view = Confirm()
            await interaction.response.send_message("Do you want to continue?", view=view, ephemeral=True)
            await view.wait()
            if view.value:
                await interaction.channel.send("Deleting the ticket in 3 seconds")
                print(f"-> [Ticket] Deleted Ticket ChannelID: {interaction.channel.id} | Request: {interaction.user} | UserID: {interaction.user.id}")
                await asyncio.sleep(3)
                await interaction.channel.delete()
                await send_log(
                    title="Ticket Deleted",
                    description=f"Deleted by {interaction.user.mention}\nTicket: {interaction.channel.name}\nReason: *Deleted WIthout Reason*",
                    color=RedColor,
                    guild=interaction.guild)
                
                ticket_json[str(interaction.channel.id)] = {}
                ticket_json[str(interaction.channel.id)]['User'] = f"{interaction.channel.name}"
                ticket_json[str(interaction.channel.id)]['Status'] = "Ticket Deleted"
                ticket_json[str(interaction.channel.id)]['TicketOption'] = "Report Ticket"
                ticket_json[str(interaction.channel.id)]['ClosedBy'] = f"{interaction.user.id}"
                ticket_json[str(interaction.channel.id)]['DeletedBy'] = f"{interaction.user.id}"
                with open('data/Ticket.json','w+') as f:
                    json.dump(ticket_json, f, indent=4)
            else:
                await interaction.delete_original_response()
                print('Cancelled Close Ticket...')
        else:
            em = discord.Embed(title="Permission Not Found!", color=RedColor)
            em.add_field(name="", value=f"You Dont Have Any Permissions!")
            await interaction.followup.send(embed=em, ephemeral=True)
            print(f"-> {interaction.user} Don't Have Permission | Delete Ticket Button")
@bot.tree.command(name="config-ticket", description="Ticket Config Setting")
async def ticket(interaction:discord.Interaction, ticket_logs:discord.TextChannel, category_ticket_open:discord.CategoryChannel, category_ticket_close:discord.CategoryChannel):
    await interaction.response.defer(ephemeral=True)
    user = interaction.user
    users = await get_admin_data()
    await view_admin(interaction.user)
    if interaction.user.get_role(config["Customerservice"]):
        config = await get_config_data()
        config["L_Ticket"] = int(ticket_logs.id)
        config["C_Ticket_Open"] = int(category_ticket_open.id)
        config["C_Ticket_Close"] = int(category_ticket_close.id)

        with open("data/Config.json", 'w') as f:
            json.dump(config, f, indent=4)
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        await interaction.followup.send(embed = em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /ticket")

@bot.tree.command(name="ticket", description="Ticket")
@app_commands.choices(choice=[
    app_commands.Choice(name="Ticket Setup", value="setup"),
    app_commands.Choice(name="Ticket Open", value="open"),
    app_commands.Choice(name="Ticket Close", value="close"),
    app_commands.Choice(name="Ticket Update", value="update")
    ])
async def ticket(interaction:discord.Interaction, choice:str, message_id:str=None, channel:discord.TextChannel=None):
    await interaction.response.defer(ephemeral=True)
    user = interaction.user
    users = await get_admin_data()
    await view_admin(interaction.user)
    if 1337327252089864224 in [y.id for y in interaction.user.roles]:
        if channel == None:
            channel = interaction.channel
        if choice == "setup":
            em = discord.Embed(title="Ticket", color=BoostColor)
            em.add_field(name="", value="Click Button To Create Ticket!")
            await channel.send(embed=em, view=CreateTicket())
            await interaction.followup.send("Success Setup Ticket!")
        elif choice == "update":
            if message_id == None:
                em = discord.Embed(title="Error", color=RedColor)
                em.add_field(name="", value=f"Tolong Berikan Message_ID Untuk Mengupdate!")
                await interaction.followup.send(embed=em, ephemeral=True)
            else:
                message = bot.get_channel(channel.id).get_partial_message(message_id)
                em = discord.Embed(title="Ticket", color=BoostColor)
                em.add_field(name="", value="Click Button To Create Ticket!")
                await message.edit(embed=em, view=CreateTicket())
                await interaction.followup.send("Success Update Ticket!")
        elif choice == "close":
            if message_id == None:
                em = discord.Embed(title="Error", color=RedColor)
                em.add_field(name="", value=f"Tolong Berikan Message_ID Untuk Menutup Ticket!")
                await interaction.followup.send(embed=em, ephemeral=True)
            else:
                message = bot.get_channel(channel.id).get_partial_message(message_id)
                em = discord.Embed(title="Ticket", color=BoostColor)
                em.add_field(name="", value="Click Button To Create Ticket!")
                await message.edit(embed=em, view=CreateTicketClose())
                await interaction.followup.send("Success Close Ticket!")
        elif choice == "open":
            if message_id == None:
                em = discord.Embed(title="Error", color=RedColor)
                em.add_field(name="", value=f"Tolong Berikan Message_ID Untuk Membuka Ticket!")
                await interaction.followup.send(embed=em, ephemeral=True)
            else:
                message = bot.get_channel(channel.id).get_partial_message(message_id)
                em = discord.Embed(title="Ticket", color=BoostColor)
                em.add_field(name="", value="Click Button To Create Ticket!")
                await message.edit(embed=em, view=CreateTicket())
                await interaction.followup.send("Success Open Ticket!")
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        await interaction.followup.send(embed = em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /ticket")

