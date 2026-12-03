# ROC batch 09 (3 Dec, 08:17 slot, session B): HANDOVER 5b fix-it reels on the late fee per day (what to do once you are late).
# Facts only from topics.FACTS_ROC. No fees of ours, no promises. Invented names, sectors and towns.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CR, CF = topics.CTA_ROC, topics.CTA_FILING

# Fix-it: two forms late -> the fee runs per form, per day; file both now
duo("rcd024", "late_filer", "A", "garage", "AOC-4 വൈകി.\nMGT-7-ഉം വൈകി.\nപിഴ ഒന്നോ രണ്ടോ?", [
 ("A","wide","ജിതിൻ, നമ്മുടെ EV കൺവേർഷൻ കമ്പനിയുടെ AOC-4-ഉം MGT-7-ഉം രണ്ടും വൈകി. ലേറ്റ് ഫീ ഒന്നിച്ചല്ലേ?"),
 ("V","V","ഐശ്വര്യ, AOC-4 കണക്കുകൾ, MGT-7 വാർഷിക റിട്ടേൺ. ലേറ്റ് ഫീ ഓരോ ഫോമിനും ദിവസം 100 രൂപ വെച്ച്, പരിധിയില്ലാതെ."),
 ("A","A","അപ്പോ ഇന്ന് ഒരു ദിവസം രണ്ട് മീറ്റർ ഓടുന്നു."),
 ("V","wide","അതെ. രണ്ടിന്റെയും രേഖകൾ ഇന്ന് തന്നെ ഒരുക്ക്, ഒരുമിച്ച് ഫയൽ ചെയ്യ്. കാത്തിരുന്നാൽ രണ്ട് മീറ്ററും കൂടും."),
 ("A","A","നാളെ ചെയ്യാം എന്നത് തന്നെയാ ഏറ്റവും ചെലവേറിയ വാക്ക്."),
 ("V","wide","രണ്ട് ഫോം, രണ്ട് മീറ്റർ.")],
 "രണ്ട് ഫോം,\nരണ്ട് മീറ്റർ", CF, theme="faq",
 cap_ml="AOC-4-ഉം MGT-7-ഉം രണ്ടും വൈകിയോ? AOC-4 (സാമ്പത്തിക കണക്കുകൾ), MGT-7 (വാർഷിക റിട്ടേൺ): ലേറ്റ് ഫീ ഓരോ ഫോമിനും ദിവസം 100 രൂപ, പരിധിയില്ല. വൈകിയെങ്കിൽ ഇന്ന് തന്നെ രണ്ടും ഫയൽ ചെയ്യൂ. നിങ്ങളുടെ ഏത് ഫോം ബാക്കി?",
 cap_en="Both AOC-4 and MGT-7 late? AOC-4 (financial statements) and MGT-7 (annual return) each run a late fee of Rs 100 a day, with no cap. If you are late, file both today. Which form is pending for you?",
 cap_mg="AOC-4-um MGT-7-um randum vaikiyo? AOC-4 (saampathika kanakkukal), MGT-7 (vaarshika return): late fee oro form-inum divasam 100 roopa, paridhiyilla. Vaikiyenkil innu thanne randum file cheyyu. Ningalude ethu form baakki?")

# Fix-it: waiting for "some scheme" before filing -> no cap, each day adds; file now
duo("rcd025", "late_filer", "B", "juiceshop", "\"എന്തെങ്കിലും ഇളവ്\nവരുമായിരിക്കും,\nഅതുവരെ കാക്കാം\"", [
 ("A","wide","നൗഷാദ്, ജ്യൂസ് ബ്രാൻഡ് കമ്പനിയുടെ ഫയലിംഗ് ആറ് മാസം വൈകി. ഏതെങ്കിലും ഇളവ് വരുമായിരിക്കും, കാക്കാം."),
 ("V","V","റസിയ, ഇളവ് വരുമെന്ന് ആര് പറഞ്ഞു? ഇപ്പോഴത്തെ നിയമം: ഓരോ ഫോമിനും ദിവസം 100 രൂപ, മുകളിൽ പരിധിയില്ല."),
 ("A","A","കാത്തിരുന്നാൽ?"),
 ("V","wide","ഓരോ ദിവസവും കൂടും. മൂന്ന് വർഷം ഫയൽ ചെയ്തില്ലെങ്കിൽ ഡയറക്ടർമാർക്ക് അയോഗ്യത വരാം. ഇന്ന് ഫയൽ ചെയ്യുന്നതാ രക്ഷ."),
 ("A","A","കാത്തിരിപ്പിനും ഒരു മീറ്റർ ഉണ്ടെന്ന് അറിഞ്ഞില്ല."),
 ("V","wide","ഇളവ് കാക്കരുത്, ഫോം കൊടുക്ക്.")],
 "ഇളവ് കാക്കരുത്,\nഫോം കൊടുക്ക്", CR, theme="faq",
 cap_ml="ROC ഫയലിംഗ് വൈകിയിട്ട് ഇളവിന് കാത്തിരിക്കുകയാണോ? ഓരോ ഫോമിനും ദിവസം 100 രൂപ ലേറ്റ് ഫീ, പരിധിയില്ല; 3 വർഷം ഫയൽ ചെയ്തില്ലെങ്കിൽ ഡയറക്ടർമാർക്ക് 5 വർഷത്തേക്ക് അയോഗ്യത വരാം. ഇന്ന് തന്നെ ഫയൽ ചെയ്യൂ. എത്ര മാസം വൈകി?",
 cap_en="Late with ROC filings and waiting for a waiver? The late fee is Rs 100 a day per form, with no cap; 3 years of non-filing can disqualify directors for 5 years. File today. How many months late are you?",
 cap_mg="ROC filing vaikiyittu ilavinu kaathirikkukayaano? Oro form-inum divasam 100 roopa late fee, paridhiyilla; 3 varsham file cheythillenkil directors-nu 5 varshathekku ayogyatha varaam. Innu thanne file cheyyu. Ethra maasam vaiki?")

# Fix-it: two years missed -> catch up before the third year makes it disqualification and strike-off territory
duo("rcd026", "dormant_company", "C", "homestay", "രണ്ട് വർഷം\nഒരു ഫയലിംഗും ഇല്ല.\nമൂന്നാം വർഷം വരുന്നു", [
 ("A","wide","ജോമോൻ, ഹോംസ്റ്റേ കമ്പനി കോവിഡിന് ശേഷം അടച്ചിട്ടു. രണ്ട് വർഷമായി ഒരു ഫയലിംഗും ചെയ്തില്ല."),
 ("V","V","ടീന, മൂന്ന് വർഷം ഫയൽ ചെയ്തില്ലെങ്കിൽ ഡയറക്ടർമാർക്ക് അഞ്ച് വർഷം അയോഗ്യത വരാം, കമ്പനി സ്ട്രൈക്ക് ഓഫ് ആകാം."),
 ("A","A","സ്ട്രൈക്ക് ഓഫ് എന്ന് പറഞ്ഞാൽ?"),
 ("V","wide","രജിസ്റ്ററിൽ നിന്ന് കമ്പനിയുടെ പേര് വെട്ടുന്നത്. മൂന്നാം വർഷം എത്തും മുമ്പ് പഴയ എല്ലാ ഫോമും ലേറ്റ് ഫീയോടെ ഫയൽ ചെയ്യ്."),
 ("A","A","അടച്ച കടയ്ക്കും പേപ്പർ തുറന്ന് വെക്കണം."),
 ("V","wide","മൂന്നാം വർഷത്തിന് മുമ്പ് വീട്ടണം.")],
 "മൂന്നാം വർഷത്തിന്\nമുമ്പ് വീട്ടണം", CR, theme="faq",
 cap_ml="രണ്ട് വർഷമായി ROC ഫയലിംഗ് ഇല്ലേ? 3 വർഷം ഫയൽ ചെയ്തില്ലെങ്കിൽ ഡയറക്ടർമാർക്ക് 5 വർഷം അയോഗ്യത, കമ്പനി സ്ട്രൈക്ക് ഓഫ് (രജിസ്റ്ററിൽ നിന്ന് പേര് വെട്ടൽ) ആകാം. ബിസിനസ് ഇല്ലെങ്കിലും ഫയലിംഗ് വേണം; മൂന്നാം വർഷത്തിന് മുമ്പ് പഴയ ഫോമുകൾ ലേറ്റ് ഫീയോടെ ഫയൽ ചെയ്യൂ. നിങ്ങളുടെ കമ്പനി എത്ര വർഷമായി നിശ്ശബ്ദം?",
 cap_en="Two years without ROC filings? Three years of non-filing can disqualify directors for 5 years and the company can be struck off (its name removed from the register). Filings are due even with no business; clear the old forms with the late fee before the third year. How long has your company been silent?",
 cap_mg="Randu varshamaayi ROC filing ille? 3 varsham file cheythillenkil directors-nu 5 varsham ayogyatha, company strike off (register-il ninnu peru vettal) aakaam. Business illenkilum filing venam; moonnaam varshathinu mumbu pazhaya forms late fee-ode file cheyyu. Ningalude company ethra varshamaayi nishabdam?")
