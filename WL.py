from settings import *
import uuid

import datetime

@bot.tree.command(name="whitelist-key",description="Generate New Keys")
@app_commands.choices(options=[
    app_commands.Choice(name="Generate Key", value="generate"),
    app_commands.Choice(name="Setup Button", value="setup"),
    app_commands.Choice(name="Update Button", value="update")
    ])
async def generate(interaction:discord.Interaction, options:str, message_id:str=None):
    if interaction.user.id == VINNID:
        if options == "generate":
            await interaction.response.defer()
            key_amt = range(1)
            f = open("whitelist.txt", "a")
            show_key = ''
            for x in key_amt:
                key = str(uuid.uuid4())
                show_key += "\n" + key
                f.write(key)
                f.write("\n")

            if len(str(show_key)) == 37:
                show_key = show_key.replace('\n', '')
                em = discord.Embed(color=BlueColor)
                em.add_field(name="Successfully Re-Generated New Whitelist Code", value=f"```{show_key}```", inline=False)
                em.add_field(name="", value=f"{show_key}", inline=False)
                em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                await interaction.followup.send(embed=em)
            else:
                await interaction.followup.send("<- Error Pada Command Token-Generate", ephemeral=True)
                print("<- Error Pada Command Token-Generate")
        if options == "setup":
            await interaction.response.defer(ephemeral=True)
            em1 = discord.Embed(title="Successfully Setup Whitelist System", color=GreenColor)
            em1.set_thumbnail(url=f"{interaction.guild.icon.url}")
            await interaction.followup.send(embed=em1,ephemeral=True)
            
            em = discord.Embed(title=f"{interaction.guild.name} || Whitelist System", color=BlueColor)
            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
            em.set_footer(text=f"Click Redeem To Claim!")
            await interaction.channel.send(embed=em, view=Whitelist())
        if options == "update":
            await interaction.response.defer(ephemeral=True)
            if message_id == None:
                em = discord.Embed(title="Error", color=RedColor)
                em.add_field(name="", value=f"Tolong Berikan Message_ID Untuk Mengupdate!")
                await interaction.followup.send(embed=em, ephemeral=True)
            else:
                
                message = bot.get_channel(interaction.channel.id).get_partial_message(message_id)
                em1 = discord.Embed(title="Successfully Update Whitelist System", color=GreenColor)
                em1.set_thumbnail(url=f"{interaction.guild.icon.url}")
                await interaction.followup.send(embed=em1, ephemeral=True)
                
                em = discord.Embed(title=f"{interaction.guild.name} || Whitelist System", color=BlueColor)
                em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                em.set_footer(text=f"Click Redeem To Claim!")
                await message.edit(embed=em, view=Whitelist())
    else:
        await interaction.response.defer(ephemeral=True)
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /whitelist")

class Whitelist(discord.ui.View):
  def __init__(self):
    super().__init__(timeout = None)
  @discord.ui.button(label = "Redeem", custom_id = "redeemkey", style = discord.ButtonStyle.primary)
  async def button1(self, interaction:discord.Interaction, button):
        Modal = Keys()
        Modal.user = interaction.user
        await interaction.response.send_modal(Modal)
  @discord.ui.button(label = "Get Role", custom_id = "claimrole", style = discord.ButtonStyle.secondary)
  async def button2(self, interaction:discord.Interaction, button):
        wl = await get_whitelist()
        user = interaction.user
        await interaction.response.defer(ephemeral=True)
        if str(user.id) in wl:
            if 1249307871540150334 not in [y.id for y in user.roles]:
                await user.add_roles(user.guild.get_role(1249307871540150334))
                em = discord.Embed(title="Whitelist System", color=GreenColor)
                em.add_field(name="", value=f"You've Been Successfully Get The Role!")
                await interaction.followup.send(embed=em, ephemeral = True)
            else:
                em = discord.Embed(title="Whitelist System", color=RedColor)
                em.add_field(name="", value=f"ERROR!")
                await interaction.followup.send(embed=em, ephemeral = True)
        else:
            em = discord.Embed(title="Whitelist System", color=RedColor)
            em.add_field(name="", value=f"You're Not In Whitelist")
            await interaction.followup.send(embed=em, ephemeral = True)


class Keys(discord.ui.Modal, title="INPUT YOUR KEY TO WHITELIST!"):
    messages = discord.ui.TextInput(
        style=discord.TextStyle.short,
        label="Whitelist",
        required=True,
        placeholder="54e301d7-3989-4ce4-9971-8445ac552fe5"
    )
    async def on_submit(self, interaction: discord.Interaction):
        config = await get_config_data()
        IDCH = config["L_Key"]
        logs = bot.get_channel(IDCH)
        await interaction.response.defer(ephemeral=True)
        with open("data/keys.txt", "r") as d:
            words = d.read()
        with open("data/ClaimedKeys.txt", "r") as d:
            words = d.read()
        with open("whitelist.txt", "r") as d:
            words = d.read()
        if self.messages.value in words:
            wl = await get_whitelist()
            with open("data/keys.txt") as f:
                if self.messages.value in f.read():
                    em = discord.Embed(color=RedColor)
                    em.add_field(name="Invalid Key", value="Your Key Is Invalid\nThere Is Another Redeem Place [Economy System]", inline=False)
                    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                    await interaction.followup.send(embed=em, ephemeral=True)
                    
                    embed = discord.Embed(title=f"Trying To Bypass Key || Whitelist System",color=WarningColor)
                    embed.add_field(name="Name", value=f"{interaction.user.mention}", inline=False)
                    embed.add_field(name="Input Key", value=f"{self.messages.value}", inline=False)
                    embed.add_field(name="Time", value=f"{datetime.datetime.now()}", inline=False)
                    embed.set_footer(text="Bypass Using Redeem Code/Economy System")
                    embed.set_thumbnail(url=f"{interaction.guild.icon.url}")
                    embed.timestamp = datetime.datetime.now()
                    await logs.send(embed=embed)
                    return 0
            with open("data/ClaimedKeys.txt") as f:
                if self.messages.value in f.read():
                    em = discord.Embed(color=RedColor)
                    em.add_field(name="Invalid Key", value="Your Key Has Expired/Or Claimed", inline=False)
                    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                    await interaction.followup.send(embed=em, ephemeral=True)
                    
                    embed = discord.Embed(title=f"Trying To Bypass Key || Whitelist System",color=WarningColor)
                    embed.add_field(name="Name", value=f"{interaction.user.mention}", inline=False)
                    embed.add_field(name="Input Key", value=f"{self.messages.value}", inline=False)
                    embed.add_field(name="Time", value=f"{datetime.datetime.now()}", inline=False)
                    embed.set_footer(text="Bypass Using Old Keys/Claimed Keys")
                    embed.set_thumbnail(url=f"{interaction.guild.icon.url}")
                    embed.timestamp = datetime.datetime.now()
                    await logs.send(embed=embed)
                    return 0
            with open("whitelist.txt") as f:
                if self.messages.value in f.read():

                    wl[str(interaction.user.id)] = {}
                    wl[str(interaction.user.id)]["Username"] = f"{interaction.user}"
                    wl[str(interaction.user.id)]["Whitelist"] = 1
                    with open("data/whitelist.json", 'w') as f:
                        json.dump(wl, f, indent=4)

                    em = discord.Embed(color=GreenColor)
                    em.add_field(name="Key Claimed", value="Key Successfully Claimed!", inline=False)
                    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                    await interaction.followup.send(embed=em, ephemeral=True)

                    f = open("data/ClaimedKeys.txt", "a")
                    f.write(self.messages.value)
                    f.write('\n')
                    print(f"-> Key: {self.messages.value} || Berhasil Claim {interaction.user}!")
                    
                    embed = discord.Embed(title=f"Claimed The Key || Whitelist System",color=WarningColor)
                    embed.add_field(name="Name", value=f"{interaction.user.mention}", inline=False)
                    embed.add_field(name="Input Key", value=f"{self.messages.value}", inline=False)
                    embed.add_field(name="Time", value=f"{datetime.datetime.now()}", inline=False)
                    embed.set_footer(text="Whitelist System Anti Bypass")
                    embed.set_thumbnail(url=f"{interaction.guild.icon.url}")
                    embed.timestamp = datetime.datetime.now()
                    await logs.send(embed=embed)
        elif self.messages.value == "CNY2025":
            em = discord.Embed(title="Special Code Of The Year", color=RedColor)
            em.add_field(name="", value=f"Has Ended!!")
            await interaction.followup.send(embed=em, ephemeral = True)

            embed = discord.Embed(title=f"Trying To Bypass Key || Role Of The Year",color=WarningColor)
            embed.add_field(name="Name", value=f"{interaction.user.mention}", inline=False)
            embed.add_field(name="Input Key", value=f"{self.messages.value}", inline=False)
            embed.add_field(name="Time", value=f"{datetime.datetime.now()}", inline=False)
            embed.set_footer(text="Bypass Redeem Claim Ended Code")
            embed.set_thumbnail(url=f"{interaction.guild.icon.url}")
            embed.timestamp = datetime.datetime.now()
            await logs.send(embed=embed)
        elif self.messages.value == "RAMADHANKAREEM":
            em = discord.Embed(title="Special Code Of The Year", color=RedColor)
            em.add_field(name="", value=f"Special Code Didn't Started!")
            await interaction.followup.send(embed=em, ephemeral = True)

            embed = discord.Embed(title=f"Trying To Bypass Key || Role Of The Year",color=WarningColor)
            embed.add_field(name="Name", value=f"{interaction.user.mention}", inline=False)
            embed.add_field(name="Input Key", value=f"{self.messages.value}", inline=False)
            embed.add_field(name="Time", value=f"{datetime.datetime.now()}", inline=False)
            embed.set_footer(text="Bypass Redeem Code Not Started")
            embed.set_thumbnail(url=f"{interaction.guild.icon.url}")
            embed.timestamp = datetime.datetime.now()
            await logs.send(embed=embed)
        elif self.messages.value == "LEBARAN2025":
            em = discord.Embed(title="Special Code Of The Year", color=RedColor)
            em.add_field(name="", value=f"Special Code Didn't Started!")
            await interaction.followup.send(embed=em, ephemeral = True)

            embed = discord.Embed(title=f"Trying To Bypass Key || Role Of The Year",color=WarningColor)
            embed.add_field(name="Name", value=f"{interaction.user.mention}", inline=False)
            embed.add_field(name="Input Key", value=f"{self.messages.value}", inline=False)
            embed.add_field(name="Time", value=f"{datetime.datetime.now()}", inline=False)
            embed.set_footer(text="Bypass Redeem Code Not Started")
            embed.set_thumbnail(url=f"{interaction.guild.icon.url}")
            embed.timestamp = datetime.datetime.now()
            await logs.send(embed=embed)
        else:
            em = discord.Embed(color=RedColor)
            em.add_field(name="Invalid Key", value="Sorry, Your Key Not Found, The Key Is Invalid", inline=False)
            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
            await interaction.followup.send(embed=em, ephemeral=True)

            embed = discord.Embed(title=f"Trying To Bypass Key || Whitelist System",color=RedColor)
            embed.add_field(name="Name", value=f"{interaction.user.mention}", inline=False)
            embed.add_field(name="Input Key", value=f"{self.messages.value}", inline=False)
            embed.add_field(name="Time", value=f"{datetime.datetime.now()}", inline=False)
            embed.set_footer(text="Bypass Using Invalid Key")
            embed.set_thumbnail(url=f"{interaction.guild.icon.url}")
            embed.timestamp = datetime.datetime.now()
            await logs.send(embed=embed)

    async def on_error(self, interaction: discord.Interaction, error : Exception):
        traceback.print_tb(error.__traceback__)
