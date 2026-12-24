# Story bank 05 (25 Dec, owner): instead of the contact cards that only asked people to message us,
#  - "ask" cards: a suggestion box ("which topic should our next reel be on? reply to this story"). Replies are saved as
#    content requests for the script writers, and the good ones become reels.
#  - "engage" cards: a question about one topic that people answer from their own life (a reply starts a chat on that topic).
# No facts, numbers or prices here, so nothing to go out of date. Posted by the worker: engage cards in the afternoon slot on
# alternate days (quiz on the others), ask cards in the evening slot (9 PM is our best hour).
T = []
def ask(id, line, hint): T.append(dict(id=id, kind="ask", line=line, hint=hint))
def engage(id, topic, q, hint): T.append(dict(id=id, kind="engage", topic=topic, q=q, hint=hint))

# ---------------- suggestion box (all topics) ----------------
ask("a001", "അടുത്ത reel ഏത്\nവിഷയത്തിൽ വേണം?", "GST, കമ്പനി രജിസ്ട്രേഷൻ, ലോൺ, ജോലിക്കാർ... എന്തും")
ask("a002", "നിങ്ങളെ കുഴപ്പിക്കുന്ന\nഒരു ബിസിനസ് സംശയം\nപറയൂ", "നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും")
ask("a003", "ഏത് പേപ്പർ വർക്കാണ്\nനിങ്ങൾക്ക് ഏറ്റവും\nതലവേദന?", "അതിനെക്കുറിച്ച് അടുത്ത reel ചെയ്യാം")
ask("a004", "ഞങ്ങളുടെ reels-ൽ\nഎന്താണ് ഇനി\nവേണ്ടത്?", "പുതിയ വിഷയം, പുതിയ രീതി, എന്തും പറയൂ")
ask("a005", "ബിസിനസ് തുടങ്ങുമ്പോൾ\nആരും പറഞ്ഞുതരാത്ത\nഒരു കാര്യം?", "നിങ്ങളുടെ അനുഭവം reel ആക്കാം (പേര് പറയില്ല)")
ask("a006", "ഗൾഫിൽ നിന്ന് നാട്ടിൽ\nബിസിനസ് തുടങ്ങാൻ\nഎന്താണ് അറിയേണ്ടത്?", "നിങ്ങളുടെ ചോദ്യം reel ആയി വരും")

# ---------------- topic questions ----------------
engage("g9e01", "gst", "GST-യിൽ നിങ്ങൾക്ക്\nഏറ്റവും കൺഫ്യൂഷൻ\nഎന്താണ്?", "രജിസ്ട്രേഷൻ, റിട്ടേൺ, ബിൽ... ഒറ്റ വാക്കിൽ മതി")
engage("g9e02", "gst", "GST ഇല്ലാത്തതുകൊണ്ട്\nഒരു ഓർഡർ\nനഷ്ടപ്പെട്ടിട്ടുണ്ടോ?", "അതെ / ഇല്ല എന്ന് reply ചെയ്യൂ")
engage("rc9e01", "roc", "കമ്പനിയുടെ വാർഷിക\nഫയലിംഗ് ആരാണ്\nനോക്കുന്നത്?", "ഞാൻ തന്നെ / CA / ആരും ഇല്ല")
engage("v9e01", "inv", "ഇൻവെസ്റ്ററോട്\nസംസാരിക്കുമ്പോൾ\nഏറ്റവും പേടി എന്താണ്?", "ഒറ്റ വാക്കിൽ reply ചെയ്യൂ")
engage("py9e01", "pay", "ജോലിക്കാരുടെ PF, ESI\nഇപ്പോൾ\nനോക്കുന്നത് ആരാണ്?", "ഞാൻ / അക്കൗണ്ടന്റ് / ഇതുവരെ തുടങ്ങിയില്ല")
engage("pv9e01", "nri", "നാട്ടിൽ ബിസിനസ്\nതുടങ്ങാൻ ഏറ്റവും\nവലിയ തടസ്സം?", "സമയം / പേപ്പർ / ആളെ കിട്ടാൻ / പണം")
engage("y9e01", "ud", "Udyam രജിസ്ട്രേഷൻ\nഎടുത്തിട്ടുണ്ടോ?", "ഉണ്ട് / ഇല്ല / എന്താണത്?")
engage("tm9e01", "tm", "നിങ്ങളുടെ ബ്രാൻഡ് പേര്\nആരെങ്കിലും കോപ്പി\nചെയ്താൽ എന്ത് ചെയ്യും?", "നിങ്ങളുടെ ഉത്തരം reply ചെയ്യൂ")
engage("dp9e01", "dpr", "ബാങ്ക് ലോണിന്\nപോയിട്ടുണ്ടോ?\nഎന്താണ് സംഭവിച്ചത്?", "കിട്ടി / കിട്ടിയില്ല / ഇനി പോകണം")
engage("cf9e01", "cfa", "പാർട്ണറുമായി\nഎഴുതി വെച്ച\nകരാർ ഉണ്ടോ?", "ഉണ്ട് / ഇല്ല / വാക്കാൽ മാത്രം")
engage("fs9e01", "fssai", "ഫുഡ് ബിസിനസ്\nചെയ്യുന്നുണ്ടോ?\nലൈസൻസ് എടുത്തോ?", "ഉണ്ട് / ഇല്ല / തുടങ്ങാൻ പോകുന്നു")
engage("hk9e01", "hacks", "ബിസിനസിൽ നിങ്ങൾ\nപഠിച്ച ഏറ്റവും വലിയ\nപാഠം?", "ഒരു വരിയിൽ reply ചെയ്യൂ")
