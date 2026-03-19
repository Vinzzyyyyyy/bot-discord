from settings import *
    
@bot.tree.command(name="permissions", description="Add User To Be Admin")
@app_commands.choices(status=[
    app_commands.Choice(name="Promote", value="add"),
    app_commands.Choice(name="Demote", value="remove"),
    app_commands.Choice(name="Delete User Data", value="delete")])
@app_commands.choices(app=[
    app_commands.Choice(name="Administrator", value="admin"),
    app_commands.Choice(name="Roleplay Host", value="rphost")])
async def perms(interaction:discord.Interaction, user:discord.Member, status:str=None, app:str=None):
    await interaction.response.defer(ephemeral=True)
    await view_admin(user)
    users = await get_admin_data()
    if interaction.user.id == VINNID:
        if status == None:
            em = discord.Embed(title="Error", color=RedColor)
            em.add_field(name="", value=f"Please provide the status!", inline=False)
            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
            await interaction.followup.send(embed=em, ephemeral=False)
        else:
            if app == None:
                em = discord.Embed(title="Error", color=RedColor)
                em.add_field(name="", value=f"Please provide the position that will be promoted!", inline=False)
                em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                await interaction.followup.send(embed=em, ephemeral=False)
            else:
                if app == "admin":
                    apk = "Administrator"
                if app == "rphost":
                    apk = "RoleplayHost"
                if status == "add":
                    if users[str(user.id)][apk] == 0:
                        users[str(user.id)][apk] = 1
                        with open("data/permission.json", 'w') as f:
                            json.dump(users, f, indent=4)

                        member = await bot.fetch_user(user.id)
                        em = discord.Embed(title="Information", color=GreenColor)
                        em.add_field(name="", value=f"You Have Been Promoted In {apk}", inline=False)
                        em.add_field(name="Server", value=f"{interaction.guild.name}", inline=False)
                        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                        await member.send(embed=em)

                        em = discord.Embed(title="Information", color=GreenColor)
                        em.add_field(name="", value=f"You have promoted {user.mention} to {apk}", inline=False)
                        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                        await interaction.followup.send(embed=em, ephemeral=False)
                        print(f"-> [Database] {interaction.user} has promoted {user} to {apk}")
                    else:
                        em = discord.Embed(title="Error", color=RedColor)
                        em.add_field(name="", value=f"{user.mention} has served as {apk}")
                        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                        await interaction.followup.send(embed=em, ephemeral=False)
                elif status == "remove":
                    if app == None:
                        em = discord.Embed(title="Error", color=RedColor)
                        em.add_field(name="", value=f"Please provide the position you wish to demote!", inline=False)
                        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                        await interaction.followup.send(embed=em, ephemeral=False)
                    else:
                        if users[str(user.id)][apk] == 1:
                            member = await bot.fetch_user(user.id)
                            em = discord.Embed(title="Information", color=RedColor)
                            em.add_field(name="", value=f"You Have Been Demoted In {apk}", inline=False)
                            em.add_field(name="Server", value=f"{interaction.guild.name}", inline=False)
                            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                            await member.send(embed=em)

                            em = discord.Embed(title="Information", color=WarningColor)
                            em.add_field(name="", value=f"{user.mention} You Have Been Removed From Your Position {apk}")
                            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                            await interaction.followup.send(embed=em, ephemeral=False)
                            
                            users[str(user.id)][apk] = 0
                            with open("data/permission.json", 'w') as f:
                                json.dump(users, f, indent=4)

                            print(f"-> [Database] {interaction.user} Has Removed {user} from Position: {apk}")
                        else:
                            em = discord.Embed(title="Error", color=RedColor)
                            em.add_field(name="", value=f"{user.mention} No Data Found In Database!")
                            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                            await interaction.followup.send(embed=em, ephemeral=False)
                elif status == "delete":
                    if str(user.id) in users:
                        users.pop(str(user.id))
                        with open("data/permission.json", 'w') as f:
                            json.dump(users, f, indent=4)

                        member = await bot.fetch_user(user.id)
                        em = discord.Embed(title="Information", color=WarningColor)
                        em.add_field(name="", value=f"All your positions and permissions have been deleted!", inline=False)
                        em.add_field(name="Server", value=f"{interaction.guild.name}", inline=False)
                        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                        await member.send(embed=em)

                        em = discord.Embed(title="Information", color=WarningColor)
                        em.add_field(name="", value=f"You Have Successfully Deleted {user.mention} Permissions Data", inline=False)
                        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                        await interaction.followup.send(embed=em, ephemeral=False)
                        print(f"-> [Database] {interaction.use} Has Removed {user} Data From All Permissions")
                    else:
                        em = discord.Embed(title="Error", color=RedColor)
                        em.add_field(name="", value=f"{user.mention} No Data Found In Database!")
                        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
                        await interaction.followup.send(embed=em, ephemeral=False)
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
        await interaction.followup.send(embed=em, ephemeral=True)
