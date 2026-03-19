from Command.Moderator.Blacklist import *



anti_advert = "on"
@bot.event
async def on_message(message:discord.Message):
    global anti_advert
    blacklist = await load_blacklist()
    await view_admin(message.author)
    users = await get_admin_data()
    if str(message.author.id) in blacklist:
        em = discord.Embed(title="[Blacklist System]", color=RedColor)
        em.add_field(name="", value=f"Your Messages Has Been Removed", inline=False)
        em.add_field(name="", value=f"User: {message.author.mention}", inline=False)
        em.set_thumbnail(url=f"{message.guild.icon.url}")
        await message.reply(embed=em)
        await message.delete()
    elif "steamcommunity.com" in message.content.lower():
        blacklist_check = await load_blacklist()
        blacklist_check[str(message.author.id)] = {}
        blacklist_check[str(message.author.id)]["Admins"] = f"Auto Mod"
        with open("data/blacklist.json", 'w') as f:
            json.dump(blacklist_check, f, indent=4)
        await message.delete()
        res = discord.Embed(title="Blacklist Information", description=f"You Have Been Blacklisted", color=WarningColor)
        res.add_field(name="User", value=f"{message.author.mention}", inline=False)
        res.add_field(name="UserID", value=f"{message.author.id}", inline=False)
        res.set_thumbnail(url=message.author.avatar.url)
        await message.author.send(embed=res)

        await message.author.add_roles(message.author.guild.get_role(1213685308915191838))

        config = await get_config_data()
        IDCH = config["L_Punishment"]
        logs = bot.get_channel(IDCH)
        embed = discord.Embed(title="Blacklist Information", description=f"", color=WarningColor)
        embed.add_field(name="User", value=f"{message.author.mention}", inline=False)
        embed.add_field(name="UserID", value=f"{message.author.id}", inline=False)
        embed.add_field(name="Reason", value=f"Auto Mod", inline=False)
        embed.add_field(name="Moderator", value=f"<@&1337326823331201035>", inline=False)
        embed.set_thumbnail(url=message.author.avatar.url)
        await logs.send("<@&1196461334674542622>", embed=embed)
    elif users[str(message.author.id)]["Administrator"] == 1:
        return False
    
    else:
        
        if "discord.gg" in message.content.lower():
            if anti_advert == "on":
                em = discord.Embed(title="[Anti Advert]", color=RedColor)
                em.add_field(name="", value=f"Your Messages Has Been Removed", inline=False)
                em.add_field(name="", value=f"User: {message.author.mention}", inline=False)
                em.set_thumbnail(url=f"{message.guild.icon.url}")
                await message.reply(embed=em)
                await message.delete()
                await bot.process_commands(message)
        if "discord.com/invite" in message.content.lower():
            if anti_advert == "on":
                em = discord.Embed(title="[Anti Advert]", color=RedColor)
                em.add_field(name="", value=f"[Anti Advert] Your Messages Has Been Removed", inline=False)
                em.add_field(name="", value=f"User: {message.author.mention}", inline=False)
                em.set_thumbnail(url=f"{message.guild.icon.url}")
                await message.reply(embed=em)
                await message.delete()
                await bot.process_commands(message)
        if "youtube.com" in message.content.lower():
            if anti_advert == "on":
                await message.delete()
                em = discord.Embed(title="[Anti Advert]", color=RedColor)
                em.add_field(name="", value=f"[Anti Advert] Your Messages Has Been Removed", inline=False)
                em.add_field(name="", value=f"User {message.author.mention}", inline=False)
                em.set_thumbnail(url=f"{message.guild.icon.url}")
                await message.reply(embed=em)
                await bot.process_commands(message)

@bot.tree.command(name="anti-advert", description="Turn On/Off Anti Ads")
async def anti_advert(interaction:discord.Interaction):
    global anti_advert
    await interaction.response.defer(ephemeral=True)
    users = await get_admin_data()
    if users[str(interaction.user.id)]["Administrator"] == 1:
        if anti_advert == "on":
            anti_advert = "off"
            em = discord.Embed(title="[Anti Advert]", color=RedColor)
            em.add_field(name="", value=f"Anti Advert Has Been Disabled", inline=False)
            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
            await interaction.followup.send(embed=em, ephemeral=True)
            print("-> [Anti Advert] Anti Advert [DISABLED]")
            
            config = await get_config_data()
            IDCH = config["L_AntiADS"]
            logs = bot.get_channel(IDCH)
            em = discord.Embed(title="[Anti Advert]", color=RedColor)
            em.add_field(name="", value=f"Anti Advert Has Been Disabled", inline=False)
            em.add_field(name="", value=f"Disabled by {interaction.user.mention}", inline=False)
            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
            await logs.send(embed=em)
            return anti_advert
        else:
            anti_advert = "on"
            em = discord.Embed(title="[Anti Advert]", color=GreenColor)
            em.add_field(name="", value=f"Anti Advert Has Been Enabled", inline=False)
            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
            await interaction.followup.send(embed=em, ephemeral=True)
            print("-> [Anti Advert] Anti Advert [ENABLED]")

            config = await get_config_data()
            IDCH = config["L_AntiADS"]
            logs = bot.get_channel(IDCH)
            em = discord.Embed(title="[Anti Advert]", color=GreenColor)
            em.add_field(name="", value=f"Anti Advert Has Been Enabled", inline=False)
            em.add_field(name="", value=f"Actived by {interaction.user.mention}", inline=False)
            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
            await logs.send(embed=em)
            return anti_advert
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /anti-discord-link")
