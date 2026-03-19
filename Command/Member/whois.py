from settings import *

@bot.tree.command(name="user-information", description="Show User Information")
@app_commands.checks.cooldown(1, 3, key=lambda i: (i.guild_id, i.user.id))
async def help(interaction:discord.Interaction, user:discord.Member=None):
    if user == None:
        user = interaction.user
    await interaction.response.defer()
    em = discord.Embed(title="User Information", color=BlueColor)
    em.add_field(name="Username", value=user.name)
    em.add_field(name="Display Name", value=user.display_name)
    em.add_field(name="UserID", value=user.id)  
    em.add_field(name="Created At", value=user.created_at.strftime("%B %d %Y, %I:%M %p"))
    em.add_field(name="Joined At", value=user.joined_at.strftime("%B %d %Y, %I:%M %p"))
    em.set_thumbnail(url=f"{user.avatar.url}")
    await interaction.followup.send(embed=em, ephemeral=True)