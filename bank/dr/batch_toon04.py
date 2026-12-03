# Data room toon 04 (4 Dec): series "നിഖിലിന്റെ ആദ്യ ഫണ്ടിംഗ്", ep 11 (ep 10 teased "ഫണ്ട് കിട്ടി. ഇനി ഡാറ്റ റൂം വേണ്ടേ?"): after the round a bank asks for documents; close the link, keep and update the folder (CURRICULUM dr angles 2 + 9).
# Facts only from topics.FACTS_DR. Never promise funding, a loan, an investor, a valuation or a timeline; no fees. SHORT REELS rule: hook <= 7 words, 4 lines under 90 chars.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_DATAROOM, CTA_DILIGENCE = topics.CTA_DATAROOM, topics.CTA_DILIGENCE
SER = "നിഖിലിന്റെ ആദ്യ ഫണ്ടിംഗ്"

toon("drx11", "loan_dd", "B", {"A": "നിഖിൽ", "B": "അമ്മൂമ്മ", "C": "ദിവ്യ"}, "റൗണ്ട് കഴിഞ്ഞു.\nബാങ്ക് ചോദിച്ചു:\n\"രേഖകൾ അയക്കൂ\"", [
 ("C", "നിഖിലേ, ഫണ്ട് വന്നപ്പോൾ ഡാറ്റ റൂം ലിങ്ക് ഓഫാക്കി. ഇപ്പോൾ ബാങ്ക് ലോണിന് രേഖ ചോദിക്കുന്നു!"),
 ("A", "അമ്മൂമ്മേ, ബാങ്കിന് വേണ്ടി എല്ലാം വീണ്ടും തപ്പിയെടുക്കണോ?"),
 ("B", "വേണ്ട. ഫോൾഡർ അതുതന്നെ. പുതിയ ക്യാപ് ടേബിൾ, റൗണ്ടിന്റെ രേഖ, പുതിയ കണക്ക് ചേർത്താൽ മതി."),
 ("A", "ലിങ്ക് മാത്രം ഓഫ്. ഫോൾഡർ എന്നും പുതുക്കി വെക്കാം.")],
 dict(title="റൗണ്ടിന് ശേഷം ഡാറ്റ റൂം", rows=[("ആക്സസ്", "ആവശ്യമുള്ളവർക്ക് മാത്രം"), ("ചേർക്കേണ്ടത്", "ക്യാപ് ടേബിൾ, റൗണ്ട് രേഖ, കണക്ക്"), ("അടുത്ത ഉപയോഗം", "ബാങ്ക്, അടുത്ത റൗണ്ട്")], total=("ഫോൾഡർ", "അടയ്ക്കരുത്, പുതുക്കുക")),
 ["റൗണ്ട് കഴിഞ്ഞാൽ ലിങ്ക് അടയ്ക്കാം, ഫോൾഡർ അല്ല.", "ബാങ്കിന് എത്ര ആഴം വേണം എന്ന് അവരുടെ ലിസ്റ്റ് നോക്കി ചേർക്കുക."],
 "ലിങ്ക് അടയ്ക്കാം,\nഫോൾഡർ അരുത്", CTA_DATAROOM, mentor="B", series=SER, ep=11, next="അടുത്ത സീസൺ", scene="home", theme="new",
 cap_ml="നിഖിലിന്റെ ആദ്യ ഫണ്ടിംഗ്, എപ്പിസോഡ് 11: ഫണ്ട് വന്നതോടെ ഡാറ്റ റൂം ലിങ്ക് അടച്ചു, പിന്നാലെ ബാങ്ക് ലോണിന് രേഖകൾ ചോദിച്ചു. ഡാറ്റ റൂം (ഡ്യൂ ഡിലിജൻസിനുള്ള രേഖകളുടെ ഫോൾഡർ) ഓരോ റൗണ്ടിനും ബാങ്ക് ലോണിനും വേണം, ആഴം ഓരോന്നിനും വേറെ. ക്യാപ് ടേബിൾ (ആർക്ക് എത്ര ഷെയർ), റൗണ്ടിന്റെ രേഖകൾ, പുതിയ കണക്കുകൾ ചേർത്ത് ഫോൾഡർ പുതുക്കി വെക്കൂ. നിങ്ങളുടെ ഡാറ്റ റൂം അവസാനം പുതുക്കിയത് എന്ന്?",
 cap_en="Nikhil's First Funding, episode 11: the founders shut the data room link when the money came in, then a bank asked for documents for a loan. Data rooms serve every round and bank loans too, each at a different depth. Close the link if you like, but keep the folder and update it: new cap table, round documents, latest accounts. When did you last update yours?",
 cap_mg="Nikhilinte aadya funding, episode 11: fund vannathode data room link adachu, pinnaale bank loan-inu rekhakal chodichu. Data room oro round-inum bank loan-inum venam, aazham oronninum vere. Cap table, round-inte rekhakal, puthiya kanakkukal cherthu folder puthukki vekku. Ningalude data room avasaanam puthukkiyathu ennu?")
