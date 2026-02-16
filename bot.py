# bot1.py
# Panel + Rules/Info/Social/New + Welcome + Suggestions
# discord.py 2.x
# pip install -U discord.py

import os
import re
import json
from datetime import datetime, timezone

import discord
from discord.ext import commands

# =========================
# CONFIG
# =========================
TOKEN = os.getenv("TOKEN", "")

# Panel
PANEL_CHANNEL_ID = 1471983685703176376

# Welcome
WELCOME_CHANNEL_ID = 1429240464720134288
CHAT_CHANNEL_ID = 1471529008100282519
RULES_CHANNEL_ID = 1429240462014943243
SUPPORT_CHANNEL_ID = 1468769718029779146

# Suggestions
SUGGEST_CHANNEL_ID = 1429240482583678998
ADMIN_ROLE_ID = 1471958610526343188  # رتبة الإدارة للأزرار الإدارية

# لون الإمبد
EMBED_COLOR = 0xF1C95E  # #f1c95e

# صور (اختياري)
TURKI_IMAGE_URL = ""      # صورة تركي thumbnail (اختياري)
PANEL_BANNER_URL = ""     # بانر داخل البانل (اختياري)

# ايموجيات (اختياري)
WELCOME_EMOJI = str(discord.PartialEmoji(name="e", id=1458212400678440992))

# Social links + emojis
LINK_TIKTOK = "https://www.tiktok.com/@turkixg0?is_from_webapp=1&sender_device=pc"
LINK_WHATSAPP = "https://whatsapp.com/channel/0029VbBbXRz5fM5bQJk4fR2i"
LINK_INSTAGRAM = "https://www.instagram.com/turkixg1_b7?igsh=Y3ZlazN4a3B4eG40"
LINK_TWITTER = "https://x.com/turki_m18"
LINK_KICK = "https://kick.com/turkixg1-b7"

EMOJI_TIKTOK = "<:tiktok:1471977399083077672>"
EMOJI_INSTA  = "<:instagram:1471977324059689062>"
EMOJI_TWIT   = "<:twitter:1471977160884355145>"
EMOJI_WA     = "<:whatsapp:1471977202642845726>"
EMOJI_KICK   = "<:kick:1471977584433823934>"

# =========================
# TEXTS
# =========================
PANEL_TITLE = "TurkixG1 Community"
PANEL_TEXT = (
    "مرحبًا بك 👋\n\n"
    "اختر من الأزرار بالأسفل لعرض القوانين، معلومات السيرفر، السوشال ميديا، أو التقديم.\n\n"
    "⚠️ ممنوع منشن تركي أو أي ستريمر/صانع محتوى."
)

SERVER_RULES_TEXT = (
    "**📜 قوانين السيرفر**\n\n"
    "احترام جميع الأعضاء والآراء\n"
    "يمنع النشر بأي شكل (سيرفرات/قنوات/حسابات...)\n"
    "يمنع السب والتحريض على المشاكل والمظاهرات\n"
    "يمنع مضايقه الآخرين حتى لو كان مزاحًا\n"
    "يمنع استخدام (البلوقين) منعًا باتًا وعقوبته الحظر\n"
    "يمنع نشر التحذيرات أو محتوى التذاكر الخاصة بالدعم\n"
    "عدم إزعاج الإدارة إلا للضرورة\n"
    "يمنع المواضيع الخارجة عن حدود الآداب العامة\n"
    "يمنع طلب الرتب أو التلميح لذلك\n"
    "يمنع طلب المال أو أي شيء مماثل\n"
    "يمنع التطرق للمواضيع السياسية/الدينية/العرقية/العنصرية\n"
    "يمنع وضع صورة أو اسم مخل بآداب وعادات مجتمعنا\n"
    "يمنع الحرق (إلا البثوث)\n"
    "لكل شات وظيفة مخصصه — يمنع استخدام أي شات بطريقة مخالفة لوظيفته\n"
    "يمنع إعطاء حسابك لأشخاص آخرين\n"
    "يمنع البيع والشراء والترويج بجميع أنواعه\n"
    "يمنع السبام بكل أشكاله\n\n"
    "**ممنوع** تمنشن تركي أو الاستريمرز/صناع المحتوى\n"
    "يمنع تشفير السب وجلب سيرة الإهانات بأي شكل\n"
    "يمنع التدخل بالقرارات الإدارية أو التقليل منها\n"
    "عدم انتحال شخصية إداري/باور/ستريمر/رتبة شرفية\n\n"
    "**ملاحظات**\n"
    "يوجد قوانين خاصة لبعض الرومات — اضغط على الأزرار أسفل الرسالة\n"
    f"إذا عندك شكوى أو مشكلة توجه إلى <#{SUPPORT_CHANNEL_ID}> واطلب المساعدة\n"
    "لسنا مسؤولين عن المشكلات الخارجية الآتية من سيرفرات أخرى\n"
    "لسنا مسؤولين عن الأشخاص الذين لم يتطلعوا على القوانين"
)

PUBLIC_CHAT_RULES_TEXT = (
    "**🗨️ قوانين الشات العام**\n\n"
    "الحد المسموح للإيموجيات 15 فقط\n"
    "الحد المسموح للمنشن 10 فقط\n"
    "الحد المسموح بالحرف 350 وبعدها يحذفها البوت\n"
    "الحد المسموح للصور حسب حد ديسكورد الطبيعي\n"
    "مواضيع الحب ممنوعة بأي شكل\n"
    "يمنع منشن الإدارة العليا\n"
    "مسموح العربية والإنجليزية فقط (ممنوع لغة غير مفهومة)\n"
    "يمنع فتح المواضيع المشكوك فيها\n"
    "يمنع تشويه منظر الشات بأي شكل\n"
    "يمنع قول (أهينك) أو مشابه\n"
    "ممنوع انتحال شغل الإدارة أو إصدار أوامر بدل الإدارة"
)

EVENT_CHAT_RULES_TEXT = (
    "**🎉 قوانين شات الفعاليات**\n\n"
    "عدم الاحتجاج أو المظاهرات بجميع أشكالها.\n"
    "عدم التحالف بجميع أشكاله.\n"
    "يمنع الكراهية بجميع أشكالها.\n"
    "يمنع الحقد الطويل (فهي لعبة للمرح فقط).\n"
    "تم حذف أي شيء فيه (مافيا) أو أسماء ألعاب حسب طلبك.\n"
)

NEW_TEXT = (
    "🍀 **New (بداية لك في السيرفر)**\n\n"
    "تحتاج تتعرف على أقسام السيرفر والأنظمة والقوانين الموجودة.\n\n"
    "✅ عندك مشكلة / استفسار / شكوى / فتح كلان؟\n"
    f"تفضل اذهب إلى <#{SUPPORT_CHANNEL_ID}> وسيكون معك فريق الإدارة.\n\n"
    "رحلة سعيدة يا أسطور 💛"
)

SOCIAL_TEXT = (
    "🌐 **وسائل التواصل الاجتماعي**\n\n"
    f"{EMOJI_KICK} **[Kick]({LINK_KICK})**\n"
    f"{EMOJI_TWIT} **[Twitter (X)]({LINK_TWITTER})**\n"
    f"{EMOJI_INSTA} **[Instagram]({LINK_INSTAGRAM})**\n"
    f"{EMOJI_WA} **[WhatsApp]({LINK_WHATSAPP})**\n"
    f"{EMOJI_TIKTOK} **[TikTok]({LINK_TIKTOK})**\n"
)

INFO_FULL_TEXT = (
    "🌟 **دليل أقسام سيرفر TurkixG1 Community** 🌟\n\n"
    "📢 **الأقسام الإدارية والمهمة:**\n"
    f"👋 الترحيب: <#{WELCOME_CHANNEL_ID}>\n"
    "📰 الأخبار: <#1469461333215936603>\n"
    "🎉 الافنتات: <#1469461242153271316>\n"
    f"💡 الاقتراحات: <#{SUGGEST_CHANNEL_ID}>\n"
    "📿 الأذكار: <#1429240502452097067>\n"
    f"ℹ️ عن السيرفر (الواجهة/البانل): <#{PANEL_CHANNEL_ID}>\n\n"
    "💬 **أقسام الشات والمحتوى:**\n"
    f"💬 الشات العام: <#{CHAT_CHANNEL_ID}>\n"
    "😂 ميمز: <#1429240477831532746>\n"
    "🎨 تصاميم: <#1445086880545767505>\n"
    "🎥 لقطات من البث (Clips): <#1468695351161786522>\n"
    "🖼️ صور للمشاركة: <#1429240476367585433>\n"
    "🏆 مسابقات: <#1429240469639921807>\n"
    "⭐ لفل: <#1429240470630043743>\n\n"
    "✨ **ملاحظات:**\n"
    "لكل روم وظيفة مخصصة — التزم باستخدامه الصحيح.\n"
    "اقرأ القوانين قبل المشاركة.\n"
    f"أي استفسار أو مشكلة توجه للدعم: <#{SUPPORT_CHANNEL_ID}>"
)

# =========================
# Suggestions state (تصويت واحد فقط)
# =========================
SUGG_STATE_FILE = "suggestions_state.json"
# structure:
# { "message_id": { "votes": { "user_id":"yes|no" }, "status":"open|accepted|rejected", "counts":{"yes":0,"no":0} } }

def load_sugg_state() -> dict:
    if not os.path.exists(SUGG_STATE_FILE):
        return {}
    try:
        with open(SUGG_STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def save_sugg_state(data: dict):
    try:
        with open(SUGG_STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

sugg_state = load_sugg_state()

# =========================
# Bot setup
# =========================
intents = discord.Intents.default()
intents.members = True
intents.message_content = True  # لازم للاقتراحات

bot = commands.Bot(command_prefix="!", intents=intents)

# =========================
# Embeds
# =========================
def panel_embed() -> discord.Embed:
    e = discord.Embed(title=PANEL_TITLE, description=PANEL_TEXT, color=EMBED_COLOR)
    if TURKI_IMAGE_URL:
        e.set_thumbnail(url=TURKI_IMAGE_URL)
    if PANEL_BANNER_URL:
        e.set_image(url=PANEL_BANNER_URL)
    return e

def basic_embed(title: str, desc: str) -> discord.Embed:
    e = discord.Embed(title=title, description=desc, color=EMBED_COLOR)
    if TURKI_IMAGE_URL:
        e.set_thumbnail(url=TURKI_IMAGE_URL)
    return e

# =========================
# Panel Views (Ephemeral)
# =========================
class PanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Server Rules", style=discord.ButtonStyle.danger, emoji="📜", custom_id="panel_rules", row=0)
    async def rules(self, interaction: discord.Interaction, _):
        await interaction.response.send_message(
            embed=basic_embed("📜 Server Rules", SERVER_RULES_TEXT),
            view=RulesSubView(),
            ephemeral=True
        )

    @discord.ui.button(label="Read Information", style=discord.ButtonStyle.primary, emoji="🗺️", custom_id="panel_info", row=0)
    async def info(self, interaction: discord.Interaction, _):
        await interaction.response.send_message(
            embed=basic_embed("🗺️ Read Information", INFO_FULL_TEXT),
            ephemeral=True
        )

    @discord.ui.button(label="Social Media", style=discord.ButtonStyle.secondary, emoji="🌐", custom_id="panel_social", row=0)
    async def social(self, interaction: discord.Interaction, _):
        await interaction.response.send_message(
            embed=basic_embed("🌐 Social Media", SOCIAL_TEXT),
            ephemeral=True
        )

    @discord.ui.button(label="New?", style=discord.ButtonStyle.secondary, emoji="🍀", custom_id="panel_new", row=1)
    async def new(self, interaction: discord.Interaction, _):
        await interaction.response.send_message(
            embed=basic_embed("🍀 New?", NEW_TEXT),
            ephemeral=True
        )

    @discord.ui.button(label="Apply", style=discord.ButtonStyle.success, emoji="📝", custom_id="panel_apply", row=1)
    async def apply(self, interaction: discord.Interaction, _):
        # في هذا البوت 1 نخليه يوجههم بس (التقديمات في بوت 2)
        await interaction.response.send_message(
            embed=basic_embed("📝 Apply", "التقديمات موجودة في قسم التقديمات ✅"),
            ephemeral=True
        )

class RulesSubView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Public Chat Rules", style=discord.ButtonStyle.secondary, custom_id="rules_public", row=0)
    async def public(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("🗨️ Public Chat Rules", PUBLIC_CHAT_RULES_TEXT),
            view=RulesBackView()
        )

    @discord.ui.button(label="Event Chat Rules", style=discord.ButtonStyle.secondary, custom_id="rules_event", row=0)
    async def event(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("🎉 Event Chat Rules", EVENT_CHAT_RULES_TEXT),
            view=RulesBackView()
        )

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️", custom_id="rules_back", row=1)
    async def back(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("📜 Server Rules", SERVER_RULES_TEXT),
            view=RulesSubView()
        )

class RulesBackView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️", custom_id="rules_back2")
    async def back(self, interaction: discord.Interaction, _):
        await interaction.response.edit_message(
            embed=basic_embed("📜 Server Rules", SERVER_RULES_TEXT),
            view=RulesSubView()
        )

# =========================
# Panel Upsert
# =========================
async def upsert_panel_message():
    ch = bot.get_channel(PANEL_CHANNEL_ID)
    if not isinstance(ch, discord.TextChannel):
        return

    async for msg in ch.history(limit=50):
        if msg.author == bot.user and msg.embeds:
            await msg.edit(embed=panel_embed(), view=PanelView())
            return

    await ch.send(embed=panel_embed(), view=PanelView())

# =========================
# Suggestions
# =========================
def make_sugg_embed(author: discord.Member, text: str, yes: int = 0, no: int = 0, status: str = "open") -> discord.Embed:
    title = "💡 اقتراح جديد"
    if status == "accepted":
        title = "✅ اقتراح (تم قبوله من الإدارة)"
    elif status == "rejected":
        title = "❌ اقتراح (تم رفضه من الإدارة)"

    e = discord.Embed(
        title=title,
        description=text,
        color=EMBED_COLOR
    )
    e.set_footer(text=f"By {author.display_name} • ✅ {yes} | ❌ {no}")
    e.timestamp = datetime.now(timezone.utc)
    e.set_thumbnail(url=author.display_avatar.url)
    return e

def get_counts(msg_id: int):
    rec = sugg_state.get(str(msg_id), {})
    counts = rec.get("counts", {"yes": 0, "no": 0})
    return int(counts.get("yes", 0)), int(counts.get("no", 0))

async def update_sugg_message(message: discord.Message, author: discord.Member):
    rec = sugg_state.get(str(message.id), {})
    status = rec.get("status", "open")
    yes, no = get_counts(message.id)
    content = message.embeds[0].description if message.embeds else ""
    await message.edit(embed=make_sugg_embed(author, content, yes=yes, no=no, status=status), view=build_sugg_view(message.id, status))

def build_sugg_view(msg_id: int, status: str):
    # إذا قرار نهائي: اقفل الأزرار
    disabled = status in {"accepted", "rejected"}

    view = discord.ui.View(timeout=None)

    # Row 0: تصويت الأعضاء
    view.add_item(discord.ui.Button(
        label="موافقة", style=discord.ButtonStyle.success, emoji="✅",
        custom_id=f"sugg_yes:{msg_id}", disabled=disabled, row=0
    ))
    view.add_item(discord.ui.Button(
        label="رفض", style=discord.ButtonStyle.danger, emoji="❌",
        custom_id=f"sugg_no:{msg_id}", disabled=disabled, row=0
    ))

    # Row 1: قرار الإدارة
    view.add_item(discord.ui.Button(
        label="قبول الإدارة", style=discord.ButtonStyle.success, emoji="🟩",
        custom_id=f"admin_accept:{msg_id}", disabled=disabled, row=1
    ))
    view.add_item(discord.ui.Button(
        label="رفض الإدارة", style=discord.ButtonStyle.danger, emoji="🟥",
        custom_id=f"admin_reject:{msg_id}", disabled=disabled, row=1
    ))

    return view

@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    # Suggestions channel
    if message.channel.id == SUGGEST_CHANNEL_ID:
        # ignore empty
        if not message.content or not message.content.strip():
            return

        # احذف رسالة العضو
        try:
            await message.delete()
        except discord.Forbidden:
            # لو ما عنده صلاحية، نكمل بدون حذف
            pass
        except discord.NotFound:
            pass

        # ارسل الإمبد
        ch = message.channel
        author = message.author if isinstance(message.author, discord.Member) else None
        if not author:
            return

        sent = await ch.send(
            embed=make_sugg_embed(author, message.content, yes=0, no=0, status="open"),
            view=build_sugg_view(msg_id=0, status="open")  # بنعدلها بعد الإرسال
        )

        # سجل الحالة
        sugg_state[str(sent.id)] = {
            "votes": {},  # user_id -> "yes"/"no"
            "status": "open",
            "counts": {"yes": 0, "no": 0},
            "author_id": author.id
        }
        save_sugg_state(sugg_state)

        # عدّل الرسالة عشان تصير custom_ids صحيحة فيها msg_id
        await sent.edit(view=build_sugg_view(sent.id, "open"))
        return

    await bot.process_commands(message)

# =========================
# Component interactions for suggestions
# =========================
def has_admin_role(member: discord.Member) -> bool:
    return any(r.id == ADMIN_ROLE_ID for r in member.roles)

@bot.event
async def on_interaction(interaction: discord.Interaction):
    if interaction.type != discord.InteractionType.component:
        return

    cid = None
    if interaction.data:
        cid = interaction.data.get("custom_id")
    if not cid:
        return

    # suggestions buttons
    # formats:
    #  - sugg_yes:MSGID
    #  - sugg_no:MSGID
    #  - admin_accept:MSGID
    #  - admin_reject:MSGID
    parts = cid.split(":")
    if len(parts) != 2:
        return

    action, msgid_str = parts
    if not msgid_str.isdigit():
        return
    msg_id = int(msgid_str)

    rec = sugg_state.get(str(msg_id))
    if not rec:
        return await interaction.response.send_message("هذا الاقتراح قديم أو غير مسجل.", ephemeral=True)

    status = rec.get("status", "open")
    if status in {"accepted", "rejected"}:
        return await interaction.response.send_message("تم اتخاذ قرار نهائي لهذا الاقتراح.", ephemeral=True)

    # fetch original message
    try:
        msg = await interaction.channel.fetch_message(msg_id)  # نفس الروم
    except Exception:
        msg = None

    # Voting
    if action in {"sugg_yes", "sugg_no"}:
        voter_id = str(interaction.user.id)
        if voter_id in rec.get("votes", {}):
            return await interaction.response.send_message("تصويتك مسجل مسبقًا (مسموح تفاعل واحد فقط).", ephemeral=True)

        choice = "yes" if action == "sugg_yes" else "no"
        rec.setdefault("votes", {})[voter_id] = choice
        rec.setdefault("counts", {"yes": 0, "no": 0})[choice] = int(rec["counts"].get(choice, 0)) + 1
        sugg_state[str(msg_id)] = rec
        save_sugg_state(sugg_state)

        # update embed footer counts
        if msg and msg.embeds:
            author_id = int(rec.get("author_id", 0))
            author = interaction.guild.get_member(author_id) if interaction.guild else None
            if author:
                yes = int(rec["counts"].get("yes", 0))
                no = int(rec["counts"].get("no", 0))
                await msg.edit(embed=make_sugg_embed(author, msg.embeds[0].description or "", yes=yes, no=no, status="open"))
        return await interaction.response.send_message("تم تسجيل تصويتك ✅", ephemeral=True)

    # Admin decision
    if action in {"admin_accept", "admin_reject"}:
        if not isinstance(interaction.user, discord.Member) or not has_admin_role(interaction.user):
            return await interaction.response.send_message("هذا الزر مخصص للإدارة فقط.", ephemeral=True)

        rec["status"] = "accepted" if action == "admin_accept" else "rejected"
        sugg_state[str(msg_id)] = rec
        save_sugg_state(sugg_state)

        # update message: title + disable buttons
        if msg and msg.embeds:
            author_id = int(rec.get("author_id", 0))
            author = interaction.guild.get_member(author_id) if interaction.guild else None
            if author:
                yes = int(rec["counts"].get("yes", 0))
                no = int(rec["counts"].get("no", 0))
                status2 = rec["status"]
                await msg.edit(
                    embed=make_sugg_embed(author, msg.embeds[0].description or "", yes=yes, no=no, status=status2),
                    view=build_sugg_view(msg_id, status2)
                )

        return await interaction.response.send_message("تم اتخاذ القرار ✅", ephemeral=True)

# =========================
# Welcome
# =========================
@bot.event
async def on_member_join(member: discord.Member):
    ch = member.guild.get_channel(WELCOME_CHANNEL_ID)
    if not isinstance(ch, discord.TextChannel):
        return

    e = discord.Embed(title="👋 Welcome!", color=EMBED_COLOR)
    e.description = (
        f"Welcome {member.mention}!\n\n"
        f"💬 **Say Hi in** <#{CHAT_CHANNEL_ID}>\n"
        f"📜 **Check Rules** <#{RULES_CHANNEL_ID}>\n"
        f"🛠️ **Support in** <#{SUPPORT_CHANNEL_ID}>\n\n"
        f"{WELCOME_EMOJI}\n\n"
        f"Member #{member.guild.member_count}"
    )
    e.set_thumbnail(url=member.display_avatar.url)  # مكان صورة العضو
    await ch.send(embed=e)

# =========================
# Ready
# =========================
@bot.event
async def on_ready():
    # سجّل الـ Views الثابتة
    bot.add_view(PanelView())
    bot.add_view(RulesSubView())
    bot.add_view(RulesBackView())

    print(f"Logged in as {bot.user}")
    await upsert_panel_message()

# =========================
# RUN
# =========================
if not TOKEN:
    raise RuntimeError("حط TOKEN في Railway Variables باسم TOKEN.")
bot.run(TOKEN)
