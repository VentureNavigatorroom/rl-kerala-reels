# jobsafe batch 04 (3 Dec, 08:17 run): day quota 4 3D reels (3 employer / HR side, 1 job seeker). Second pass over CURRICULUM jobsafe
# angles 1, 6 and 3 in new situations. Facts only from topics.FACTS_JOBSAFE. No blame, no company or person named, never "ഫീസ്", never our fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_OFFERCHECK, CTA_PFCHECK = topics.CTA_OFFERCHECK, topics.CTA_PFCHECK

# employer (angle 1): an 8-year-old bakery with 6 staff and no letters, "they're family" -> every employee needs an appointment letter, old staff too
duo("jsd011", "employer_fix", "A", "bakery", "എട്ട് വർഷം,\nആറ് സ്റ്റാഫ്.\nഒരാൾക്കും ഒരു കത്തില്ല", [
 ("A","wide","സാബുവേ, ബേക്കറിയിൽ എട്ട് വർഷമായി ആറുപേർ. ആർക്കെങ്കിലും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുത്തിട്ടുണ്ടോ?"),
 ("V","V","ജിഷേ, അവർ വീട്ടുകാരെപ്പോലെയാ. കത്ത് എഴുതിക്കൊടുത്താൽ അവർക്ക് വിഷമമാകില്ലേ?"),
 ("A","A","ലേബർ കോഡുകൾ വന്നതോടെ ഓരോ ജോലിക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണം. പഴയവർക്കും."),
 ("V","wide","അതിൽ എന്തൊക്കെ എഴുതണം?"),
 ("A","A","ജോലി, ശമ്പളവും അതിന്റെ പിരിവും, സമയം, പ്രൊബേഷൻ, നോട്ടീസ്, ബോണ്ട് ഉണ്ടെങ്കിൽ അത്. തർക്കം വരുമ്പോൾ രണ്ടുപേരെയും കാക്കുന്നത് അതാ."),
 ("V","wide","വീട്ടുകാർക്കും ഒരു കത്ത്, സ്നേഹം കുറയില്ല.")],
 "വീട്ടുകാർക്കും ഒരു കത്ത്,\nസ്നേഹം കുറയില്ല", CTA_OFFERCHECK, theme="crm",
 cap_ml="വർഷങ്ങളായി കൂടെയുള്ള സ്റ്റാഫിന് ഒരു കത്തും കൊടുത്തിട്ടില്ലേ? ലേബർ കോഡുകൾ പ്രകാരം (21 നവംബർ 2025 മുതൽ) ഓരോ ജോലിക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണം: ജോലി, ശമ്പളവും പിരിവും, സമയം, പ്രൊബേഷൻ, നോട്ടീസ്, ബോണ്ട് ഉണ്ടെങ്കിൽ അത്. നിങ്ങളുടെ പഴയ സ്റ്റാഫിന് കത്തുണ്ടോ?",
 cap_en="Staff who have been with you for years but never got a letter? Under the Labour Codes (from 21 Nov 2025) every employee must get an appointment letter: role, pay and its split, hours, probation, notice and any bond. Do your longest-serving staff have one?",
 cap_mg="Varshangalaayi koodeyulla staff-inu oru kathum koduthittille? Labour Codes prakaaram (21 Nov 2025 muthal) oro jolikkaaranum appointment letter venam: joli, shambalavum athinte pirivum, samayam, probation, notice, bond undenkil athu. Ningalude pazhaya staff-inu kathundo?")

# employer (angle 6): a textile shop owner wants a heavy bond for a trainee tailor -> reasonable, tied to real training cost; keep the cost record
duo("jsd012", "bond_clause", "B", "textile", "\"രണ്ട് വർഷത്തിനുള്ളിൽ\nപോയാൽ വലിയ പിഴ\"\nബോണ്ട് അങ്ങനെയല്ല", [
 ("V","wide","രമ്യേ, പുതിയ തയ്യൽ ട്രെയിനിയെ ആറുമാസം പഠിപ്പിക്കണം. രണ്ട് വർഷത്തിനുള്ളിൽ പോയാൽ വലിയൊരു പിഴ ബോണ്ടിൽ എഴുതട്ടെ?"),
 ("A","A","പ്രകാശേ, ബോണ്ട് ശിക്ഷയല്ല. ശരിക്കും ചെലവായ പരിശീലനത്തിന് ന്യായമായ തുക വരെയേ സാധാരണ നിലനിൽക്കൂ."),
 ("V","V","അപ്പോ ആ ചെലവ് എങ്ങനെ കാണിക്കും?"),
 ("A","wide","ട്രെയിനറുടെ സമയം, തുണി, ക്ലാസ്: എല്ലാം എഴുതി വെക്ക്. ബോണ്ട് തുക അതിനോട് ചേർന്നിരിക്കണം, അപ്പോയിന്റ്മെന്റ് ലെറ്ററിലും."),
 ("V","V","പോയാൽ വേറെ കടയിൽ ജോലി ചെയ്യരുത് എന്നും എഴുതാമോ?"),
 ("A","wide","ജോലി വിട്ട ശേഷമുള്ള അത്തരം നിയന്ത്രണം പൊതുവെ സാധുവല്ല. പരിശീലനത്തിന്റെ കണക്കാണ് ബോണ്ടിന്റെ ബലം.")],
 "പരിശീലനത്തിന്റെ കണക്കാണ്\nബോണ്ടിന്റെ ബലം", CTA_OFFERCHECK, theme="faq",
 cap_ml="ട്രെയിനിക്ക് വലിയ പിഴയുള്ള ബോണ്ട് എഴുതാൻ ഒരുങ്ങുകയാണോ? ട്രെയിനിംഗ് ബോണ്ട് സാധാരണ നിലനിൽക്കുന്നത് ശരിക്കുള്ള പരിശീലനച്ചെലവിനോട് ചേർന്ന ന്യായമായ തുകയ്ക്ക് മാത്രം, ശിക്ഷയായല്ല. ചെലവ് എഴുതി വെക്കുക. ജോലി വിട്ട ശേഷമുള്ള നോൺ-കോമ്പീറ്റ് പൊതുവെ സാധുവല്ല. നിങ്ങളുടെ ബോണ്ട് എങ്ങനെയാ?",
 cap_en="About to write a heavy penalty bond for a trainee? Training bonds usually hold only for a reasonable amount tied to real training cost, not as a penalty, so keep a record of that cost. Post-exit non-competes are generally void in India. How is your bond written?",
 cap_mg="Trainee-kku valiya pizhayulla bond ezhuthaan orungukayaano? Training bond saadhaarana nilanilkkunnathu shariykkulla parisheelana chelavinodu chernna nyaayamaaya thukaykku maathram, shikshayaayalla. Chelavu ezhuthi vekkuka. Joli vitta seshamulla non-compete pothuve saadhuvalla. Ningalude bond enganeyaa?")

# employer (angle 1, probation and notice): a courier hub lets a new hand go after a month; the letter said nothing on probation or notice
duo("jsd013", "employer_fix", "A", "courier", "ഒരു മാസം കഴിഞ്ഞ്\n\"നാളെ മുതൽ വരണ്ട\"\nകത്തിൽ ഒന്നുമില്ല", [
 ("A","wide","അരവിന്ദേ, പുതിയ ഡെലിവറി പയ്യനോട് ഒരു മാസം കഴിഞ്ഞ് നാളെ മുതൽ വരണ്ട എന്ന് പറഞ്ഞു. ഇപ്പോ അവൻ പരാതിയുമായി വന്നു."),
 ("V","V","ജയേ, അവന്റെ കത്തിൽ പ്രൊബേഷൻ എത്ര, നോട്ടീസ് എത്ര എന്ന് എഴുതിയിരുന്നോ?"),
 ("A","A","കത്ത് ഒരു വരിയാ. പേരും ശമ്പളവും മാത്രം."),
 ("V","wide","അപ്പോ രണ്ടുപേർക്കും നിയമം അറിയില്ല, തർക്കം ഉറപ്പ്. അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ പ്രൊബേഷനും നോട്ടീസും തെളിച്ച് എഴുതണം."),
 ("A","A","അടുത്ത ആൾക്ക് ആദ്യ ദിവസം തന്നെ മുഴുവൻ കത്ത്."),
 ("V","wide","എഴുതാത്ത നിയമം, തീരാത്ത തർക്കം.")],
 "എഴുതാത്ത നിയമം,\nതീരാത്ത തർക്കം", CTA_OFFERCHECK, theme="faq",
 cap_ml="പുതിയ സ്റ്റാഫിനെ ഒരു മാസം കഴിഞ്ഞ് പറഞ്ഞുവിട്ടപ്പോൾ തർക്കമായോ? പ്രൊബേഷൻ എത്ര, നോട്ടീസ് എത്ര എന്ന് അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ആദ്യ ദിവസം തന്നെ എഴുതുക; ജോലി, ശമ്പളവും പിരിവും, സമയവും കൂടെ. ഇത് അന്തിമ നിയമോപദേശമല്ല. നിങ്ങളുടെ കത്തിൽ നോട്ടീസ് ഉണ്ടോ?",
 cap_en="Let a new hire go after a month and ended up in a dispute? Write probation and notice clearly in the appointment letter from day one, along with the role, pay and its split, and hours. General information, not final legal advice. Does your letter state the notice period?",
 cap_mg="Puthiya staff-ine oru maasam kazhinju paranjuvittappol tharkkamaayo? Probation ethra, notice ethra ennu appointment letter-il aadya divasam thanne ezhuthuka; joli, shambalavum pirivum, samayavum koode. Ithu antima niyamopadeshamalla. Ningalude kathil notice undo?")

# job seeker (angle 3): a fresher's first salary slip shows PF deducted; how to check it reached EPFO
duo("jsd014", "fresher_offer", "B", "hostel", "ആദ്യ ശമ്പള സ്ലിപ്പ്.\nPF പിടിച്ചു.\nഎവിടെ പോയി?", [
 ("V","wide","അലീനേ, ആദ്യ ശമ്പള സ്ലിപ്പിൽ PF പിടിച്ചതായി കാണുന്നു. അത് ശരിക്കും അടച്ചോ എന്ന് എങ്ങനെ അറിയും?"),
 ("A","A","സഞ്ജൂ, HR-നോട് നിന്റെ UAN ചോദിക്ക്. ഓരോരുത്തരുടെയും സ്ഥിരമായ PF നമ്പർ."),
 ("V","V","കിട്ടിയാൽ?"),
 ("A","wide","EPFO പാസ്ബുക്കിൽ ഓൺലൈനായോ UMANG ആപ്പിലോ നോക്ക്. ഓരോ മാസത്തെ അടവും അവിടെ കാണാം."),
 ("V","V","ഒരു മാസം കാണുന്നില്ലെങ്കിൽ?"),
 ("A","wide","ആദ്യം HR-നോട് എഴുതി ചോദിക്ക്. സ്ലിപ്പിലെ PF പാസ്ബുക്കിലും കാണണം.")],
 "സ്ലിപ്പിലെ PF\nപാസ്ബുക്കിലും കാണണം", CTA_PFCHECK, theme="faq",
 cap_ml="ആദ്യ ശമ്പള സ്ലിപ്പിൽ PF (പ്രോവിഡന്റ് ഫണ്ട്) പിടിച്ചോ? HR-നോട് UAN (ഓരോരുത്തരുടെയും സ്ഥിരമായ PF നമ്പർ) ചോദിക്കുക; EPFO പാസ്ബുക്കിൽ ഓൺലൈനായോ UMANG ആപ്പിലോ ഓരോ മാസത്തെ അടവും നോക്കാം. കാണുന്നില്ലെങ്കിൽ ആദ്യം HR-നോട് എഴുതി ചോദിക്കുക. നിങ്ങൾ പാസ്ബുക്ക് നോക്കിയോ?",
 cap_en="PF (Provident Fund) deducted on your first salary slip? Ask HR for your UAN (your permanent PF number) and check each month's deposit in the EPFO passbook online or on the UMANG app. If a month is missing, ask HR in writing first. Have you checked your passbook?",
 cap_mg="Aadya shambala slip-il PF (Provident Fund) pidicho? HR-nodu UAN (oro aaludeyum sthiramaaya PF number) chodikkuka; EPFO passbook-il online-aayo UMANG app-ilo oro maasathe adavum nokkaam. Kaanunnillenkil aadyam HR-nodu ezhuthi chodikkuka. Ningal passbook nokkiyo?")
