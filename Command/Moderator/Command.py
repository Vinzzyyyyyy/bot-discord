from settings import *

@bot.tree.command(name="poll", description="Creates a poll with up to 5 options")
async def poll(interaction: discord.Interaction, question: str, option1: str, option2: str, option3:str=None, option4:str=None, option5:str=None, role:discord.Role=None):
    await interaction.response.defer(ephemeral=True)
    await view_admin(interaction.user)
    users = await get_admin_data()
    if users[str(interaction.user.id)]["Administrator"] == 1:
        await interaction.followup.send("Creating poll...", ephemeral=True)
        try:
            listen = [option1, option2, option3, option4, option5]
            yonice = []
            for i in listen:
                if i != None:
                    yonice.append(i)
            if role == None:
                if len(yonice) == 2:
                    emb=discord.Embed(color=discord.Colour.green(), title=f"{question}", description=f"1: {yonice[0]}\n2: {yonice[1]}")
                    emb.set_footer(text="Made By Vinn_D")
                    msg=await interaction.channel.send(embed=emb)
                    await msg.add_reaction("1️⃣")
                    await msg.add_reaction("2️⃣")
                elif len(yonice) == 3:
                    emb=discord.Embed(color=discord.Colour.green(), title=f"{question}", description=f"1: {yonice[0]}\n2: {yonice[1]}\n3: {yonice[2]}")
                    emb.set_footer(text="Made By Vinn_D")
                    msg=await interaction.channel.send(embed=emb)
                    await msg.add_reaction("1️⃣")
                    await msg.add_reaction("2️⃣")
                    await msg.add_reaction("3️⃣")
                elif len(yonice) == 4:
                    emb=discord.Embed(color=discord.Colour.green(), title=f"{question}", description=f"1: {yonice[0]}\n2: {yonice[1]}\n3: {yonice[2]}\n 4: {yonice[3]}")
                    emb.set_footer(text="Made By Vinn_D")
                    msg=await interaction.channel.send(embed=emb)
                    await msg.add_reaction("1️⃣")
                    await msg.add_reaction("2️⃣")
                    await msg.add_reaction("3️⃣")
                    await msg.add_reaction("4️⃣")
                elif len(yonice) == 5:
                    emb=discord.Embed(color=discord.Colour.green(), title=f"{question}", description=f"1: {yonice[0]}\n2: {yonice[1]}\n3: {yonice[2]}\n 4: {yonice[3]}\n 5: {yonice[4]}")
                    emb.set_footer(text="Made By Vinn_D")
                    msg=await interaction.channel.send(embed=emb)
                    await msg.add_reaction("1️⃣")
                    await msg.add_reaction("2️⃣")
                    await msg.add_reaction("3️⃣")
                    await msg.add_reaction("4️⃣")
                    await msg.add_reaction("5️⃣")     
            else:
                if len(yonice) == 2:
                    emb=discord.Embed(color=discord.Colour.green(), title=f"{question}", description=f"1: {yonice[0]}\n2: {yonice[1]}")
                    emb.set_footer(text="Made By Vinn_D")
                    msg=await interaction.channel.send(f"{role.mention}", embed=emb)
                    await msg.add_reaction("1️⃣")
                    await msg.add_reaction("2️⃣")
                elif len(yonice) == 3:
                    emb=discord.Embed(color=discord.Colour.blurple(), title=f"{question}", description=f"1: {yonice[0]}\n2: {yonice[1]}\n3: {yonice[2]}")
                    emb.set_footer(text="Made By Vinn_D")
                    msg=await interaction.channel.send(f"{role.mention}", embed=emb)
                    await msg.add_reaction("1️⃣")
                    await msg.add_reaction("2️⃣")
                    await msg.add_reaction("3️⃣")
                elif len(yonice) == 4:
                    emb=discord.Embed(color=discord.Colour.green(), title=f"{question}", description=f"1: {yonice[0]}\n2: {yonice[1]}\n3: {yonice[2]}\n 4: {yonice[3]}")
                    emb.set_footer(text="Made By Vinn_D")
                    msg=await interaction.channel.send(f"{role.mention}", embed=emb)
                    await msg.add_reaction("1️⃣")
                    await msg.add_reaction("2️⃣")
                    await msg.add_reaction("3️⃣")
                    await msg.add_reaction("4️⃣")
                elif len(yonice) == 5:
                    emb=discord.Embed(color=discord.Colour.green(), title=f"{question}", description=f"1: {yonice[0]}\n2: {yonice[1]}\n3: {yonice[2]}\n 4: {yonice[3]}\n 5: {yonice[4]}")
                    emb.set_footer(text="Made By Vinn_D")
                    msg=await interaction.channel.send(f"{role.mention}", embed=emb)
                    await msg.add_reaction("1️⃣")
                    await msg.add_reaction("2️⃣")
                    await msg.add_reaction("3️⃣")
                    await msg.add_reaction("4️⃣")
                    await msg.add_reaction("5️⃣") 
            await interaction.delete_original_response()
        except Exception as e:
            print(e)
            await interaction.delete_original_response()
            await interaction.followup.send("An error occured, try again later.", ephemeral=True)
            print(f"<- Poll Command Error, Check Command, And Code!")
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /poll")

@bot.tree.command(name="cdid", description="Information For Cdid")
@app_commands.choices(options=[
    app_commands.Choice(name="Shutdown", value="cdidshutdown"),
    app_commands.Choice(name="Update", value="cdidupdate")])
async def verification(interaction:discord.Interaction, options:str):
    await interaction.response.defer(ephemeral=True)
    await view_admin(interaction.user)
    users = await get_admin_data()
    if users[str(interaction.user.id)]["Administrator"] == 1:
        if options == "cdidshutdown":
            em = discord.Embed(title = "City Roleplay || CDID Information", description="CDID Telah DI Shutdown", color=WarningColor)
            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
            await interaction.followup.send(embed=em)

        elif options == "cdidupdate":
            em = discord.Embed(title = "City Roleplay || CDID Information", description="CDID Telah Update! Segera Buru Limited Yang Ada", color=BlueColor)
            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
            await interaction.followup.send(embed=em)
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /cdid")
