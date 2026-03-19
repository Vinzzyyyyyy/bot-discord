from settings import *

@bot.tree.command(name="blacklist", description="Blacklist Member")
@app_commands.choices(i=[
    app_commands.Choice(name="Blacklist", value="b"),
    app_commands.Choice(name="UnBlacklist", value="n")])
async def blmenu(interaction:discord.Interaction, i:str, user:discord.Member, reason:str=None, duration:int=None):
    await interaction.response.defer(ephemeral=True)
    await view_admin(interaction.user)
    users = await get_admin_data()
    if users[str(interaction.user.id)]["Administrator"] == 1:
        if i == "b":  
            blacklist_check = await load_blacklist()

            blacklist_check[str(user.id)] = {}
            blacklist_check[str(user.id)]["Admins"] = f"{interaction.user}"
            with open("data/blacklist.json", 'w') as f:
                json.dump(blacklist_check, f, indent=4)

            res = discord.Embed(title="Blacklist Information", description=f"Successfully Blacklist Member", color=WarningColor)
            res.add_field(name="User", value=f"{user.mention}", inline=False)
            res.add_field(name="UserID", value=f"{user.id}", inline=False)
            res.set_thumbnail(url=user.avatar.url)
            await interaction.followup.send(embed=res, ephemeral=True)

            res = discord.Embed(title="Blacklist Information", description=f"Successfully Blacklist Member", color=WarningColor)
            res.add_field(name="User", value=f"{user.mention}", inline=False)
            res.add_field(name="UserID", value=f"{user.id}", inline=False)
            res.set_thumbnail(url=user.avatar.url)
            await interaction.channel.send(embed=res)

            await user.add_roles(interaction.user.guild.get_role(1213685308915191838))

            config = await get_config_data()
            IDCH = config["L_Punishment"]
            logs = bot.get_channel(IDCH)
            embed = discord.Embed(title="Blacklist Information", description=f"", color=WarningColor)
            embed.add_field(name="User", value=f"{user.mention}", inline=False)
            embed.add_field(name="UserID", value=f"{user.id}", inline=False)
            embed.add_field(name="Reason", value=f"{reason}", inline=False)
            embed.add_field(name="Moderator", value=f"<@&1337326823331201035>", inline=False)
            embed.set_thumbnail(url=user.avatar.url)
            await logs.send("<@&1196461334674542622>", embed=embed)
        elif i == "n":
            #read the file
            data = json.load(open("data/blacklist.json","r"))

            #remove the object
            del (data[str(user.id)])

            #if necessary, update the file
            with open('data/blacklist.json', 'w') as file:
                json.dump(data,file,indent=4)

            em = discord.Embed(title="Blacklist Information", description=f"Successfully Remove Blacklist Member", color=WarningColor)
            em.add_field(name="User", value=f"{user.mention}", inline=False)
            em.add_field(name="UserID", value=f"{user.id}", inline=False)
            em.set_thumbnail(url=user.avatar.url)
            await interaction.followup.send(embed=em, ephemeral=True)

            em = discord.Embed(title="Blacklist Information", description=f"Successfully Remove Blacklist Member", color=WarningColor)
            em.add_field(name="User", value=f"{user.mention}", inline=False)
            em.add_field(name="UserID", value=f"{user.id}", inline=False)
            em.set_thumbnail(url=user.avatar.url)
            await interaction.channel.send(embed=em)

            await user.remove_roles(interaction.user.guild.get_role(1213685308915191838))

            config = await get_config_data()
            IDCH = config["L_Punishment"]
            logs = bot.get_channel(IDCH)
            embed = discord.Embed(title="Blacklist Information", description=f"", color=WarningColor)
            embed.add_field(name="User", value=f"{user.mention}", inline=False)
            embed.add_field(name="UserID", value=f"{user.id}", inline=False)
            embed.add_field(name="Moderator", value=f"{interaction.user.mention}", inline=False)
            embed.set_thumbnail(url=user.avatar.url)
            await logs.send("<@&1196461334674542622>", embed=embed)
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /blacklist {user} {reason}")

@bot.tree.command(name="kick", description="Kick Players From Server")
async def kick(interaction:discord.Interaction, user:discord.Member, reason:str=None):
    await interaction.response.defer()
    user = interaction.user
    users = await get_admin_data()
    await view_admin(interaction.user)
    if users[str(user.id)]["Administrator"] == 1:
        if reason == None:
            reason = f"No Reason Provided"
        await interaction.guild.kick(user, reason=reason)
        
        res = discord.Embed(title="Kick Information", description=f"You Have Been Kicked", color=WarningColor)
        res.add_field(name="Server", value=f"{interaction.guild.name}", inline=False)
        res.add_field(name="Moderator", value=f"{interaction.user.mention}", inline=False)
        res.set_thumbnail(url=user.avatar.url)
        await user.send(embed=res)

        em = discord.Embed(title="Kick Information", description=f"Successfully Kick Member", color=WarningColor)
        em.add_field(name="User", value=f"{user.mention}", inline=False)
        em.add_field(name="UserID", value=f"{user.id}", inline=False)
        em.set_thumbnail(url=user.avatar.url)
        await interaction.followup.send(embed=em, ephemeral=False)

        config = await get_config_data()
        IDCH = config["L_Punishment"]
        logs = bot.get_channel(IDCH)
        embed = discord.Embed(title="Kick Information", description=f"", color=WarningColor)
        embed.add_field(name="User", value=f"{user.mention}", inline=False)
        embed.add_field(name="UserID", value=f"{user.id}", inline=False)
        embed.add_field(name="Reason", value=f"{reason}", inline=False)
        embed.add_field(name="Moderator", value=f"{interaction.user.mention}", inline=False)
        embed.set_thumbnail(url=user.avatar.url)
        await logs.send(embed=embed)
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /kick {user}")