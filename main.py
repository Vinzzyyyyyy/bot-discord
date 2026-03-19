from WL import *
from autlogs import *
from anti_ads import *
from on_member.loader import *
from Command.loader import *
from settings import *
from Verification.verify import *


async def status_task():
    while True:
        totalmembers = 0
        onlinemembers = 1
        for guild in bot.guilds:
            totalmembers += guild.member_count
        for guild in bot.guilds:
            for member in guild.members:
                if member.status != discord.Status.offline:
                    onlinemembers += 1
        await bot.change_presence(activity = discord.Activity(type = discord.ActivityType.watching,name = f'{onlinemembers}/{totalmembers-2} Members'))
        await asyncio.sleep(5)
@bot.event
async def on_ready():
    bot.add_view(Verification())
    bot.add_view(AdminRobloxApprove())
    
    bot.add_view(CreateTicket())
    bot.add_view(CloseButton())
    bot.add_view(TrashButton())
    bot.add_view(Whitelist())
    
    bot.loop.create_task(status_task())
    await bot.tree.sync()
    print("-> [System] Online & Persistent Views Loaded")
    

    #CH = bot.get_channel(1216163449713856584)
    #em = discord.Embed(title="BOT ONLINE", description="Bot Is Up, No Update Found", color=GreenColor)
    #await CH.send(embed=em)
    
bot.run(MAINBOTSSR)