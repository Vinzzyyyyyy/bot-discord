from settings import *
import asyncio

snipe_message_content = None
snipe_message_author = None

@bot.event
async def on_message_delete(message):
    global snipe_message_content
    global snipe_message_author

    snipe_message_content = message.content
    snipe_message_author = message.author

    if not message.author.bot:
        config = await get_config_data()
        IDCH = config["L_Messages"]
        logs = bot.get_channel(IDCH)
        emb = discord.Embed(title=f"Messages Logs", description=f"Messages Deleted In {message.channel.mention}", color=RedColor)
        emb.add_field(name="Member", value=f"{message.author.mention}", inline=False)
        emb.add_field(name="Deleted Message", value=f"{message.content}")
        emb.set_footer(text=f"Powered by Vinn_D As {bot.user.name}")
        await logs.send(embed=emb)
        print(f"-> Deleted Messages In {message.channel} | ChannelID: {message.channel.id}")

    await asyncio.sleep(60)
    snipe_message_author = None
    snipe_message_content = None
    

@bot.tree.command(name="snipe-deleted", description="Check Message Deleted")
async def snipe (interaction:discord.Interaction):
    await interaction.response.defer(thinking=True)
    await view_admin(interaction.user)
    users = await get_admin_data()
    if users[str(interaction.user.id)]["Administrator"] == 1:
      if snipe_message_content == None:
          embed = discord.Embed(color=BoostColor, description=f"")
          embed.add_field(name="User", value=f"-")
          embed.add_field(name="Messages Deleted", value=f"No Messages Found In 1 Minute", inline=False)
          embed.set_thumbnail(url=f"{interaction.guild.icon.url}")
          await interaction.followup.send(embed=embed)
      else: 
          embed = discord.Embed(color=BoostColor, description=f"")
          embed.add_field(name="User", value=f"{snipe_message_author.mention}")
          embed.add_field(name="Messages Deleted", value=f"{snipe_message_content}", inline=False)
          embed.add_field(name=f"Request By", value=f"{interaction.user.mention}" , inline=False)
          embed.set_thumbnail(url=f"{interaction.guild.icon.url}")
          await interaction.followup.send(embed=embed, ephemeral=False)
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /snipe-deleted")