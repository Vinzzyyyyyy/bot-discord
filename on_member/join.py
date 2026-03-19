from settings import *

@bot.event
async def on_member_join(member):
    config = await get_config_data()
    Welcome = config["_Wave"]
    channel = bot.get_channel(Welcome)

    em = discord.Embed(description=f"Selamat Datang {member.mention}, Jangan Lupa Verifikasi Di <#1216246524455948319> Yak!", color=0xFE88FF)
    em.add_field(name="Member Joined:", value=f"{member.mention}", inline="false")
    em.add_field(name="Membercount:", value=f"{member.guild.member_count}", inline="false")
    em.set_footer(text=f"Welcome {member} Semoga Betah Ya.. Love U")
    em.set_thumbnail(url=f"{member.guild.icon.url}")
    await channel.send(embed=em)
    print(f"-> Member Baru Bergabung | Total Member: {member.guild.member_count}")
    await view_admin(member)
    
    WelcomeLogs = config["L_JoinLeave"]
    logs = bot.get_channel(WelcomeLogs)
    em = discord.Embed(description=f"Member Baru Telah Bergabung", color=discord.Color.green())
    em.add_field(name="Member:", value=f"{member.mention}", inline="false")
    em.add_field(name="Create At:", value=f"{member.created_at}", inline="false")
    em.set_thumbnail(url=f"{member.guild.icon.url}")
    await logs.send(embed=em)