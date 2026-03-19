from settings import *

@bot.tree.command(name="warn", description="[CS] Warn A Member")
async def warn(interaction:discord.Interaction, user:discord.Member, reason:str):
  await view_admin(interaction.user)
  users1 = await get_admin_data()
  await get_warn(user)
  users = await warn_json()
  if users1[str(interaction.user.id)]["Administrator"] == 1:
    await interaction.response.defer()

    users[str(user.id)]["TotalWarn"] += 1
    users[str(user.id)]["LastReason"] = f"{reason}"
    with open('data/warnings.json','w+') as f:
      json.dump(users, f, indent=4)

    em = discord.Embed(title="City Roleplay | Moderation", description=f"Successfully Warned Member:", color=BlueColor)
    em.add_field(name="Member", value=f"{user.mention}", inline=False)
    em.add_field(name="Reason", value=f"{reason}", inline=False)
    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
    await interaction.followup.send(embed=em)

    em = discord.Embed(title="City Roleplay | Moderation", description=f"You Have Been Warned!", color=WarningColor)
    em.add_field(name="Server", value=f"{interaction.guild.name}", inline=False)
    em.add_field(name="Reason", value=f"{reason}", inline=False)
    em.add_field(name="Moderator", value=f"Customer Service", inline=False)
    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
    await user.send(embed=em)
    
  else:
    await interaction.response.defer(ephemeral=True)
    em = discord.Embed(title="Permission Not Found!", color=RedColor)
    em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
    await interaction.followup.send(embed=em, ephemeral=True)
    print(f"-> {interaction.user} Don't Have Permission | /warn")

@bot.tree.command(name="warnings", description="Check Member Warnings")
async def warnings(interaction:discord.Interaction, user:discord.User=None):
  await interaction.response.defer()
  if user is None:
    user = interaction.user
  users = await warn_json()
  if str(user.id) in users:
    em = discord.Embed(title="City Roleplay | Moderation", color=WarningColor)
    em.add_field(name="Member", value=f"{user.mention}", inline=False)
    em.add_field(name="Total Warnings", value=f"{users[str(user.id)]["TotalWarn"]}", inline=False)
    em.add_field(name="Last Reason", value=f"{users[str(user.id)]["LastReason"]}", inline=False)
    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
    await interaction.followup.send(embed=em)
  else:
    await interaction.followup.send(f"**{user.name} has never been reported**")

@bot.tree.command(name="remove-warn", description="[CS] Remove Warn A Member")
async def remove_warn(interaction:discord.Interaction, user:discord.Member):
  await view_admin(interaction.user)
  users1 = await get_admin_data()
  users = await warn_json()
  await get_warn(user)
  if users1[str(interaction.user.id)]["Administrator"] == 1:
    if str(user.id) in users:
      await interaction.response.defer()

      users.pop(str(user.id))
      with open('data/warnings.json','w+') as f:
        json.dump(users, f, indent=4)

      em = discord.Embed(title="City Roleplay | Moderation", description=f"Kamu Berhasil Menghapus Warn {user.mention}", color=BlueColor)
      em.set_thumbnail(url=f"{interaction.guild.icon.url}")
      await interaction.followup.send(embed=em)

      em = discord.Embed(title="City Roleplay | Moderation", description=f"Warn Kamu Berhasil Di Hapus", color=BlueColor)
      em.add_field(name="Server", value=f"{interaction.guild.name}", inline=False)
      em.add_field(name="Moderator", value=f"Customer Service", inline=False)
      em.set_thumbnail(url=f"{interaction.guild.icon.url}")
      await user.send(embed=em)
    else:
      em = discord.Embed(title="City Roleplay | Moderation", description=f"{user.mention} Tidak Mempunyai Warn", color=RedColor)
      em.set_thumbnail(url=f"{interaction.guild.icon.url}")
      await interaction.followup.send(embed=em)
    
  else:
    await interaction.response.defer(ephemeral=True)
    em = discord.Embed(title="Permission Not Found!", color=RedColor)
    em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
    await interaction.followup.send(embed=em, ephemeral=True)
    print(f"-> {interaction.user} Don't Have Permission | /r-warn")