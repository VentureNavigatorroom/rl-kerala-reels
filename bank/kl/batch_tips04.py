# kl tips 04 (3 Dec): tip reels as duo3d scenes. theme="tip". Facts only from topics.FACTS_KL.
# Never a home-business rule, a penalty, a fee amount, a validity period or "renewed every year".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_SHOPS, CTA_KSMART = topics.CTA_SHOPS, topics.CTA_KSMART

# tip: four-question self-check for a shop that has been open a few months
duo("lct006", "new_shop", "B", "hospital", "കട തുറന്നിട്ട് 3 മാസം.\nപേപ്പർ ശരിയാണോ?\n4 ചോദ്യം, 4 ടിക്ക്", [
 ("V","wide","സെലിനേ, ആശുപത്രിക്ക് മുന്നിലെ ഫോട്ടോസ്റ്റാറ്റ് കട തുടങ്ങി 3 മാസമായി. പേപ്പറൊക്കെ ശരിയാണോ എന്ന് എങ്ങനെ അറിയും?"),
 ("A","A","ബിജോയ്, നാല് ചോദ്യം. ഒന്ന്: കട നിൽക്കുന്ന സ്ഥലത്തെ പഞ്ചായത്തിന്റെയോ മുനിസിപ്പാലിറ്റിയുടെയോ കോർപ്പറേഷന്റെയോ ലൈസൻസ് ഉണ്ടോ?"),
 ("V","V","ഉണ്ട്, സെലിനേ. ഒരു ടിക്ക്. രണ്ട്?"),
 ("A","A","ആ ലൈസൻസ് കോപ്പി വെച്ച്, തുടങ്ങി 60 ദിവസത്തിനകം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ. സ്റ്റാഫ് ഇല്ലെങ്കിലും വേണം."),
 ("A","A","മൂന്ന്: ആ സർട്ടിഫിക്കറ്റിന്റെ കാലാവധി തീയതി കലണ്ടറിൽ ഉണ്ടോ? നാല്: സ്റ്റാഫിന്റെ പ്രൊഫഷണൽ ടാക്സ് പിടിച്ച് അടയ്ക്കുന്നുണ്ടോ?"),
 ("V","wide","നാലിൽ ഒന്നേ ഉള്ളൂ. ബോർഡിൽ പേര് മുഴുവൻ ഉണ്ട്, പേപ്പറിൽ പകുതി പോലും ഇല്ല.")],
 "നാല് ചോദ്യം,\nനാല് ടിക്ക്", CTA_KSMART, names=("സെലിൻ", "ബിജോയ്"), theme="tip",
 cap_ml="കട തുടങ്ങി കുറച്ച് മാസമായോ? നാല് ചോദ്യം: കട നിൽക്കുന്ന സ്ഥലത്തെ തദ്ദേശ സ്ഥാപന ലൈസൻസ് ഉണ്ടോ? അതിന്റെ കോപ്പി വെച്ച് 60 ദിവസത്തിനകം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ചെയ്തോ? സർട്ടിഫിക്കറ്റിന്റെ കാലാവധി തീയതി കലണ്ടറിലുണ്ടോ? സ്റ്റാഫിന്റെ പ്രൊഫഷണൽ ടാക്സ് പിടിച്ച് അടയ്ക്കുന്നുണ്ടോ? നിങ്ങൾക്ക് എത്ര ടിക്ക്?",
 cap_en="A four-question check for any Kerala shop a few months old: a licence from the panchayat, municipality or corporation where the shop stands; Shops Act registration within 60 days of starting, with that licence copy, even with no staff; the certificate's expiry date in your calendar; professional tax deducted from staff salaries and paid to the local body. How many ticks do you get?",
 cap_mg="Kada thudangi kurachu maasamaayo? Naalu chodyam: kada nilkkunna sthalathe thadesha sthaapana licence undo? Athinte copy vechu 60 divasathinakam Shops Act registration cheytho? Certificate-inte kaalaavadhi theeyathi calendar-il undo? Staff-inte professional tax pidichu adaykkunnundo? Ningalkku ethra tick?")

# tip: myth that "automatic renewal" means doing nothing
duo("lct007", "town_business", "B", "office", "ഷോപ്സ് ആക്ട്:\n\"തനിയെ പുതുക്കും\"\nഎന്ന് കേട്ട് ഇരുന്നു", [
 ("V","wide","ഷെറിനേ, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ഇപ്പോ തനിയെ പുതുക്കും എന്ന് ഗ്രൂപ്പിൽ കണ്ടു. ഇനി നമ്മൾ ഒന്നും ചെയ്യേണ്ടല്ലോ?"),
 ("A","A","ലിജോ, പകുതിയേ ശരിയുള്ളൂ. തനിയെ പുതുക്കുന്നത് സമയത്ത് അപേക്ഷിക്കുന്നവർക്കാ. ഒന്നും ചെയ്യാത്തവർക്കല്ല."),
 ("V","V","അപേക്ഷ എവിടെ, എപ്പോൾ?"),
 ("A","A","ലേബർ കമ്മീഷണറേറ്റിന്റെ ഓൺലൈൻ സംവിധാനമായ LCAS-ൽ. സർട്ടിഫിക്കറ്റ് തീരുന്നതിന് 30 ദിവസം മുമ്പെങ്കിലും."),
 ("V","V","അപ്പോ കാലാവധി തീയതിയിൽ നിന്ന് 30 ദിവസം പിന്നോട്ട് എണ്ണി ഫോണിൽ ഒരു റിമൈൻഡർ ഇടാം."),
 ("A","wide","തനിയെ പുതുക്കും. പക്ഷേ തനിയെ അപേക്ഷിക്കില്ല.")],
 "തനിയെ പുതുക്കും,\nതനിയെ അപേക്ഷിക്കില്ല", CTA_SHOPS, names=("ഷെറിൻ", "ലിജോ"), theme="tip",
 cap_ml="ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ തനിയെ പുതുക്കും എന്നത് പകുതി സത്യം. സർട്ടിഫിക്കറ്റ് തീരുന്നതിന് 30 ദിവസം മുമ്പെങ്കിലും ലേബർ കമ്മീഷണറേറ്റിന്റെ LCAS പോർട്ടലിൽ ഓൺലൈനായി അപേക്ഷിച്ചാലേ അത് നടക്കൂ. നിങ്ങളുടെ സർട്ടിഫിക്കറ്റിലെ തീയതി നോക്കിയോ?",
 cap_en="Kerala Shops Act registration is renewed automatically only when you apply online on LCAS, the Labour Commissionerate's portal, at least 30 days before the certificate expires. Nobody applies for you. Have you checked the expiry date on your certificate?",
 cap_mg="Shops Act registration thaniye puthukkum ennathu pakuthi sathyam. Certificate theerunnathinu 30 divasam mumbenkilum Labour Commissionerate-inte LCAS portal-il online-aayi apekshichaale athu nadakkoo. Ningalude certificate-ile theeyathi nokkiyo?")
