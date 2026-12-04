# raise toon 04 (4 Dec, 08:17 refill, helper A): "അനഘയുടെ ആദ്യ റൗണ്ട്" ep 8, SHORT format (4 dialogue lines).
# CURRICULUM raise angle 20: market size bottom-up (count the customers you can really reach) vs "a huge industry";
# famous-app comparisons still need what is different. Facts only from topics.FACTS_RAISE.
# Never promise funding, an investor, a valuation, a return or a timeline; no amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_PRESEED, CTA_RAISE = topics.CTA_PRESEED, topics.CTA_RAISE
SER = "അനഘയുടെ ആദ്യ റൗണ്ട്"
CAST = {"A": ("അനഘ", "young_woman"), "B": ("അമ്മൂമ്മ", "ammachi"), "C": ("ഗോകുൽ", "young_man")}

toon("rzx08", "preseed_mvp", "A", CAST, "\"എത്ര കസ്റ്റമർ?\"\n\"ഇന്ത്യ മുഴുവൻ!\"", [
 ("C", "അനഘേ, ഇൻവെസ്റ്റർ എത്ര കസ്റ്റമർ എന്ന് ചോദിച്ചപ്പോ നീ പറഞ്ഞു: ഇന്ത്യയിലെ എല്ലാ വീടും!"),
 ("A", "അമ്മൂമ്മേ, വലിയ മാർക്കറ്റ് കേട്ടാൽ ഇൻവെസ്റ്റർക്ക് സന്തോഷമാകില്ലേ?"),
 ("B", "വലിയ നമ്പർ ആർക്കും പറയാം. ആദ്യ ഘട്ടത്തിൽ നീ ശരിക്കും എത്തുന്ന വീടുകൾ എണ്ണ്."),
 ("A", "ശരി. ആദ്യം നമ്മുടെ ജില്ല: എത്ര വീട്, എത്ര ട്യൂട്ടർ, എങ്ങനെ എത്തും.")],
 {"title": "താഴെ നിന്ന് എണ്ണാം", "rows": [("ആദ്യ ഇടം", "ഒരു ജില്ല"), ("ആവശ്യക്കാർ", "എണ്ണിയ കണക്ക്"), ("എത്തുന്ന വഴി", "വ്യക്തമായി")], "total": ("മാർക്കറ്റ്", "എത്താവുന്ന കസ്റ്റമർ")},
 ["ഇൻഡസ്ട്രിയുടെ വലിപ്പമല്ല, എത്താവുന്ന കസ്റ്റമർ.", "പ്രശസ്ത ആപ്പുമായി താരതമ്യം ചെയ്താൽ വ്യത്യാസവും പറയണം."], "ഇന്ത്യ മുഴുവനല്ല,\nആദ്യം ഒരു ജില്ല", CTA_RAISE,
 mentor="B", series=SER, ep=8, next="ഡെക്ക് കഴിഞ്ഞു. ഇനി ഏതൊക്കെ രേഖ?", scene="home", theme="faq",
 cap_ml="അനഘയുടെ ആദ്യ റൗണ്ട്, എപ്പിസോഡ് 8: \"ഇന്ത്യയിലെ എല്ലാ വീടും\" എന്ന മാർക്കറ്റ് കണക്ക് ഇൻവെസ്റ്ററെ ബോധ്യപ്പെടുത്തില്ല. ബോട്ടം-അപ്പ് (താഴെ നിന്ന്) എണ്ണൂ: ആദ്യ ഘട്ടത്തിൽ ശരിക്കും എത്താവുന്ന കസ്റ്റമർമാർ എത്ര, എങ്ങനെ എത്തും. ഒരു പ്രശസ്ത ആപ്പുമായി താരതമ്യം ചെയ്താലും നിങ്ങളുടെ വ്യത്യാസം എന്ത്, എന്തുകൊണ്ട് ഇപ്പോൾ എന്ന് പറയണം. നിങ്ങളുടെ ആദ്യ മാർക്കറ്റ് എത്ര വലുതാണ്?",
 cap_en="Anagha's First Round, episode 8: 'every home in India' is not a market size an investor believes. Count bottom-up: how many customers you can really reach in your first phase, and how you'll reach them. If you compare yourself to a famous app, still say what's different and why now. How big is your first market?",
 cap_mg="Anaghayude aadya round, episode 8: 'Indiayile ella veedum' enna market kanakku investor-e bodhyappeduthilla. Bottom-up (thaazhe ninnu) ennu: aadya ghattathil sharikkum etthaavunna customer-maar ethra, engane etthum. Oru prashastha app-umaayi thaarathamyam cheythaalum ningalude vyathyaasam enthu, enthukondu ippol ennu parayanam. Ningalude aadya market ethra valuthaanu?")
