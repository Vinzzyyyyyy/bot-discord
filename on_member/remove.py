from settings import *

@bot.event
async def on_member_remove(member):
    config = await get_config_data()
    Welcome = config["_Wave"]
    channel = bot.get_channel(Welcome)
    
    em = discord.Embed(description=f"Selamat Tinggal {member.mention}", color=RedColor)
    em.add_field(name="Member Leave:", value=f"{member.mention}", inline="false")
    em.add_field(name="Membercount:", value=f"{member.guild.member_count}", inline="false")
    em.set_footer(text=f"Selamat Tinggal {member}")
    em.set_thumbnail(url=f"{member.guild.icon.url}")
    await logs.send(embed=em)
    print(f"-> Member Telah Keluar | Total Member: {member.guild.member_count}")
    
    WelcomeLogs = config["L_JoinLeave"]
    logs = bot.get_channel(WelcomeLogs)
    em = discord.Embed(description=f"{member.mention} Telah Keluar Dari Server", color=discord.Color.green())
    em.add_field(name="Member:", value=f"{member.mention}", inline="false")
    em.add_field(name="Create At:", value=f"{member.created_at}", inline="false")
    em.set_thumbnail(url=f"{member.guild.icon.url}")
    await logs.send(embed=em)