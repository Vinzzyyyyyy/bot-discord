from settings import *
@bot.tree.command(name="verify", description="Verification System")
async def verification(interaction:discord.Interaction, choice:str, message_id:str=None, channel:discord.TextChannel=None):
    Modal = RoVerify()
    Modal.user = interaction.user
    await interaction.response.send_modal(Modal)

class RoVerify(discord.ui.Modal, title="SSR VERIFICATION"):
    verify = discord.ui.TextInput(
        style=discord.TextStyle.short,
        label="Roblox Username",
        required=True
    )
    async def on_submit(self, interaction: discord.Interaction):
        users = await load_verify()
        if int(self.verify.value) == users[str(interaction.user.id)]["Code"]:
            config = await get_config_data()
            await interaction.response.defer(ephemeral=True)
            if config["Verified"] not in [y.id for y in interaction.user.roles]:
                await interaction.user.add_roles(interaction.user.guild.get_role(config["Verified"]))
                em = discord.Embed(title="Verification", color=GreenColor)
                em.add_field(name="", value=f"You've Been Successfully Verified!")
                await interaction.followup.send(embed=em, ephemeral = True)
                users[str(interaction.user.id)]["Status"] = 1
                with open("Verification/username.json", 'w') as f:
                    json.dump(users, f, indent=4)
                logschannel = bot.get_channel(config["L_Verify"])
                em = discord.Embed(title="Verification", color=GreenColor)
                em.add_field(name="", value=f"{interaction.user.mention} Berhasil Terverifikasi")
                await logschannel.send(embed=em)
                print(f"-> {interaction.user} Berhasil Terverifikasi | UserID: {interaction.user.id}")
            else:
                em = discord.Embed(title="Verification", color=RedColor)
                em.add_field(name="", value=f"You've Been Verified!")
                await interaction.followup.send(embed=em, ephemeral = True)
                print(f"-> {interaction.user} Telah Terverifikasi | UserID: {interaction.user.id}")
        else:
            await interaction.response.defer(ephemeral=True)
            em = discord.Embed(title=f"Verification", description=f"##ERROR\nUsername {self.verify.value} Not Found", color=BlueColor)
            await interaction.followup.send(embed=em, ephemeral=True)