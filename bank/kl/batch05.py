# kl batch 05 (30 Nov, 12:17 slot): 3D duo reels, curriculum angles 7-10 (explainers first). Facts only from topics.FACTS_KL.
# Never a home-business rule, a penalty, a fee amount or a validity period. Invented names and places.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_SHOPS, CTA_KSMART = topics.CTA_SHOPS, topics.CTA_KSMART

# new (explainer): "What is K-SMART?" at an Akshaya centre
duo("lcd010", "new_shop", "B", "akshaya", "\"K-SMART-ൽ അപേക്ഷിക്കൂ\"\nഎന്ന് പറഞ്ഞു.\nഅതെന്താ സാധനം?", [
 ("V","wide","സുധേച്ചീ, മുനിസിപ്പാലിറ്റിയിൽ ചെന്നപ്പോ K-SMART-ൽ അപേക്ഷിക്കാൻ പറഞ്ഞു. അതെന്താ, പുതിയ ഓഫീസാണോ?"),
 ("A","A","രമേശേ, ഓഫീസല്ല. തദ്ദേശ സ്ഥാപനങ്ങളുടെ സേവനങ്ങൾക്കുള്ള കേരളത്തിന്റെ ഓൺലൈൻ പോർട്ടലാ. ട്രേഡ് ലൈസൻസും അതിലാ."),
 ("V","V","അപ്പോ ക്യൂ നിൽക്കാതെ ലൈസൻസിന് അപേക്ഷിക്കാം?"),
 ("A","A","അതെ, പട്ടണങ്ങളിൽ K-SMART വഴി. കിട്ടുന്ന ലൈസൻസിന്റെ കോപ്പിയാ പിന്നെ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷന് വേണ്ടത്."),
 ("V","wide","പേര് കേട്ട് പേടിച്ചു. സംഗതി ഒരു വെബ്സൈറ്റ്.")],
 "K-SMART = ലൈസൻസിനുള്ള\nഓൺലൈൻ വാതിൽ", CTA_KSMART, theme="new",
 cap_ml="K-SMART എന്താണ്? കേരളത്തിലെ തദ്ദേശ സ്ഥാപനങ്ങളുടെ (പഞ്ചായത്ത്, മുനിസിപ്പാലിറ്റി, കോർപ്പറേഷൻ) സേവനങ്ങൾക്കുള്ള ഓൺലൈൻ പോർട്ടൽ. പട്ടണങ്ങളിൽ കടയുടെ ട്രേഡ് ലൈസൻസിന് അതിലാണ് അപേക്ഷിക്കുന്നത്. ആ ലൈസൻസിന്റെ കോപ്പി ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷന് വേണം. നിങ്ങൾ K-SMART ഉപയോഗിച്ചിട്ടുണ്ടോ?",
 cap_en="What is K-SMART? Kerala's online portal for local-body services (panchayat, municipality, corporation). In towns, a shop's trade licence is applied for there, and that licence copy is needed for the Shops Act registration. Have you used K-SMART?",
 cap_mg="K-SMART enthaanu? Keralathile thadesha sthaapanangalude (panchayat, municipality, corporation) sevanangalkkulla online portal. Pattanangalil kadayude trade licence-nu athilaanu apekshikkunnathu. Aa licence-inte copy Shops Act registration-nu venam. Ningal K-SMART upayogichittundo?")

# faq (explainer): "What is LCAS?" a photocopy-shop owner is told to go to the labour office in person
duo("lcd011", "new_shop", "B", "photocopy", "\"ഷോപ്സ് ആക്ടിന്\nലേബർ ഓഫീസിൽ\nനേരിട്ട് പോണം\"", [
 ("A","wide","ഉണ്ണീ, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷന് ലേബർ ഓഫീസിൽ ഒരു ദിവസം ലീവെടുത്ത് പോണം എന്ന് ഒരാൾ പറഞ്ഞു."),
 ("V","V","അശ്വതീ, വേണ്ട. രജിസ്ട്രേഷനും പുതുക്കലും ഓൺലൈനാ. LCAS എന്ന പോർട്ടലിൽ."),
 ("A","A","LCAS? അതെന്താ?"),
 ("V","V","ലേബർ കമ്മീഷണറേറ്റിന്റെ ഓൺലൈൻ സംവിധാനം. തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് കോപ്പി വെച്ച് അതിൽ അപേക്ഷിക്കാം."),
 ("A","wide","കോപ്പി എടുക്കുന്ന കടയ്ക്ക്, കോപ്പി ഒന്ന് അപ്‌ലോഡ് ചെയ്താൽ മതി.")],
 "ഷോപ്സ് ആക്ട്:\nLCAS-ൽ, ഓൺലൈനായി", CTA_SHOPS, theme="faq",
 cap_ml="LCAS എന്താണ്? കേരള ലേബർ കമ്മീഷണറേറ്റിന്റെ ഓൺലൈൻ സംവിധാനം (Labour Commissionerate Automation System). ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും പുതുക്കലും അതിലാണ്, തദ്ദേശ സ്ഥാപന ലൈസൻസിന്റെ കോപ്പിയോടൊപ്പം. ലേബർ ഓഫീസിൽ പോകണമെന്ന് ആരെങ്കിലും പറഞ്ഞോ?",
 cap_en="What is LCAS? The Kerala Labour Commissionerate Automation System, the online portal for Shops Act registration and renewal, with your local-body licence copy attached. Did someone tell you to queue at the labour office?",
 cap_mg="LCAS enthaanu? Kerala Labour Commissionerate-inte online samvidhaanam (Labour Commissionerate Automation System). Shops Act registration-um puthukkalum athilaanu, thadesha sthaapana licence-inte copy-odoppam. Labour office-il pokanamennu aarenkilum paranjo?")

# new: a juice-shop owner lives in the corporation but the shop is in a panchayat; he went to the wrong office
duo("lcd012", "new_shop", "B", "juiceshop", "വീട് കോർപ്പറേഷനിൽ,\nകട പഞ്ചായത്തിൽ.\nലൈസൻസ് എവിടെ?", [
 ("V","wide","റസിയാ, ഇന്ന് കോർപ്പറേഷൻ ഓഫീസിൽ പോയി. ജ്യൂസ് കടയുടെ ലൈസൻസ് ഇവിടെയല്ല എന്ന് പറഞ്ഞ് മടക്കി."),
 ("A","A","നൗഷാദേ, വീട് കോർപ്പറേഷനിലാ, പക്ഷേ കട പഞ്ചായത്ത് ജംഗ്ഷനിലല്ലേ?"),
 ("V","V","അതെ. ആധാർ അഡ്രസ് കോർപ്പറേഷനിലാണല്ലോ, അതുകൊണ്ട് അവിടെ ചെന്നു."),
 ("A","A","ലൈസൻസ് കടയ്ക്കാ, നിനക്കല്ല. കട നിൽക്കുന്ന സ്ഥലത്തെ തദ്ദേശ സ്ഥാപനത്തിൽ നിന്നാ എടുക്കേണ്ടത്."),
 ("V","wide","ജ്യൂസിന്റെ അഡ്രസ്സാ നോക്കേണ്ടത്, എന്റേതല്ല.")],
 "ലൈസൻസ് കടയുടെ\nസ്ഥലത്ത് നിന്ന്", CTA_KSMART, theme="new",
 cap_ml="വീട് ഒരിടത്ത്, കട വേറൊരിടത്ത്? തദ്ദേശ സ്ഥാപന ലൈസൻസ് എടുക്കേണ്ടത് കട നിൽക്കുന്ന സ്ഥലത്തെ പഞ്ചായത്ത് / മുനിസിപ്പാലിറ്റി / കോർപ്പറേഷനിൽ നിന്നാണ്, നിങ്ങളുടെ വീട്ടുവിലാസം നോക്കിയല്ല. നിങ്ങളുടെ കട ഏത് തദ്ദേശ സ്ഥാപനത്തിലാണ്?",
 cap_en="Live in one place, run the shop in another? The local-body licence comes from the panchayat, municipality or corporation where the shop stands, not where you live. Which local body is your shop in?",
 cap_mg="Veedu oridathu, kada veroridathu? Thadesha sthaapana licence edukkendathu kada nilkkunna sthalathe panchayat / municipality / corporation-il ninnaanu, ningalude veettu-vilaasam nokkiyalla. Ningalude kada ethu thadesha sthaapanathilaanu?")

# faq: a hotel-lobby receptionist thinks professional tax is income tax and she is below the limit
duo("lcd013", "salaried_staff_kl", "B", "hotellobby", "\"എനിക്ക് ഇൻകം ടാക്സ് ഇല്ല,\nപിന്നെ എന്തിനാ\nഈ ടാക്സ് പിടിച്ചത്?\"", [
 ("A","wide","ജെയ്സൺ സാറേ, എനിക്ക് ഇൻകം ടാക്സ് അടയ്ക്കേണ്ട വരുമാനം ഇല്ല. പിന്നെ സ്ലിപ്പിൽ ഈ ടാക്സ് എന്താ?"),
 ("V","V","നീതൂ, അത് ഇൻകം ടാക്സ് അല്ല. പ്രൊഫഷണൽ ടാക്സാ. രണ്ടും രണ്ടാ."),
 ("A","A","വ്യത്യാസം എന്താ?"),
 ("V","V","പ്രൊഫഷണൽ ടാക്സ് തദ്ദേശ സ്ഥാപനമാ വാങ്ങുന്നത്. ഞങ്ങൾ ശമ്പളത്തിൽ നിന്ന് പിടിച്ച് അടയ്ക്കും. വർഷം പരമാവധി 2,500 രൂപ."),
 ("A","wide","പേരിൽ രണ്ടിലും ടാക്സ് ഉണ്ട്. അടയ്ക്കുന്ന ഓഫീസ് വേറെ.")],
 "പ്രൊഫഷണൽ ടാക്സ്\n≠ ഇൻകം ടാക്സ്", CTA_SHOPS, theme="faq",
 cap_ml="ഇൻകം ടാക്സ് ഇല്ലാത്തവരുടെ ശമ്പളത്തിൽ നിന്നും ടാക്സ് പിടിക്കുന്നോ? അത് പ്രൊഫഷണൽ ടാക്സ് ആകാം: തദ്ദേശ സ്ഥാപനം വാങ്ങുന്ന വേറൊരു ടാക്സ്, തൊഴിലുടമ ശമ്പളത്തിൽ നിന്ന് പിടിച്ച് അടയ്ക്കുന്നത്, കേരളത്തിൽ വർഷം പരമാവധി 2,500 രൂപ. നിങ്ങളുടെ സ്ലിപ്പിൽ ഇത് കണ്ടിട്ടുണ്ടോ?",
 cap_en="No income tax, but a tax still cut from your pay? That can be professional tax: a separate tax collected by the local body, deducted by the employer from salary, at most 2,500 rupees a year in Kerala. Seen it on your slip?",
 cap_mg="Income tax illaathavarude shambalathil ninnum tax pidikkunno? Athu professional tax aakaam: thadesha sthaapanam vaangunna veroru tax, thozhiludama shambalathil ninnu pidichu adaykkunnathu, Keralathil varsham paramaavadhi 2,500 rupees. Ningalude slip-il ithu kandittundo?")

# crm (fix-it, invented): a garage reaches day 75 without Shops Act registration; the fix is to apply now, not to hide
duo("lcd014", "new_shop", "B", "garage", "60 ദിവസം\nകഴിഞ്ഞു പോയി.\nഇനി മിണ്ടാതിരുന്നാലോ?", [
 ("V","wide","ഐശ്വര്യേ, ഗാരേജ് തുടങ്ങിയിട്ട് 75 ദിവസമായി. ഷോപ്സ് ആക്ട് ചെയ്തിട്ടില്ല. ഇനി ആരും ചോദിക്കാതെ മിണ്ടാതിരുന്നാലോ?"),
 ("A","A","ജിതിനേ, ഒളിച്ചിരുന്നാൽ ദിവസം കൂടുകയേ ഉള്ളൂ. ഇന്ന് തന്നെ LCAS-ൽ അപേക്ഷിക്ക്."),
 ("V","V","വൈകിയതിന് എന്തെങ്കിലും പ്രശ്നം വരുമോ?"),
 ("A","A","അത് നിന്റെ കേസ് നോക്കി ടീമിനോട് ചോദിക്ക്. ആദ്യം ലൈസൻസ് കോപ്പി റെഡിയാക്കി അപേക്ഷ കൊടുക്ക്."),
 ("V","wide","പഞ്ചറായ ടയർ ഒളിപ്പിച്ചിട്ട് കാര്യമില്ല. ഒട്ടിക്കണം.")],
 "വൈകിയാൽ ഒളിക്കരുത്,\nഇന്ന് തന്നെ അപേക്ഷിക്കൂ", CTA_SHOPS, theme="crm",
 cap_ml="ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷന്റെ 60 ദിവസം കഴിഞ്ഞുപോയോ? മിണ്ടാതിരുന്നാൽ വൈകുന്ന ദിവസം കൂടുകയേ ഉള്ളൂ. തദ്ദേശ സ്ഥാപന ലൈസൻസ് കോപ്പിയോടൊപ്പം ഇന്ന് തന്നെ LCAS പോർട്ടലിൽ ഓൺലൈനായി അപേക്ഷിക്കുക. വൈകിയ കേസിൽ എന്ത് വേണം എന്ന് അറിയുന്നവരോട് ചോദിക്കുക. നിങ്ങളുടേത് എത്ര ദിവസമായി?",
 cap_en="Missed the 60-day window for Shops Act registration? Staying quiet only adds days. Apply online on the LCAS portal today with your local-body licence copy, and ask someone who knows what a late case needs. How many days has it been?",
 cap_mg="Shops Act registration-inte 60 divasam kazhinjupoyo? Mindaathirunnaal vaikunna divasam koodukaye ulloo. Thadesha sthaapana licence copy-odoppam innu thanne LCAS portal-il online-aayi apekshikkuka. Vaikiya case-il enthu venam ennu ariyunnavarodu chodikkuka. Ningaludethu ethra divasamaayi?")
