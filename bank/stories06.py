# Story bank 06 (25 Dec, owner): our own two offers, the only stories that may show a price (set by the owner).
#  - ROOM: waitlist for the Rejection List Navigator Room (Rs 199/month basic plan, launches at 50 sign-ups, refer a friend
#    who joins = first 2 months free).
#  - BUILD: app / website / software development at Rs 10,000 per month for the duration of the development.
# A reply with the keyword starts the bot's waitlist or developer conversation. Posted in the evening slot, in turn with the
# suggestion box.
T = []
def offer(id, kw, line, hint): T.append(dict(id=id, kind="offer", kw=kw, line=line, hint=hint))

offer("o001", "ROOM", "കമ്പനിയുടെ എല്ലാ\nപേപ്പറുകളും ഒരു\nറൂമിൽ, റെഡിയായി", "Navigator Room: ഇൻവെസ്റ്റർ, ബാങ്ക്, ഗ്രാന്റ് എന്നിവയ്ക്ക് വേണ്ടതെല്ലാം. മാസം Rs.199. 50 പേർ ചേർന്നാൽ ലോഞ്ച്.")
offer("o002", "ROOM", "ഏത് ഡോക്യുമെന്റ്\nകുറവാണെന്ന്\nറൂം പറഞ്ഞുതരും", "കുറവുള്ളതിന്റെ ലിസ്റ്റും ഓരോ ഡെഡ്‌ലൈനും മുന്നേ ഓർമ്മിപ്പിക്കും. ബേസിക് പ്ലാൻ മാസം Rs.199.")
offer("o003", "ROOM", "ഫ്രണ്ടിനെ ചേർക്കൂ,\n2 മാസം ഫ്രീ", "Navigator Room വെയിറ്റ്‌ലിസ്റ്റിൽ നിങ്ങളുടെ കോഡ് വഴി ഒരാൾ ചേർന്നാൽ ആദ്യ 2 മാസം ഫ്രീ.")
offer("o004", "ROOM", "50 പേർ ആയാൽ\nNavigator Room\nതുറക്കും", "വെയിറ്റ്‌ലിസ്റ്റിൽ ചേരുന്നത് ഫ്രീ. ലോഞ്ച് ആകുമ്പോൾ മാസം Rs.199.")
offer("o101", "BUILD", "ആപ്പ് ഉണ്ടാക്കാൻ\nഒറ്റയടിക്ക് ലക്ഷങ്ങൾ\nവേണ്ട", "മാസം Rs.10,000 മാത്രം, ഡെവലപ്‌മെന്റ് തീരുന്നത് വരെ. ബാക്കി പണം മാർക്കറ്റിംഗിന്.")
offer("o102", "BUILD", "ബിസിനസ് അറിയുന്നവർ\nഉണ്ടാക്കുന്ന ആപ്പും\nവെബ്സൈറ്റും", "കസ്റ്റമർക്ക് ആദ്യം വേണ്ടത് ആദ്യം. മാസം Rs.10,000 പ്ലാൻ.")
offer("o103", "BUILD", "ഡെവലപ്‌മെന്റിന്\nകാശ് തീർന്നു,\nമാർക്കറ്റിംഗിന് ഇല്ല?", "ഇനി അങ്ങനെ വേണ്ട: മാസം Rs.10,000-ന് ഞങ്ങൾ ഉണ്ടാക്കിത്തരാം.")
