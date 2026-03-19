from settings import *

@bot.tree.command(name="stop-sidechat", description="Stop Side Chat")
async def updatereaction(interaction:discord.Interaction, user:discord.Member, channel:discord.TextChannel=None):
    await interaction.response.defer(ephemeral=True)
    await view_admin(interaction.user)
    users = await get_admin_data()
    if users[str(interaction.user.id)]["Administrator"] == 1:
        if channel == None:
            channel =  interaction.channel
        em = discord.Embed(title = "Information", color=WarningColor)
        em.add_field(name="", value=f"Please No Side Chat Here {user.mention}!")
        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
        await channel.send(embed = em)

        em = discord.Embed(color=GreenColor)
        em.add_field(name="", value=f"Successfully Send Warning Messages")
        await interaction.followup.send(embed=em, ephemeral=True)
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /stop-sidechat")