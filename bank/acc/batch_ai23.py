# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act110', 'new_company_acc', 'A', 'rooftop', '3 കാര്യം:\nബില്ലുകൾ സൂക്ഷിക്കാൻ', [('A', 'wide', 'ശ്യാമേ, കമ്പനി തുടങ്ങി, ചെറിയ ബില്ലുകൾ ഒക്കെ വന്നു.'), ('V', 'V', 'ആര്യേ, ഇതെല്ലാം അക്കൗണ്ടിൽ ചേർക്കേണ്ടത് ആവശ്യമാണോ?'), ('A', 'A', 'ഓരോ ചെറിയ രസീതും കണക്കിൽ വരണം.'), ('V', 'wide', 'കൃത്യമായ സൂക്ഷിക്കൽ ഭാവിയിൽ തുണയാകും.')],
 'എല്ലാ രസീതും\nകണക്കിൽ വേണം', topics.CTAS['acc'][1], theme='tip',
 cap_ml='ബിസിനസിലെ ഓരോ രസീതും കണക്കിൽ ചേർക്കണം. ചെറിയ ചെലവുകൾ പോലും കൃത്യമായി സൂക്ഷിക്കുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Every receipt matters in accounts. Keep track of all small expenses from day one.',
 cap_mg='Ellaa receiptum kanakkil veranam. Cheriya selavukalum sradhikkuka.')

duo('acd112', 'notice_holder', 'B', 'metro', 'GSTR-1 ശരിയായാൽ\n3B തടസ്സമില്ല', [('A', 'wide', 'കിരണേ, ജി.എസ്.ടി റിട്ടേണിൽ സെയിൽസ് തുക മാറിക്കിടക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇത് 3B-യിൽ നേരെ ഫയൽ ചെയ്യാൻ പറ്റുമോ?'), ('A', 'A', 'ആദ്യം GSTR-1-ൽ തിരുത്തലുകൾ വരുത്തണം.'), ('V', 'wide', 'അതിനുശേഷമേ 3B ഫയൽ ചെയ്യാവൂ.')],
 'ആദ്യം GSTR-1\nപിന്നെ 3B', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി സെയിൽസ് കണക്കുകൾ നൽകും മുൻപ് GSTR-1 പരിശോധിക്കുക. തെറ്റുകൾ തിരുത്തിയ ശേഷം മാത്രം അടുത്തത് ചെയ്യുക.',
 cap_en='Fix your sales figures in GSTR-1 before filing GSTR-3B to avoid mismatches.',
 cap_mg='GSTR-1 thiruthiya sesham matram 3B file cheyyuka. Samshayangal comment cheyyu.')

duo('acd113', 'small_trader_acc', 'B', 'hospital', 'പുതിയ നിയമം:\nടാക്സ് വർഷം', [('A', 'wide', 'ജോസഫേ, ഏപ്രിൽ മാസം മുതൽ പുതിയ നിയമം ബാധകമാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, പഴയ സെക്ഷൻ നമ്പറുകൾ ഇനി മാറ്റമില്ലേ?'), ('A', 'A', 'പുതിയ ആക്ട് അനുസരിച്ച് ടാക്സ് വർഷം മാറിയിട്ടുണ്ട്.'), ('V', 'wide', 'മാറ്റങ്ങൾ അറിഞ്ഞ് മാത്രം റിട്ടേൺ നൽകുക.')],
 'പുതിയ നിയമം\nശ്രദ്ധിക്കുക', topics.CTAS['acc'][0], theme='new',
 cap_ml='പുതിയ ആക്ട് വന്നതോടുകൂടി കണക്കുകൾ നൽകുന്ന രീതിയിലും മാറ്റങ്ങൾ വന്നിട്ടുണ്ട്. പുതിയ നിയമങ്ങൾ മനസ്സിലാക്കി മുന്നോട്ട് പോവുക.',
 cap_en='The new tax act brings changes to terms and sections. Stay updated with current rules.',
 cap_mg='Puthiya tax act anusarichu maatangal vannittundu. Arukanam ee vishayangal.')

toon('acx18', 'small_trader_acc', 'B', {'A': 'സനൽ', 'B': 'അമ്മൂമ്മ', 'C': 'മീര'}, 'പുതിയ നിയമപ്രകാരം\nടാക്സ് ഇയർ\nഎപ്പോൾ മുതൽ?', [('A', 'മീരേ, പുതിയ ഇൻകം ടാക്സ് ആക്ട് വന്നതോടുകൂടി ടാക്സ് ഇയർ മാറുന്നുണ്ടോ?'), ('C', 'സനലേ, പുതിയ നിയമം വന്നത് മുതൽ ടാക്സ് ഇയർ എന്ന വാക്കാണ് ഉപയോഗിക്കുന്നത്.'), ('A', 'സെക്ഷൻ നമ്പറുകളിലും മാറ്റം വന്നിട്ടുണ്ടോ?'), ('C', 'ഉണ്ട് സനലേ, പുതിയ സെക്ഷൻ നമ്പറുകൾ ശ്രദ്ധയോടെ മനസ്സിലാക്കണം.')],
 {'title': 'പുതിയ നിയമം', 'rows': [('മാറ്റം', 'ടാക്സ് ഇയർ രീതി'), ('ശ്രദ്ധ', 'പുതിയ സെക്ഷൻ നമ്പറുകൾ'), ('നിയമം', 'ഇൻകം ടാക്സ് ആക്ട്')], 'total': ('വിവരം', 'കൃത്യമായി അറിയുക')},
 ['പുതിയ നിയമപ്രകാരം ടാക്സ് ഇയർ എന്ന രീതി ബാധകമാണ്.', 'സെക്ഷൻ നമ്പറുകളിലും മാറ്റങ്ങൾ വന്നിട്ടുണ്ട്.'],
 'പുതിയ ടാക്സ് നിയമങ്ങൾ\nകൃത്യമായി മനസ്സിലാക്കുക.', topics.CTAS['acc'][1], mentor='B', series='സനലിന്റെ കണക്കുപുസ്തകം', ep=18, next='അടുത്ത എപ്പിസോഡിൽ പുതിയ വിഷയവുമായി കാണാം.', scene='office', theme='faq',
 cap_ml='സനലിന്റെ കണക്കുപുസ്തകം, എപ്പിസോഡ് 18: പുതിയ ഇൻകം ടാക്സ് നിയമത്തെക്കുറിച്ചും ടാക്സ് ഇയറിനെക്കുറിച്ചും മീര പറയുന്നു. ബിസിനസുകാർ ഇത് അറിഞ്ഞിരിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.\n\nACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ\n\nതുടർ്ന്നും കാണാൻ ഫോളോ ചെയ്യൂ.',
 cap_en='Sanalinte Kanakkupusthakam, episode 18: Meera explains the new tax year updates. Stay updated for your business. Comment your questions below!\n\nComment ACCOUNTS\n\nFollow for more updates.',
 cap_mg='Sanalinte Kanakkupusthakam, episode 18: New tax year rules paranj kodukkunnu. Comment ACCOUNTS cheyyoo.')
