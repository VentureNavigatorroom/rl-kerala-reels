# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd094', 'small_trader_acc', 'A', 'beach', 'എല്ലാ ബില്ലുകളും കണക്കിൽ\nപെടുത്തുന്നുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, ചെറിയ ചെറിയ ബില്ലുകൾ ഒക്കെ എന്തിനാണ് കണക്കിൽ എഴുതുന്നത്?'), ('V', 'V', 'ദിവ്യേ, കടയിൽ വരുന്ന ചെറിയ തുക പോലും അക്കൗണ്ടിൽ കാണിക്കണം.'), ('A', 'A', 'എല്ലാ വരവും ചെലവും കൃത്യമായി സൂക്ഷിച്ചാൽ പിന്നീട് പ്രശ്നം ഒഴിവാക്കാം.'), ('V', 'wide', 'ചെറിയ കണക്കിലെ പിഴവുകൾ വലിയ കുരുക്കായി മാറും.')],
 'എല്ലാ വരവും ചെലവും\nകണക്കിൽ സൂക്ഷിക്കുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='കടയിലെ ചെറിയ കണക്കുകൾ പോലും എങ്ങനെ സൂക്ഷിക്കണം? വിവരങ്ങൾക്കായി ഈ വീഡിയോ കാണൂ.',
 cap_en='How to keep track of even small shop accounts? Watch this video.',
 cap_mg='Kadayile cheriya kanakukal pularthuvan ee reel kaanu.')

duo('acd095', 'new_company_acc', 'B', 'home', 'പുതിയ നിയമത്തിൽ ടാക്സ് ഇയർ അറിയാമോ?', [('A', 'wide', 'അരുണേ, പുതിയ ഇൻകം ടാക്സ് നിയമം വന്ന ശേഷം എന്തൊക്കെയാണ് മാറ്റങ്ങൾ?'), ('V', 'V', 'സ്നേഹേ, പഴയ രീതികൾ മാറി ഇപ്പോൾ പുതിയ ടാക്സ് ഇയർ ആണ് വന്നിട്ടുള്ളത്.'), ('A', 'A', 'ഏപ്രിൽ ഒന്ന് മുതൽ പുതിയ നിയമത്തിലെ സെക്ഷൻ നമ്പറുകൾ ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'ഇനി മുതൽ കണക്കുകൾ പുതിയ രീതിയിൽ തന്നെ നോക്കണം.')],
 'പുതിയ നിയമങ്ങൾ അറിയുക\nകണക്കുകൾ കൃത്യമാക്കുക', topics.CTAS['acc'][0], theme='new',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് നിയമത്തെക്കുറിച്ചും ടാക്സ് ഇയറിനെക്കുറിച്ചും അറിയേണ്ടതെല്ലാം.',
 cap_en='Everything you need to know about the new income tax act and tax year.',
 cap_mg='Puthiya income tax niyamam kurichulla vivarangal.')

duo('acd096', 'notice_holder', 'B', 'rooftop', 'മൂന്ന് വർഷം കഴിഞ്ഞുള്ള റിട്ടേൺ\nപോർട്ടൽ', [('A', 'wide', 'ശ്യാമേ, പഴയ റിട്ടേൺ ഒന്നും ഇതുവരെ ഫയൽ ചെയ്തിട്ടില്ല.'), ('V', 'V', 'ആര്യേ, മൂന്ന് വർഷം കഴിഞ്ഞാൽ പിന്നെ പോർട്ടൽ എടുക്കുമോ?'), ('A', 'A', 'ഇപ്പോൾ മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ വഴി അത് ചെയ്യാൻ കഴിയില്ല.'), ('V', 'wide', 'കാലാവധി കഴിയുന്നതിന് മുൻപ് തന്നെ റിട്ടേൺ പൂർത്തിയാക്കുക.')],
 'കാലാവധി കഴിയും മുൻപ്\nറിട്ടേണുകൾ പൂർത്തിയാക്കുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='മൂന്ന് വർഷം കഴിഞ്ഞുള്ള ജിഎസ്ടി റിട്ടേൺ ഫയലിംഗിനെക്കുറിച്ചുള്ള പ്രധാന വിവരം.',
 cap_en='Important update on GST return filing after three years.',
 cap_mg='Moonu varsham kazhinjulla GST return filing vivarangal.')

duo('acd097', 'small_trader_acc', 'A', 'home', 'ജിഎസ്ടി നിരക്കിൽ വന്ന മാറ്റം\nഅറിഞ്ഞോ?', [('A', 'wide', 'അരുണേ, കടയിലെ ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയറിലെ ജിഎസ്ടി നിരക്കുകൾ മാറിയോ?'), ('V', 'V', 'സ്നേഹേ, കഴിഞ്ഞ സെപ്റ്റംബറിൽ പുതിയ നിരക്കുകൾ നിലവിൽ വന്നിട്ടുണ്ട്.'), ('A', 'A', 'അഞ്ച് ശതമാനവും പതിനെട്ട് ശതമാനവുമായാണ് പലതും ക്രമീകരിച്ചിട്ടുള്ളത്.'), ('V', 'wide', 'ബില്ലുകൾ അടിക്കുമ്പോൾ പുതിയ നിരക്കുകൾ തന്നെ നൽകാൻ ശ്രദ്ധിക്കണം.')],
 'പുതിയ ജിഎസ്ടി നിരക്കുകൾ\nബില്ലുകളിൽ പാലിക്കുക', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജിഎസ്ടി നിരക്കുകളിൽ വന്ന മാറ്റങ്ങളും ബില്ലിംഗിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങളും.',
 cap_en='Changes in GST rates and what to keep in mind while billing.',
 cap_mg='GST nirekkukalil vanna mattangalum billingum.')

duo('act098', 'new_company_acc', 'B', 'office', '3 കാര്യം: പുതിയ ബിസിനസ് അക്കൗണ്ട്\nതുടങ്ങുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ അക്കൗണ്ട് കാര്യങ്ങളിൽ എന്ത് ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹ, ആദ്യമായി വരവും ചെലവും രേഖപ്പെടുത്താൻ ഒരു സിസ്റ്റം വേണം.'), ('A', 'A', 'രണ്ടാമതായി ജിഎസ്ടി ഉൾപ്പെടെയുള്ള കാര്യങ്ങൾ കൃത്യമായി അറിയണം.'), ('V', 'wide', 'മൂന്നാമതായി സമയബന്ധിതമായി റിട്ടേണുകൾ നൽകാൻ ഒരു വിദഗ്ദ്ധനെ കാണുക.')],
 'ശരിയായ അക്കൗണ്ട് രീതികൾ\nബിസിനസ് സുരക്ഷിതമാക്കും', topics.CTAS['acc'][1], theme='tip',
 cap_ml='പുതിയ ബിസിനസ് അക്കൗണ്ട് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Three important things to know when starting new business accounts.',
 cap_mg='Puthiya business account thudangumbol arinjirikkanulla moonu karyangal.')

toon('acx15', 'notice_holder', 'B', {'A': 'സനൽ', 'B': 'അമ്മൂമ്മ', 'C': 'മീര'}, 'GSTR-1 ലെ തെറ്റ്\nGSTR-3B-യിൽ മാറ്റി എഴുതാൻ\nപറ്റുമോ?', [('A', 'GSTR-3B റിട്ടേണിലെ സെയിൽസ് കണക്കുകൾ ഇനി തിരുത്താൻ ആകുമോ?'), ('B', 'GSTR-1 സമർപ്പിച്ചാൽ 3B കണക്കുകൾ പോർട്ടൽ പൂട്ടി വെക്കും സനലേ.'), ('A', 'പിന്നെ തെറ്റുകൾ എങ്ങനെ ശരിയാക്കും അമ്മൂമ്മേ?'), ('B', 'GSTR-3B ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് GSTR-1A ഫോം വഴി അത് മാറ്റി നൽകാം.')],
 {'title': 'GST റിട്ടേൺ തിരുത്തൽ', 'rows': [('GSTR-3B', 'കണക്കുകൾ ലോക്ക്'), ('തിരുത്താൻ', 'GSTR-1A ഫോം'), ('സമയം', '3B-ക്ക് മുമ്പ്')], 'total': ('ശ്രദ്ധിക്കുക', 'കൃത്യത പ്രധാനം')},
 ['GSTR-1 നൽകിയാൽ GSTR-3B കണക്കുകൾ പോർട്ടലിൽ ലോക്കാകും.', 'തെറ്റുകൾ തിരുത്താൻ GSTR-3B ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് GSTR-1A ഉപയോഗിക്കുക.'],
 'GSTR-1 കണക്കുകൾ ശ്രദ്ധിച്ച്\nനൽകുക. തെറ്റുണ്ടായാൽ GSTR-1A\nവഴി മാറ്റാം.', topics.CTAS['acc'][1], mentor='B', series='സനലിന്റെ കണക്കുപുസ്തകം', ep=15, next='പുതിയ ഇൻകം ടാക്സ് ആക്ട് മാറ്റങ്ങൾ അടുത്തതിൽ.', scene='office', theme='crm',
 cap_ml='സനലിന്റെ കണക്കുപുസ്തകം, എപ്പിസോഡ് 15: GST റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ സെയിൽസ് കണക്കുകളിൽ തെറ്റ് വന്നാൽ എങ്ങനെ മാറ്റി നൽകാം? GSTR-1A ഫോം ഉപയോഗിക്കുന്ന രീതി മനസ്സിലാക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് ACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ. അടുത്ത എപ്പിസോഡിനായി പേജ് ഫോളോ ചെയ്യുക.',
 cap_en="Sanal's Ledger, episode 15: How to fix sales figure mistakes in GST returns using GSTR-1A before filing GSTR-3B. Comment ACCOUNTS to learn more. Follow us so you don't miss the next episode.",
 cap_mg='Sanalinte Kanakkupusthakam, episode 15: GST returnil sales thettiyele? GSTR-1A vazhi engane matham ennu manassilakku. Kooduthal ariyaan ACCOUNTS ennu comment cheyyu. Adutha episode-nayi follow cheyyu.')

