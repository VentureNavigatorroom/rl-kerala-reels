# Data room toon 03 (30 Nov): "നിഖിലിന്റെ ആദ്യ ഫണ്ടിംഗ്", eps 9-10 (CURRICULUM dr angle 8: due diligence Q&A). Facts only from topics.FACTS_DR. Never promise funding, an investor, a valuation or a timeline; no fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_DATAROOM, CTA_DILIGENCE = topics.CTA_DATAROOM, topics.CTA_DILIGENCE
SER = "നിഖിലിന്റെ ആദ്യ ഫണ്ടിംഗ്"

# ep 9 (teased by drx08): the investor's question list arrives; answer in one tracked sheet, not scattered WhatsApp replies
toon("drx09", "investor_asked", "B", {"A": "നിഖിൽ", "B": "അമ്മൂമ്മ", "C": "ദിവ്യ"}, "ഇൻവെസ്റ്ററുടെ\n40 ചോദ്യങ്ങൾ.\nമറുപടി വാട്സാപ്പിൽ?", [
 ("A", "അമ്മൂമ്മേ, ഇൻവെസ്റ്റർ 40 ചോദ്യങ്ങളുടെ ലിസ്റ്റ് അയച്ചു. ഓരോന്നിനും വാട്സാപ്പിൽ മറുപടി അയച്ചാലോ?"),
 ("C", "പിന്നെ ഏത് ചോദ്യത്തിന് എന്ത് പറഞ്ഞു എന്ന് ആർക്കും ഓർമ കാണില്ല, നിഖിലേ."),
 ("B", "ഡ്യൂ ഡിലിജൻസ് എന്നാൽ അവർ നിന്റെ രേഖയും ബിസിനസും പരിശോധിക്കുന്നതാണ്. ചോദ്യവും മറുപടിയും ഒരു ഷീറ്റിൽ വെക്കണം മോനേ."),
 ("A", "ഓരോ മറുപടിക്കും ഡാറ്റ റൂമിലെ ഫയൽ ചേർക്കാം. പെൻഡിംഗ് ഉള്ളത് അതിൽ തന്നെ കാണാം.")],
 dict(title="ചോദ്യ ഷീറ്റ്", rows=[("ചോദ്യം", "നമ്പർ ഇട്ട്"), ("മറുപടി", "ഫയൽ ലിങ്കോടെ"), ("സ്റ്റാറ്റസ്", "തീർന്നു / പെൻഡിംഗ്")], total=("ചിതറിയ മറുപടി", "ആശയക്കുഴപ്പം")),
 ["എല്ലാ ചോദ്യവും ഒരിടത്ത്, നമ്പർ ഇട്ട് സൂക്ഷിക്കുക.", "ഓരോ മറുപടിക്കും ഡാറ്റ റൂമിലെ രേഖ ചേർക്കുക."],
 "ചോദ്യം ഒരിടത്ത്,\nമറുപടി രേഖയോടെ", CTA_DILIGENCE, mentor="B", series=SER, ep=9, next="ഒരേ ചോദ്യം, രണ്ട് ഉത്തരം", scene="office", theme="faq",
 cap_ml="ഇൻവെസ്റ്ററുടെ ചോദ്യ ലിസ്റ്റ് വന്നാൽ വാട്സാപ്പിൽ ചിതറി മറുപടി അയക്കരുത്. ഡ്യൂ ഡിലിജൻസ് (രേഖയും ബിസിനസും പരിശോധിക്കൽ) സമയത്ത് ചോദ്യവും മറുപടിയും രേഖയും ഒരു ഷീറ്റിൽ വെക്കുക. നിങ്ങൾ മറുപടികൾ എവിടെയാണ് സൂക്ഷിക്കുന്നത്?",
 cap_en="Nikhil got a list of 40 questions from the investor and wanted to answer each on WhatsApp. During due diligence (the investor's check of your documents and business), keep every question, answer and supporting file in one numbered sheet, with what is still pending. Where do you keep your answers?",
 cap_mg="Investor-inte chodya list vannaal WhatsApp-il chithari marupadi ayakkaruthu. Due diligence samayathu chodyavum marupadiyum rekhayum oru sheet-il vekkuka. Ningal marupadikal evideyaanu sookshikkunnathu?")

# ep 10: two people answered the same question with different numbers; one owner per answer, numbers from the same file
toon("drx10", "messy_docs", "B", {"A": "നിഖിൽ", "B": "അമ്മൂമ്മ", "C": "ദിവ്യ"}, "ഒരേ ചോദ്യം.\nനിഖിൽ ഒരു നമ്പർ,\nദിവ്യ വേറെ നമ്പർ", [
 ("C", "നിഖിലേ, കഴിഞ്ഞ വർഷത്തെ വിറ്റുവരവ് ഇൻവെസ്റ്റർ എന്നോടും ചോദിച്ചു. ഞാൻ പറഞ്ഞ നമ്പർ നിന്റേതല്ല!"),
 ("A", "ഞാൻ ഓർമയിൽ നിന്ന് പറഞ്ഞു, നീ ബാങ്ക് സ്റ്റേറ്റ്മെന്റ് നോക്കി. ഇനി എന്ത് ചെയ്യും, അമ്മൂമ്മേ?"),
 ("B", "രണ്ട് ഉത്തരം കണ്ടാൽ അവർ രണ്ടും സംശയിക്കും. തെറ്റ് തുറന്ന് പറഞ്ഞ് ശരിയായ കണക്ക് ഫയലോടെ കൊടുക്ക്."),
 ("A", "ഇനി എല്ലാ നമ്പറും ഡാറ്റ റൂമിലെ ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റിൽ നിന്ന് മാത്രം. മറുപടി ഒരാൾ മാത്രം.")],
 dict(title="ഒരേ ഉത്തരം", rows=[("നമ്പറുകൾ", "ഒരേ ഫയലിൽ നിന്ന്"), ("മറുപടി", "ഒരാൾ"), ("തെറ്റ് പറ്റിയാൽ", "ഉടനെ തിരുത്തുക")], total=("രണ്ട് ഉത്തരം", "രണ്ട് സംശയം")),
 ["ഓർമയിൽ നിന്ന് നമ്പർ പറയരുത്, ഫയൽ നോക്കി മാത്രം.", "തെറ്റ് പറ്റിയാൽ മറച്ചുവെക്കാതെ ഉടനെ തിരുത്തുക."],
 "ഒരു ചോദ്യത്തിന്\nഒരു ഉത്തരം", CTA_DILIGENCE, mentor="B", series=SER, ep=10, next="ഫണ്ട് കിട്ടി. ഇനി ഡാറ്റ റൂം വേണ്ടേ?", scene="home", theme="new",
 cap_ml="ഒരേ ചോദ്യത്തിന് രണ്ട് ഫൗണ്ടർമാർ രണ്ട് നമ്പർ പറഞ്ഞാൽ ഇൻവെസ്റ്റർ രണ്ടും സംശയിക്കും. എല്ലാ നമ്പറും ഡാറ്റ റൂമിലെ ഒരേ ഫയലിൽ നിന്ന്, മറുപടി ഒരാൾ. നിങ്ങളുടെ ടീമിൽ ആരാണ് മറുപടി പറയുന്നത്?",
 cap_en="Nikhil and Divya gave the investor two different revenue figures for the same year. Two answers make both look doubtful: take every number from the same file in the data room, let one person answer, and correct a mistake openly and fast. Who answers for your team?",
 cap_mg="Ore chodyathinu randu founders randu number paranjaal investor randum samshayikkum. Ella number-um data room-ile ore file-il ninnu, marupadi oraal. Ningalude team-il aaraanu marupadi parayunnathu?")
