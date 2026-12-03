# contract batch 05 (3 Dec, 08:17 run, session A): CURRICULUM contract angles 8 (defects) and 3 (payment terms) in new situations (session B's batch04 has kcd015-018).
# Facts only from topics.FACTS_CONTRACT. General information, not legal advice; never promise a dispute outcome or recovery; no stamp duty amounts, no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_CONTRACT, CTA_VENDOR = topics.CTA_CONTRACT, topics.CTA_VENDOR

# faq (angle 8, defects): a tailoring unit's cloth order arrives half flawed; the supplier agreement listed only the quantity
duo("kcd019", "vendor_deal", "A", "tailor", "പകുതി തുണിയിൽ\nകേട്. കരാറിൽ\nഎണ്ണം മാത്രം", [
 ("A","wide","മോഹനേട്ടാ, യൂണിഫോം ഓർഡറിന് വന്ന തുണിയിൽ പകുതിയും കേട്. സപ്ലയർ പറയുന്നു, എണ്ണം കൃത്യമല്ലേ എന്ന്."),
 ("V","V","ഉഷേ, കരാറിൽ തുണിയുടെ തരം, ഗുണനിലവാരം, നിറം ഒന്നും എഴുതിയില്ലേ?"),
 ("A","A","മീറ്റർ മാത്രം. ബാക്കി ഫോണിൽ പറഞ്ഞതാ."),
 ("V","wide","സപ്ലയർ കരാറിൽ സാധനത്തിന്റെ വിവരണം, ഡെലിവറി, എത്തുമ്പോൾ പരിശോധന, കേട് വന്നാൽ എന്ത്, ഇതെല്ലാം എഴുതണം."),
 ("A","A","അടുത്ത ഓർഡറിന് സാമ്പിളിന്റെ ഫോട്ടോയും കരാറിനൊപ്പം."),
 ("V","wide","എണ്ണം മാത്രം എഴുതിയാൽ, എണ്ണം മാത്രം കിട്ടും.")],
 "എണ്ണം മാത്രം എഴുതിയാൽ,\nഎണ്ണം മാത്രം കിട്ടും", CTA_VENDOR, theme="faq",
 cap_ml="സപ്ലയർ കരാറിൽ എണ്ണം മാത്രമേ എഴുതിയുള്ളൂ, സാധനം കേടായി വന്നോ? വെണ്ടർ കരാറിൽ സാധനത്തിന്റെ വിവരണവും ഗുണനിലവാരവും, ഡെലിവറി, എത്തുമ്പോൾ പരിശോധന, കേട് വന്നാൽ എന്ത് എന്നിവ എഴുതുക. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ അടുത്ത ഓർഡറിൽ ഇവയുണ്ടോ?",
 cap_en="Your supplier agreement listed only the quantity, and the goods came in flawed? A vendor agreement should describe the goods and their quality, delivery, inspection on arrival and what happens with defects. General information, not legal advice. Does your next order have these?",
 cap_mg="Supplier karaaril ennam maathrame ezhuthiyullu, saadhanam kedaayi vanno? Vendor karaaril saadhanathinte vivaranavum gunanilavaaravum, delivery, ethumbol parishodhana, kedu vannaal enthu enniva ezhuthuka. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude adutha order-il ivayundo?")

# faq (angle 3, payment terms): a freelance menu designer hears "we'll pay when our customer pays us"
duo("kcd020", "freelance_service", "B", "photocopy", "\"ഞങ്ങൾക്ക് പണം\nകിട്ടുമ്പോൾ\nനിനക്ക് തരാം\"", [
 ("V","wide","അശ്വതീ, ഹോട്ടലിന് മെനു ഡിസൈൻ കൊടുത്തിട്ട് രണ്ട് മാസം. അവർക്ക് പണം കിട്ടുമ്പോൾ തരാം എന്നാ പറയുന്നത്."),
 ("A","A","ഉണ്ണീ, കരാറിൽ പേയ്മെന്റ് എപ്പോൾ എന്ന് എഴുതിയിരുന്നോ? എത്ര ദിവസത്തിനുള്ളിൽ, ഏത് ദിവസം മുതൽ എണ്ണണം?"),
 ("V","V","ജോലി കഴിഞ്ഞാൽ തരാം എന്ന് മാത്രം."),
 ("A","wide","അതാ പ്രശ്നം. പേയ്മെന്റ് ടേംസ് തെളിച്ച് എഴുതണം: അഡ്വാൻസ്, ഓരോ ഘട്ടത്തിലെ തുക, ഇൻവോയ്സ് കഴിഞ്ഞ് എത്ര ദിവസം."),
 ("V","V","ഇനി ആദ്യ വരയ്ക്ക് മുമ്പ് ആദ്യം ആ വരി."),
 ("A","wide","പണി എപ്പോൾ എന്ന് എഴുതിയവർ, പണം എപ്പോൾ എന്നും എഴുതണം.")],
 "പണി എപ്പോൾ എന്ന് എഴുതിയാൽ,\nപണം എപ്പോൾ\nഎന്നും എഴുതണം", CTA_CONTRACT, theme="faq",
 cap_ml="\"ഞങ്ങൾക്ക് പണം കിട്ടുമ്പോൾ തരാം\" എന്ന് ക്ലയന്റ് പറഞ്ഞോ? കരാറിൽ പേയ്മെന്റ് ടേംസ് തെളിച്ച് എഴുതുക: അഡ്വാൻസ്, ഓരോ ഘട്ടത്തിലെ തുക, ഇൻവോയ്സ് കഴിഞ്ഞ് എത്ര ദിവസത്തിനുള്ളിൽ. മെസേജുകൾ സഹായിക്കും, ഒപ്പിട്ട കരാർ അതിലും ശക്തം. ഫ്രീലാൻസ് ചെയ്യുന്ന ഒരു കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="Did a client say 'we'll pay you when our customer pays us'? Write the payment terms clearly: any advance, the amount at each stage, and how many days after the invoice. Messages help, a signed contract is far stronger. Send this to a freelancer friend.",
 cap_mg="'Njangalkku panam kittumbol tharaam' ennu client paranjo? Karaaril payment terms thelichu ezhuthuka: advance, oro ghattathile thuka, invoice kazhinju ethra divasathinullil. Messages sahaayikkum, oppitta karaar athilum shaktham. Freelance cheyyunna oru koottukaaranu ayakkoo.")
