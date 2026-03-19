from settings import *

@bot.event
async def on_message_edit(message_before, message_after):
    if not message_before.author.bot:
        config = await get_config_data()
        IDCH = config["L_Messages"]
        logs = bot.get_channel(IDCH)
        emb = discord.Embed(title=f"Messages Logs", description=f"Messages Edited In {message_before.channel.mention}", color=WarningColor)
        emb.add_field(name="User:", value=f"{message_before.author.mention}", inline=False)
        emb.add_field(name="Before:", value=f"{message_before.content}", inline=False)
        emb.add_field(name="After:", value=f"{message_after.content}", inline=False)
        emb.set_thumbnail(url=f"{message_before.guild.icon.url}")
        emb.set_footer(text=f"Powered by Vinn_D As {bot.user.name}")
        await logs.send(embed=emb)
        print(f"-> Edited Messages In {message_before.channel} | {message_before.channel.id}")

@bot.event
async def on_user_update(before, after):
	if before.name != after.name:
            config = await get_config_data()
            IDCH = config["L_Messages"]
            logs = bot.get_channel(IDCH)
            emb = discord.Embed(title=f"Member Logs", description=f"Username Update {before.mention}", color=WarningColor)
            emb.add_field(name="Before:", value=before.name, inline=False)
            emb.add_field(name="After:", value=after.name, inline=False)
            emb.set_footer(text=f"Powered by Vinn_D As {bot.user.name}")
            await logs.send(embed=emb)
            print(f"-> Username: {before.name} | Changed To | {after.name}")