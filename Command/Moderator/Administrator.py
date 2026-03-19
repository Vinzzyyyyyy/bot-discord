from settings import *
import asyncio as asy
import traceback

@bot.tree.command(name="purge", description="Deletes a specified messages")
async def purge(interaction:discord.Interaction, amount: int):
  await interaction.response.defer(ephemeral=True)
  await view_admin(interaction.user)
  users = await get_admin_data()
  if users[str(interaction.user.id)]["Administrator"] == 1:
    if amount < 1001:
      await interaction.delete_original_response()
      await interaction.channel.purge(limit=amount)
      await asy.sleep(2)
      em = discord.Embed(title="Information", color=GreenColor)
      em.add_field(name="", value=f"Successfully Removed {amount} Messages", inline=False)
      em.set_thumbnail(url=f"{interaction.guild.icon.url}")
      await interaction.followup.send(embed=em, ephemeral=True)

    if amount > 1000:
      em = discord.Embed(title="Information", color=RedColor)
      em.add_field(name="", value=f"Cant Removed {amount} Messages ||Max: 1000||", inline=False)
      await interaction.followup.send(embed=em, ephemeral=True)
  else:
    em = discord.Embed(title="Permission Not Found!", color=RedColor)
    em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
    em.set_thumbnail(url=f"{interaction.guild.icon.url}")
    await interaction.followup.send(embed=em, ephemeral=True)
    print(f"-> {interaction.user} Don't Have Permission | /purge {amount}")

@bot.tree.command(name="say", description="Send Messages")
async def say(interaction:discord.Interaction, messages:str):
    await view_admin(interaction.user)
    await interaction.response.defer(ephemeral=True)
    users = await get_admin_data()
    if users[str(interaction.user.id)]["Administrator"] == 1:
        em = discord.Embed(color=WarningColor)
        em.add_field(name="", value=f"Sending Messages...", inline="false")
        await interaction.followup.send(embed=em, ephemeral=True)
        sleep(1)
        await interaction.delete_original_response()
        await interaction.channel.send(messages)
        print(f"-> Send Messages In {interaction.channel.id} | {interaction.user.id}")
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /say {messages} | Channel: {interaction.channel}")

@bot.tree.command(name="role", description="Add/Remove Role")
@app_commands.choices(choice=[
    app_commands.Choice(name="Add Role", value="add"),
    app_commands.Choice(name="Remove Role", value="remove")])
async def roles(interaction:discord.Interaction, member:discord.Member, choice:str, role:discord.Role):
    await interaction.response.defer(ephemeral=True)
    await view_admin(interaction.user)
    users = await get_admin_data()
    if users[str(interaction.user.id)]["Administrator"] == 1:
        if choice == "add":
          await member.add_roles(role)
          em = discord.Embed(title="Added Role", color=GreenColor)
          em.add_field(name="", value=f"-> Successfully Added {role.mention} To {member.mention}!")
          await interaction.followup.send(embed=em, ephemeral=True)
          print(f"-> Added {role} To {member.id}")
        elif choice == "remove":
          await member.remove_roles(role)
          em = discord.Embed(title="Removed Role", color=RedColor)
          em.add_field(name="", value=f"-> Successfully Remove {role.mention} From {member.mention}!")
          await interaction.followup.send(embed=em, ephemeral=True)
          print(f"-> Remove {role} From {member.id}")
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /add-role {role} {member}")

@bot.tree.command(name="channel-control", description="Channel Control")
@app_commands.choices(choice=[
    app_commands.Choice(name="Lock Specified Channel", value="lock"),
    app_commands.Choice(name="UnLock Specified Channel", value="unlock")])
async def channel_config(interaction:discord.Interaction, choice:str, channel:discord.TextChannel=None):
    await interaction.response.defer(ephemeral=True)
    await view_admin(interaction.user)
    users = await get_admin_data()
    if users[str(interaction.user.id)]["Administrator"] == 1:
        channel = channel or interaction.channel
        overwrite = channel.overwrites_for(interaction.guild.default_role)
        if choice == "lock":
            overwrite.send_messages = False
            await channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
            em = discord.Embed(color=RedColor)
            em.add_field(name="", value="Channel Locked", inline=False)
            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
            await channel.send(embed=em)
            em = discord.Embed(color=WarningColor)
            em.add_field(name="", value="Success Locked Channel")
            await interaction.followup.send(embed=em, ephemeral=True)
            print(f"-> Locked {channel.id} | {interaction.user}")
        elif choice == "unlock":
            overwrite.send_messages = True
            await channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
            em = discord.Embed(color=GreenColor)
            em.add_field(name="", value="Channel UnLocked", inline=False)
            em.set_thumbnail(url=f"{interaction.guild.icon.url}")
            await channel.send(embed=em)
            em = discord.Embed(color=WarningColor)
            em.add_field(name="", value="Success UnLocked Channel")
            await interaction.followup.send(embed=em, ephemeral=True)
            print(f"-> UnLocked {channel.id} | {interaction.user}")
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        em.set_thumbnail(url=f"{interaction.guild.icon.url}")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /channel-control")

@bot.tree.command(name="config-logs", description="Setting a channel logs")
async def say(interaction:discord.Interaction, wave_channel:discord.TextChannel, antiads_logs:discord.TextChannel, message_logs:discord.TextChannel, punishment:discord.TextChannel, ticket_logs:discord.TextChannel, key_logs:discord.TextChannel, wave_logs:discord.TextChannel, logs_verify:discord.TextChannel, ban_logs:discord.TextChannel):
    await view_admin(interaction.user)
    await interaction.response.defer(ephemeral=True)
    users = await get_admin_data()
    config = await get_config_data()
    if users[str(interaction.user.id)]["Administrator"] == 1:
        config = await get_config_data()
        config["L_Verify"] = int(logs_verify.id)
        config["L_Ban"] = int(ban_logs.id)
        config["_Wave"] = int(wave_channel.id)
        config["L_AntiADS"] = int(antiads_logs.id)
        config["L_Messages"] = int(message_logs.id)
        config["L_Punishment"] = int(punishment.id)
        config["L_Ticket"] = int(ticket_logs.id)
        config["L_Key"] = int(key_logs.id)
        config["L_JoinLeave"] = int(wave_logs.id)

        with open("data/Config.json", 'w') as f:
            json.dump(config, f, indent=4)
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /config-setting | Channel: {interaction.channel}")

@bot.tree.command(name="config-role", description="Setting a role")
async def say(interaction:discord.Interaction, customerservice:discord.Role, verified:discord.Role, civilian:discord.Role):
    await view_admin(interaction.user)
    await interaction.response.defer(ephemeral=True)
    users = await get_admin_data()
    config = await get_config_data()
    if users[str(interaction.user.id)]["Administrator"] == 1:
        config = await get_config_data()
        config["Customerservice"] = int(customerservice.id)
        config["Verified"] = int(verified.id)
        config["Civilian"] = int(civilian.id)

        with open("data/Config.json", 'w') as f:
            json.dump(config, f, indent=4)
    else:
        em = discord.Embed(title="Permission Not Found!", color=RedColor)
        em.add_field(name="", value=f"You Dont Have Any Permissions To Use This Command!")
        await interaction.followup.send(embed=em, ephemeral=True)
        print(f"-> {interaction.user} Don't Have Permission | /config-setting | Channel: {interaction.channel}")