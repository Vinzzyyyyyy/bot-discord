from settings import *

@bot.tree.command(name="avatar",description="Get user avatar")
@app_commands.checks.cooldown(1, 3, key=lambda i: (i.guild_id, i.user.id))
async def avatar(interaction:discord.Interaction, member:discord.Member):
    await interaction.response.defer()
    await interaction.followup.send(member.display_avatar)
    print(f"[Avatar Command] -> Memunculkan Avatar {member}")