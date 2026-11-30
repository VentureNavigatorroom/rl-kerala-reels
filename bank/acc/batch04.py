# acc batch 04 (30 Nov): 3D duo reels, explainers first (GSTR-1, GSTR-3B, GSTR-1A, Tax Year), then the ITR late fee threshold and billing after the rate reset.
# Invented names, sectors and towns. Facts only from topics.FACTS_ACC (ITR late fee Rs 1,000 up to Rs 5 lakh income, else Rs 5,000: statutory). No fixed due dates, no tax amounts for them, no fees of ours.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_ITR, CTA_ACCOUNTS = topics.CTA_ITR, topics.CTA_ACCOUNTS

# explainer (glossary GSTR-1 / GSTR-3B): a new trader hears two form names every month and mixes them up
duo("acd011", "small_trader_acc", "B", "fishmarket", "GSTR-1, GSTR-3B.\nരണ്ടും ഒന്നല്ലേ?\nഅല്ല", [
 ("A", "wide", "ആന്റണിച്ചേട്ടാ, അക്കൗണ്ടന്റ് എല്ലാ മാസവും GSTR-1, GSTR-3B എന്ന് പറയും. രണ്ടും ഒന്നല്ലേ?"),
 ("V", "V", "സുമേ, അല്ല. GSTR-1 എന്നാൽ ഈ മാസം കൊടുത്ത ബില്ലുകളുടെ ലിസ്റ്റ്. ആർക്ക്, എത്രയുടെ ബിൽ."),
 ("A", "A", "അപ്പോ GSTR-3B?"),
 ("V", "V", "അത് ടാക്സ് അടയ്ക്കുന്ന റിട്ടേൺ. 2025 ജൂലൈ മുതൽ അതിലെ വിൽപ്പന കണക്ക് GSTR-1-ൽ നിന്ന് നേരിട്ട് വരും."),
 ("A", "wide", "അപ്പോ ആദ്യത്തേത് ശരിയായാലേ രണ്ടാമത്തേത് ശരിയാകൂ."),
 ("V", "wide", "ആദ്യം ബില്ലിന്റെ ലിസ്റ്റ്, പിന്നെ ടാക്സ്.")],
 "ആദ്യം ബില്ലിന്റെ ലിസ്റ്റ്,\nപിന്നെ ടാക്സ്", CTA_ACCOUNTS, theme="faq",
 cap_ml="GSTR-1 എന്നാൽ കൊടുത്ത ബില്ലുകളുടെ ലിസ്റ്റ്, GSTR-3B എന്നാൽ ടാക്സ് അടയ്ക്കുന്ന റിട്ടേൺ. 2025 ജൂലൈ മുതൽ 3B-യിലെ വിൽപ്പന കണക്ക് GSTR-1-ൽ നിന്ന് ലോക്ക് ആയി വരും. നിങ്ങൾ ആദ്യം ഏതാണ് ഫയൽ ചെയ്യുന്നത്?",
 cap_en="GSTR-1 and GSTR-3B are not the same. GSTR-1 is the list of invoices you issued; GSTR-3B is the return where you pay the tax. From July 2025 the sales figures in 3B come locked from GSTR-1, so the first has to be right. Which do you file first?",
 cap_mg="GSTR-1 ennaal kodutha billukalude list, GSTR-3B ennaal tax adaykkunna return. 2025 July muthal 3B-yile vilpana kanakku GSTR-1-il ninnu lock aayi varum. Ningal aadyam ethaanu file cheyyunnathu?")

# explainer (glossary GSTR-1A): "there's a form just for fixing mistakes?" - a hardware dealer learns it exists
duo("acd012", "small_trader_acc", "A", "rubber", "\"GSTR-1A\" എന്ന്\nകേട്ടു. ഇതും\nഒരു റിട്ടേണോ?", [
 ("A", "wide", "തോമസേ, ബിൽ ലിസ്റ്റിൽ ഒരു തുക തെറ്റിയാൽ GSTR-1A എന്നൊരു വഴിയുണ്ടെന്ന് CA പറഞ്ഞു. അതെന്താ?"),
 ("V", "V", "ജോയിച്ചേട്ടാ, GSTR-1-ൽ കൊടുത്ത ബിൽ വിവരം തിരുത്താനുള്ള ഫോം ആണ് അത്."),
 ("A", "A", "എപ്പോൾ ചെയ്യണം? 3B കഴിഞ്ഞിട്ട് മതിയോ?"),
 ("V", "V", "3B ഫയൽ ചെയ്യും മുമ്പ്. 3B-യിലെ വിൽപ്പന കണക്ക് ലോക്ക് ആയി വരുന്നതുകൊണ്ട് തിരുത്ത് അതിന് മുമ്പ് വേണം."),
 ("A", "wide", "അപ്പോ ലിസ്റ്റ് നോക്കി, തിരുത്തി, പിന്നെ ടാക്സ്."),
 ("V", "wide", "തെറ്റ് കണ്ടാൽ 1A, എന്നിട്ട് 3B.")],
 "തെറ്റ് കണ്ടാൽ 1A,\nഎന്നിട്ട് 3B", CTA_ACCOUNTS, theme="new",
 cap_ml="GSTR-1A എന്നാൽ GSTR-1-ൽ കൊടുത്ത ബിൽ വിവരം തിരുത്താനുള്ള ഫോം. 3B-യിലെ വിൽപ്പന കണക്ക് GSTR-1-ൽ നിന്ന് ലോക്ക് ആയി വരുന്നതുകൊണ്ട് തിരുത്ത് 3B-ക്ക് മുമ്പ്. നിങ്ങൾ GSTR-1A ഉപയോഗിച്ചിട്ടുണ്ടോ?",
 cap_en="What is GSTR-1A? It's the form to correct invoice details already reported in GSTR-1. Because the sales figures in GSTR-3B come locked from GSTR-1, make the correction before you file 3B. Have you ever used GSTR-1A?",
 cap_mg="GSTR-1A ennaal GSTR-1-il kodutha bill vivaram thiruthaanulla form. 3B-yile vilpana kanakku GSTR-1-il ninnu lock aayi varunnathukondu thiruthu 3B-kku mumbu. Ningal GSTR-1A upayogichittundo?")

# explainer (glossary Tax Year): a retired teacher's tuition income; "previous year / assessment year" words are gone
duo("acd013", "freelancer_itr", "B", "veranda", "\"അസസ്മെന്റ് ഇയർ\"\nഎന്ന് പറഞ്ഞു.\nമോൾ: \"ഇനി ടാക്സ് ഇയർ\"", [
 ("A", "wide", "ബാലേട്ടാ, ട്യൂഷൻ വരുമാനത്തിന്റെ റിട്ടേൺ നോക്കുമ്പോൾ ഫോമിൽ ടാക്സ് ഇയർ എന്ന് കാണുന്നു. ഇതെന്താ പുതിയത്?"),
 ("V", "V", "ശാന്തേ, 2026 ഏപ്രിൽ 1 മുതൽ പുതിയ ഇൻകം ടാക്സ് ആക്ട്, 2025 വന്നു. 1961-ലെ പഴയ നിയമം മാറി."),
 ("A", "A", "അപ്പോ പഴയ സെക്ഷൻ നമ്പറുകളോ?"),
 ("V", "V", "അവയും പുതിയതാണ്. വരുമാനം വരുന്ന വർഷത്തിന് ഇനി ടാക്സ് ഇയർ എന്ന ഒറ്റ പേര്. പഴയ കുറിപ്പ് നോക്കി ഫയൽ ചെയ്യരുത്."),
 ("A", "wide", "അപ്പോ പഴയ ഡയറി മാറ്റി, ടീമിനോട് ചോദിച്ച് ചെയ്യാം."),
 ("V", "wide", "നിയമം പുതിയത്, കുറിപ്പും പുതിയതാകണം.")],
 "നിയമം പുതിയത്,\nകുറിപ്പും പുതിയതാകണം", CTA_ITR, theme="faq",
 cap_ml="2026 ഏപ്രിൽ 1 മുതൽ ഇൻകം ടാക്സ് ആക്ട്, 2025 പഴയ 1961 നിയമത്തിന് പകരം വന്നു. \"ടാക്സ് ഇയർ\" എന്ന പുതിയ വാക്കും പുതിയ സെക്ഷൻ നമ്പറുകളും. പഴയ കുറിപ്പ് നോക്കി ഫയൽ ചെയ്യരുത്. ഈ മാറ്റം നിങ്ങൾ ശ്രദ്ധിച്ചിരുന്നോ?",
 cap_en="What is a 'Tax Year'? From 1 April 2026 the Income-tax Act, 2025 replaced the 1961 Act, with the 'Tax Year' term and new section numbers. Don't file from old notes; check with someone who works with the new Act. Had you noticed the change?",
 cap_mg="2026 April 1 muthal Income-tax Act, 2025 pazhaya 1961 niyamathinu pakaram vannu. 'Tax Year' enna puthiya vaakkum puthiya section numbers-um. Pazhaya kurippu nokki file cheyyaruthu. Ee maattam ningal shraddhichirunno?")

# faq (ITR late fee threshold): a wedding photographer was told "late ITR is only 1,000", but his income is above 5 lakh
duo("acd014", "freelancer_itr", "A", "weddinghall", "\"ITR വൈകിയാൽ\n1,000 മതി\" എന്ന്\nകൂട്ടുകാരൻ", [
 ("A", "wide", "ശരത്തേ, ITR വൈകിയാലും ആയിരം രൂപ ലേറ്റ് ഫീ മതിയെന്ന് കൂട്ടുകാരൻ പറഞ്ഞു. അപ്പോ പതുക്കെ ചെയ്യാം."),
 ("V", "V", "കാവ്യേ, കൂട്ടുകാരന്റെ വരുമാനം എത്രയാ? നിന്റെ ഫോട്ടോഗ്രഫി വരുമാനം അതിനേക്കാൾ കൂടുതലല്ലേ?"),
 ("A", "A", "ഈ വർഷം 5 ലക്ഷത്തിന് മുകളിൽ പോയി. അത് മാറ്റുമോ?"),
 ("V", "V", "മാറ്റും. 5 ലക്ഷം വരെ വരുമാനമെങ്കിൽ 1,000 രൂപ. അതിന് മുകളിൽ 5,000 രൂപ വരെ ലേറ്റ് ഫീ വരാം."),
 ("A", "wide", "കൂട്ടുകാരന്റെ കണക്ക് എന്റേതല്ല. ഡ്യൂ ഡേറ്റ് ടീമിനോട് ചോദിച്ച് നേരത്തെ ചെയ്യാം."),
 ("V", "wide", "അവന്റെ ലേറ്റ് ഫീ, നിന്റെ ലേറ്റ് ഫീ അല്ല.")],
 "അവന്റെ ലേറ്റ് ഫീ,\nനിന്റെ ലേറ്റ് ഫീ അല്ല", CTA_ITR, theme="faq",
 cap_ml="ITR വൈകിയാലുള്ള ലേറ്റ് ഫീ വരുമാനം നോക്കിയാണ്: 5 ലക്ഷം വരെ 1,000 രൂപ, അതിന് മുകളിൽ 5,000 രൂപ വരെ. കൂട്ടുകാരന്റെ കണക്ക് നിങ്ങളുടേതാകണമെന്നില്ല. ഈ വർഷത്തെ ഡ്യൂ ഡേറ്റ് ടീമിനോട് ഉറപ്പാക്കുക. നിങ്ങൾ ഈ വർഷം ഫയൽ ചെയ്തോ?",
 cap_en="\"A late ITR is only 1,000 rupees,\" said a friend. That depends on income: up to 5 lakh it's 1,000 rupees, above that up to 5,000 rupees. Your friend's number may not be yours; check this year's due date with the team. Have you filed this year?",
 cap_mg="ITR vaikiyaalulla late fee varumaanam nokkiyaanu: 5 laksham vare 1,000 roopa, athinu mukalil 5,000 roopa vare. Koottukaarante kanakku ningaludethaakanamennilla. Ee varshathe due date team-inodu urappaakkuka. Ningal ee varsham file cheytho?")

# new (rate reset 22 Sep 2025): a garage's billing software still prints the old GST rate on every bill
duo("acd015", "small_trader_acc", "B", "garage", "ബില്ലിംഗ് സോഫ്റ്റ്‌വെയർ\nഇപ്പോഴും പഴയ\nGST നിരക്കിൽ", [
 ("A", "wide", "ജിതിനേ, കസ്റ്റമർ ചോദിച്ചു, ബില്ലിൽ GST നിരക്ക് ഇപ്പോഴും പഴയതാണല്ലോ എന്ന്."),
 ("V", "V", "ഐശ്വര്യേ, ശരിയാണ്. 2025 സെപ്റ്റംബർ 22 മുതൽ നിരക്കുകൾ മാറി, 5%, 18% എന്ന രീതിയിൽ. സോഫ്റ്റ്‌വെയർ ആരും പുതുക്കിയില്ല."),
 ("A", "A", "അപ്പോ ഇത്രയും മാസത്തെ ബില്ലുകൾ?"),
 ("V", "V", "അവ ഏതൊക്കെ എന്ന് ലിസ്റ്റ് ചെയ്ത് അക്കൗണ്ടന്റിനെ കാണിക്കണം. ഓരോ സാധനത്തിന്റെയും ശരിയായ നിരക്ക് അവർ നോക്കട്ടെ."),
 ("A", "wide", "ഇന്ന് തന്നെ സോഫ്റ്റ്‌വെയറിലെ നിരക്ക് പുതുക്കാം."),
 ("V", "wide", "നിയമം മാറിയാൽ, ബില്ലും മാറണം.")],
 "നിയമം മാറിയാൽ,\nബില്ലും മാറണം", CTA_ACCOUNTS, theme="new",
 cap_ml="2025 സെപ്റ്റംബർ 22-ന് GST നിരക്കുകൾ മാറി (5%, 18%, ചില സാധനങ്ങൾക്ക് 40%). ബില്ലിംഗ് സോഫ്റ്റ്‌വെയർ പുതുക്കിയില്ലെങ്കിൽ ഓരോ ബില്ലും പഴയ നിരക്കിൽ പോകും. ഓരോ സാധനത്തിന്റെ നിരക്കും അക്കൗണ്ടന്റിനോട് ഉറപ്പാക്കുക. നിങ്ങളുടെ ബില്ലിംഗ് സോഫ്റ്റ്‌വെയർ പുതുക്കിയോ?",
 cap_en="A customer noticed the garage's bills still showed the old GST rate. Rates were reset on 22 September 2025 (5% / 18%, 40% for a few goods), but nobody updated the billing software. List the affected bills, have your accountant confirm each item's rate, and update the software. Is yours updated?",
 cap_mg="2025 September 22-nu GST nirakkukal maari (5%, 18%, chila saadhanangalkku 40%). Billing software puthukkiyillenkil oro billum pazhaya nirakkil pokum. Oro saadhanathinte nirakkum accountant-inodu urappaakkuka. Ningalude billing software puthukkiyo?")

# explainer (glossary Nil return): a new caterer registered for GST before her first order
duo("acd016", "nil_filer", "A", "foodcourt", "ആദ്യ ഓർഡർ\nഇനിയും വന്നില്ല.\n\"നിൽ റിട്ടേൺ\" എന്താ?", [
 ("A", "wide", "ഡെന്നിസേ, കാറ്ററിംഗിന് GST എടുത്തു. ഓർഡർ ഇനിയും തുടങ്ങിയില്ല. CA നിൽ റിട്ടേൺ എന്ന് പറയുന്നു."),
 ("V", "V", "മരിയേ, വിൽപ്പന ഇല്ലാത്ത മാസവും ഫയൽ ചെയ്യുന്ന റിട്ടേൺ ആണ് നിൽ റിട്ടേൺ. എല്ലാ കോളത്തിലും പൂജ്യം."),
 ("A", "A", "ഒന്നും വിറ്റില്ലെങ്കിൽ എന്തിനാ ഫയൽ ചെയ്യുന്നത്?"),
 ("V", "V", "GST നമ്പർ ഉള്ളിടത്തോളം റിട്ടേൺ വേണം. ഫയൽ ചെയ്യാതെ വിട്ടാൽ പിന്നീട് പിഴയും തലവേദനയും."),
 ("A", "wide", "അപ്പോ ഓർഡർ ഇല്ലെങ്കിലും ഓരോ മാസവും ഓർമിക്കാം."),
 ("V", "wide", "വിൽപ്പന പൂജ്യമായാലും, റിട്ടേൺ വേണം.")],
 "വിൽപ്പന പൂജ്യമായാലും,\nറിട്ടേൺ വേണം", CTA_ACCOUNTS, theme="faq",
 cap_ml="നിൽ റിട്ടേൺ എന്നാൽ വിൽപ്പന ഇല്ലാത്ത മാസവും ഫയൽ ചെയ്യുന്ന GST റിട്ടേൺ. GST നമ്പർ ഉള്ളിടത്തോളം ഇത് വേണം. ഡ്യൂ ഡേറ്റ് ടീമിനോട് ഉറപ്പാക്കുക. നിങ്ങൾക്ക് വിൽപ്പന ഇല്ലാത്ത മാസങ്ങൾ ഉണ്ടായിട്ടുണ്ടോ?",
 cap_en="What is a nil return? It's the GST return you file for a month with no sales, all zeros. As long as you hold a GST number it's due, even before your first order. Check the due dates with the team. Have you had a month with no sales?",
 cap_mg="Nil return ennaal vilpana illaatha maasavum file cheyyunna GST return. GST number ullidatholam ithu venam. Due date team-inodu urappaakkuka. Ningalkku vilpana illaatha maasangal undaayittundo?")
