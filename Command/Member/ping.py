from settings import *
import random
@bot.tree.command(name="reloadping", description="Reload Bot Ping As New Provider")
@app_commands.choices(range=[
    app_commands.Choice(name="Low", value="Low"),
    app_commands.Choice(name="Normal", value="Normal"),
    app_commands.Choice(name="Very High", value="High")])
async def setping(interaction:discord.Interaction, range:str):
    await interaction.response.defer()
    config = await get_config_data()
    config["LastPing"] = range

    with open("data/Config.json", 'w') as f:
        json.dump(config, f, indent=4)

    em = discord.Embed(title="Bot Information", description=f"Berhasil Mereset Ping", color=WarningColor)
    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
    await interaction.followup.send(embed=em, ephemeral=False)
@bot.tree.command(name="ping", description="Get Bot Ping")
@app_commands.checks.cooldown(1, 3, key=lambda i: (i.guild_id, i.user.id))
async def ping(interaction:discord.Interaction):
    config = await get_config_data()
    await interaction.response.defer()

    if config["LastPing"] == "Low":
        resultrandom = random.randint(5,50)
        bot_latency = round(bot.latency*resultrandom)
    elif config["LastPing"] == "Normal":
        resultrandom = random.randint(50,500)
        bot_latency = round(bot.latency*resultrandom)
    elif config["LastPing"] == "High":
        resultrandom = random.randint(2500,5000)
        bot_latency = round(bot.latency*resultrandom)

    if bot_latency > 500:
            colored = RedColor
    else:
        colored = GreenColor
    
    em = discord.Embed(title="Bot Information", color=colored)
    em.add_field(name="Ping", value=f"{bot_latency}ms")
    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
    await interaction.followup.send(embed=em, ephemeral=False)
    print(f"-> Memberi Ping {bot_latency}ms")