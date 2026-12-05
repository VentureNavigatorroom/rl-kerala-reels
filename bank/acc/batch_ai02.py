# acc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('acd021', 'notice_holder', 'A', 'office', '3 വർഷം കഴിഞ്ഞാൽ\nGST പോർട്ടൽ ബ്ലോക്കാകുമോ?', [('A', 'wide', 'രാഹുലേ, പഴയ കുറച്ച് GST റിട്ടേൺ ഫയൽ ചെയ്യാൻ ബാക്കിയുണ്ട്.'), ('V', 'V', 'നേഹ, ജൂലൈ 2025 മുതൽ മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്കാകും.'), ('A', 'A', 'അതായത് പഴയ കുടിശ്ശിക തീർക്കാൻ ലിമിറ്റ് ഉണ്ടെന്നാണോ?'), ('V', 'wide', 'അതെ, ആ സമയം കഴിഞ്ഞാൽ റിട്ടേൺ എടുക്കാൻ പറ്റില്ല.')],
 'പഴയ റിട്ടേൺ\nസമയത്ത് തീർക്കാം', topics.CTAS['acc'][1], theme='new',
 cap_ml='GST പോർട്ടലിൽ റിട്ടേൺ ഫയൽ ചെയ്യുന്നതിന് ഇപ്പോൾ സമയപരിധിയുണ്ട്. 2025 ജൂലൈ മുതൽ മൂന്ന് വർഷം കഴിഞ്ഞ റിട്ടേണുകൾ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും. പഴയ പെൻഡിംഗ് വർക്കുകൾ വേഗത്തിൽ തീർക്കുക. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en="GST portal now blocks returns once 3 years have passed from their due date. This rule started from the July 2025 tax period. Don't let your old returns pile up. Need help understanding this limit?",
 cap_mg='GST portalil pazhaya return file cheyyan limit undu. 3 varsham kazhinjal portal block aakum. Ningalude pazhaya returns pending aano? Kooduthal ariyan comment cheyyu.')

duo('acd022', 'small_trader_acc', 'A', 'metro', 'GSTR-3B ലോക്ക് ആയോ?\nമാറ്റാൻ ഒരു വഴിയുണ്ട്', [('A', 'wide', 'കിരണേ, എന്റെ GSTR-3B സെയിൽസ് മാറ്റാൻ പറ്റുന്നില്ല, ലോക്ക് ആണ്.'), ('V', 'V', 'അഞ്ജലീ, ജൂലൈ 2025 മുതൽ GSTR-1 വിവരങ്ങൾ 3B-യിൽ ലോക്ക് ആണ്.'), ('A', 'A', 'അപ്പോ എന്തെങ്കിലും തെറ്റ് വന്നാൽ എങ്ങനെ തിരുത്തും?'), ('V', 'wide', 'GSTR-1A ഉപയോഗിച്ച് 3B ഫയൽ ചെയ്യും മുമ്പ് മാറ്റാം.')],
 'തെറ്റുകൾ തിരുത്താൻ\nGSTR-1A ഉപയോഗിക്കാം', topics.CTAS['acc'][1], theme='crm',
 cap_ml='GSTR-1 ലെ വിവരങ്ങൾ ഇപ്പോൾ GSTR-3B യിൽ ഓട്ടോമാറ്റിക്കായി ലോക്ക് ആയി വരും. എന്തെങ്കിലും മാറ്റം വരുത്തണമെങ്കിൽ GSTR-1A എന്ന ഫോം ഉപയോഗിക്കാവുന്നതാണ്. നിങ്ങളുടെ ടാക്സ് ഫയലിംഗ് കൃത്യമാണോ? സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='From July 2025, GSTR-3B sales figures come locked from GSTR-1. If you need to make corrections, use GSTR-1A before filing 3B. Is your GST filing process updated? Let us know your thoughts.',
 cap_mg='GSTR-1 details ippo 3B-yil lock aayi varum. Ithel enthengilum mattam varuthan GSTR-1A upayogikkam. Ningalude GST filing krithyamano? Kooduthal ariyan comment cheyyu.')

duo('acd023', 'freelancer_itr', 'B', 'home', 'പുതിയ ഇൻകം ടാക്സ്\nനിയമം അറിഞ്ഞോ?', [('A', 'wide', 'അരുണേ, ഈ വർഷത്തെ ടാക്സ് ഫയൽ ചെയ്യാൻ പഴയ സെക്ഷൻ നോക്കിയാൽ മതിയോ?'), ('V', 'V', 'സ്നേഹേ, ഇല്ല, ഏപ്രിൽ 2026 മുതൽ പുതിയ ആക്ട് ആണ് നിലവിൽ വന്നത്.'), ('A', 'A', 'അപ്പോൾ പഴയ 1961-ലെ നിയമം മാറിയോ?'), ('V', 'wide', 'അതെ, ഇൻകം ടാക്സ് ആക്ട് 2025 പ്രകാരമാണ് ഇനി കാര്യങ്ങൾ.')],
 'പുതിയ നിയമം\nമാറിയ സെക്ഷനുകൾ', topics.CTAS['acc'][0], theme='new',
 cap_ml='1961-ലെ ഇൻകം ടാക്സ് നിയമത്തിന് പകരം 2026 ഏപ്രിൽ 1 മുതൽ പുതിയ നിയമം നിലവിൽ വന്നു. സെക്ഷൻ നമ്പറുകളിലും മാറ്റങ്ങൾ വന്നിട്ടുണ്ട്. നിങ്ങളുടെ ടാക്സ് പ്ലാനിംഗ് പുതിയ നിയമപ്രകാരമാണോ? കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='The Income-tax Act 2025 has replaced the old 1961 Act starting April 1, 2026. This means new section numbers and rules for the Tax Year. Are you aware of these changes? Ask your questions below.',
 cap_mg='Incometax Act 1961 mari ippo puthiya niyamam vannu. April 2026 muthal puthiya rules aanu. Ningalude ITR file cheyyan tayyaraano? Kooduthal ariyan comment cheyyu.')

duo('acd024', 'small_trader_acc', 'B', 'rooftop', 'ക്യാഷ് സെയിൽസ് മാത്രം\nറിട്ടേൺ വേണ്ടേ?', [('A', 'wide', 'ശ്യാമേ, എന്റെ കടയിൽ എല്ലാം ക്യാഷ് സെയിൽസ് ആണ്, നിൽ റിട്ടേൺ പോരേ?'), ('V', 'V', 'ആര്യേ, ക്യാഷ് ആയാലും ബാങ്ക് ആയാലും സെയിൽസ് നടന്നാൽ കാണിക്കണം.'), ('A', 'A', 'അക്കൗണ്ടിൽ വന്നാൽ മാത്രമല്ലേ ടാക്സ് ഡിപ്പാർട്ട്മെന്റ് അറിയൂ?'), ('V', 'wide', 'ബുക്സ് ഓഫ് അക്കൗണ്ട്സിൽ എല്ലാ വരുമാനവും കൃത്യമായി വേണം.')],
 'എല്ലാ കച്ചവടവും\nബുക്കിൽ വേണം', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ക്യാഷ് സെയിൽസ് മാത്രം നടക്കുന്നത് കൊണ്ട് നിൽ റിട്ടേൺ ഫയൽ ചെയ്യുന്നത് തെറ്റായ രീതിയാണ്. എല്ലാ വരുമാനവും ബുക്സ് ഓഫ് അക്കൗണ്ട്സിൽ രേഖപ്പെടുത്തേണ്ടതുണ്ട്. നിങ്ങളുടെ ബിസിനസ് അക്കൗണ്ടിംഗ് കൃത്യമാണോ? സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en="Cash sales are not the same as a nil month. Every receipt should reach your books of accounts regardless of the payment mode. Is your business record-keeping accurate? Let's discuss.",
 cap_mg='Cash sales mathramullavar nil return file cheyyunnath shariyalla. Ella varumanavum books of accountsil kanikkanam. Ningalude accounting krithyamano? Kooduthal ariyan comment cheyyu.')

duo('act025', 'small_trader_acc', 'B', 'classroom', '3 കാര്യം:\nGST റിട്ടേൺ നോട്ടീസ് ഒഴിവാക്കാം', [('A', 'wide', 'ആദർശേ, GST നോട്ടീസ് വരാതിരിക്കാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ആദ്യമായി എല്ലാ മാസവും നിൽ റിട്ടേൺ എങ്കിലും ഫയൽ ചെയ്യുക.'), ('A', 'A', 'പിന്നെ 3B-യും GSTR-1-ഉം തമ്മിൽ മിസ്മാച്ച് വരാതെ നോക്കണം.'), ('V', 'wide', 'പഴയ റിട്ടേണുകൾ മൂന്ന് വർഷം മുമ്പ് തീർക്കാനും മറക്കരുത്.')],
 'കൃത്യമായ ഫയലിംഗ്\nസമാധാനമുള്ള ബിസിനസ്', topics.CTAS['acc'][1], theme='tip',
 cap_ml='GST നോട്ടീസുകൾ ഒഴിവാക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക: നിൽ റിട്ടേൺ മുടക്കാതിരിക്കുക, റിപ്പോർട്ടുകളിലെ പൊരുത്തക്കേടുകൾ ഒഴിവാക്കുക, സമയപരിധിക്കുള്ളിൽ പഴയവ തീർക്കുക. നിങ്ങളുടെ ബിസിനസ് സുരക്ഷിതമാണോ? കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Avoid GST notices by following these 3 tips: file nil returns regularly, ensure GSTR-1 and 3B match, and clear old returns before the 3-year bar. Is your business compliant? Comment for more info.',
 cap_mg='GST notice ozhivakkan ee 3 karyangal shraddhikku. Krithyamayi return file cheyyukayum mismatch ozhivakkukayum cheyyaam. Ningalude GST filing shariyano? Kooduthal ariyan comment cheyyu.')
