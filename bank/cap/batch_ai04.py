# cap: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd122', 'founder_split', 'A', 'beach', 'എന്റെ പങ്കു\u202fപതിച്ചു\u202fപോവുകയോ?', [('A', 'wide', 'നിഖിലേ, A: പുതിയ റൗണ്ട് വന്നതോടെ ശതമാനം കുറയുന്നു.'), ('V', 'V', 'ദിവ്യേ, B: ഡൈല്യൂഷൻ എന്ത് അർത്ഥം?'), ('A', 'A', 'A: പുതിയ ഷെയറുകൾ ഇഷ്യൂ ചെയ്യുമ്പോൾ പഴയ ശതമാനം കുറയും.'), ('V', 'wide', 'B: പ്ലാൻ വച്ചാൽ അനുപാതം സംരക്ഷിക്കാൻ പറ്റും.')],
 'ഡൈല്യൂഷൻ ഭയമില്ല\nപ്ലാൻ വെച്ചാൽ കുറവ്', topics.CTAS['cap'][1], theme='crm',
 cap_ml='റൗണ്ട്\u202fവന്നാൽ\u202fശതമാനം\u202fകുറയുമോ? ഡൈല്യൂഷൻ\u202fഅർത്ഥം\u202fപ്ലാൻ\u202fവെച്ച്\u202fസംരക്ഷിക്കുക. നിങ്ങൾ\u202fപ്ലാൻ\u202fവെച്ചോ?',
 cap_en='Does a new round reduce your percentage? Dilution means that, but you can protect it with a plan. Have you planned?',
 cap_mg='Round vannal percentage kurayum? Dilution artham plan vechu protect cheyyu. Ningal plan cheytho?')

toon('ctx11', 'messy_shares', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മാവൻ', 'C': 'ഷഹീൻ'}, 'കണക്കുകൾ തമ്മിൽ പൊരുത്തമില്ലെങ്കിൽ\nഇൻവെസ്റ്റർ പിന്മാറും!', [('A', 'അമ്മാവേ, ക്യാപ് ടേബിളും കമ്പനിയുടെ രേഖകളും തമ്മിൽ ചെറിയ വ്യത്യാസമുണ്ട്.'), ('B', 'ഫാത്തിമേ, ഇത് വലിയ പ്രശ്നമാണ്. രണ്ട് കാര്യങ്ങൾ ഉടൻ ചെയ്യണം.'), ('A', 'എന്തൊക്കെയാണ് ചെയ്യേണ്ടത്, അമ്മാവേ?'), ('B', '1. രേഖകൾ തമ്മിൽ ഒത്തുനോക്കി പിശകുകൾ തിരുത്തുക.\n2. പുതിയ റൗണ്ടിന് മുമ്പ് രജിസ്റ്റർ അപ്ഡേറ്റ് ചെയ്യുക.')],
 {'title': 'കണക്കുകൾ ശരിയാക്കാൻ', 'rows': [('രേഖകൾ', 'ഒത്തുനോക്കുക'), ('പിശകുകൾ', 'പരിഹരിക്കുക'), ('രജിസ്റ്റർ', 'അപ്ഡേറ്റ് ചെയ്യുക')], 'total': ('ലക്ഷ്യം', 'വ്യക്തത')},
 ['രേഖകൾ തമ്മിൽ ഒത്തുനോക്കി പിശകുകൾ തിരുത്തുക.', 'പുതിയ റൗണ്ടിന് മുമ്പ് രജിസ്റ്റർ അപ്ഡേറ്റ് ചെയ്യുക.'],
 'കണക്കുകൾ കൃത്യമായാൽ,\nഇൻവെസ്റ്റർ സന്തോഷിക്കും!', topics.CTAS['cap'][1], mentor='B', series='ഫാത്തിമയുടെ ഷെയർ കണക്ക്', ep=11, next='അടുത്ത അറിവുകളുമായി വീണ്ടും വരാം.', scene='office', theme='faq',
 cap_ml='ഫാത്തിമയുടെ ഷെയർ കണക്ക്, എപ്പിസോഡ് 11: ക്യാപ് ടേബിളും കമ്പനിയുടെ മറ്റ് രേഖകളും തമ്മിൽ പൊരുത്തമില്ലെങ്കിൽ ഇൻവെസ്റ്റർ പരിശോധനയിൽ വലിയ റെഡ് ഫ്ലാഗ് ആകും. പുതിയ നിക്ഷേപ റൗണ്ടിന് മുമ്പ് കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം.\n\nഈ അറിവ് ഉപകാരപ്പെട്ടോ?\n\nതുടർന്നുള്ള അപ്ഡേറ്റുകൾക്കായി SHARES എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Fatima's Share Math, episode 11: Mismatches between the cap table and company records become a red flag during investor due diligence. Let's see how to fix messy records before a funding round.\n\nDid you find this helpful?\n\nComment SHARES so you don't miss the next episodes.",
 cap_mg="Fatima's Share Math, episode 11: Cap table mismatch anel investor checkil red flag aakum. Pudia round-inu munpu records enthu cheyyanam enn nokkam.\n\nComment SHARES to follow.")

desk('ctk003', 'pre_round', 'A', 'പുതിയ റൗണ്ടിൽ\nഷെയർ കണക്ക് തെറ്റുമോ?', [('W', 'wide', 'സത്യം പറ, പുതിയ റൗണ്ട് വന്നാൽ എന്റെ ശതമാനം പൂർണ്ണമായി പോകുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ക്യാപ് ടേബിളും രേഖയും ഒരേപോലെ അല്ലെങ്കിൽ ഇൻവെസ്റ്റർ മാറും.'), ('W', 'close', 'എന്റെ കൈയ്യിൽ ഒരു എക്സൽ ഷീറ്റ് മാത്രമേയുള്ളൂ, മറ്റ് രേഖകൾ ഒന്നും ഇല്ല.'), ('K', 'panel:docs', 'സതീശൻ ഓരോ അലോട്ട്മെന്റിനും ROC-യിൽ PAS-3 ഫോം അയച്ചു. രേഖകൾ ശരിയായിരുന്നു.'), ('W', 'think:calendar', 'എനിക്ക് ആ ഫോം അയക്കാൻ മറന്നുപോയി, ഇനി ഇത് ശരിയാക്കാൻ സമയമുണ്ടോ?'), ('K', 'panel:tick', 'ഓരോ റൗണ്ടിലും പുതിയ ഷെയർ നൽകുമ്പോൾ ശതമാനം കുറയും. ഇതിന് ഡൈല്യൂഷൻ എന്നു പറയും.'), ('K', 'panel:shield', 'രേഖകൾ ശരിയാക്കി, എല്ലാ അലോട്ട്മെന്റുകളും ഫയൽ ചെയ്താൽ ഇൻവെസ്റ്റർ തടയില്ല.'), ('W', 'gag:papers', 'എന്റെ എക്സൽ ഷീറ്റും പേപ്പറുകളും എല്ലാംകൂടി ഇപ്പോൾ കുഴപ്പത്തിലായി!'), ('K', 'react:laugh', 'സാരമില്ല, ഇനി മുതൽ ഓരോ ഷെയർ ഇഷ്യുവും കൃത്യമായി രേഖപ്പെടുത്തൂ.')],
 'രേഖ ശരിയാണെങ്കിൽ\nമുൻപോട്ടു പോകാം', topics.CTAS['cap'][0], example='സതീശൻ', theme='new', opener='warning',
 cap_ml='പുതിയ റൗണ്ടിന് മുമ്പ് ക്യാപ് ടേബിളും ROC രേഖകളും ഒത്തുപോകണം. ഓരോ ഷെയർ അലോട്ട്മെന്റിനും PAS-3 ഫോം ഫയൽ ചെയ്യണം. നിങ്ങളുടെ ക്യാപ് ടേബിൾ തയ്യാറാണോ?',
 cap_en='Align your cap table with ROC records before a new round. File PAS-3 for every allotment. Is your table ready?',
 cap_mg='പുതിയ റൗണ്ടിന് മുമ്പ് ക്യാപ് ടേബിളും ROC രേഖകളും ഒത്തുപോകണം. ഓരോ ഷെയർ അലോട്ട്മെന്റിനും PAS-3 ഫോം ഫയൽ ചെയ്യണം. നിങ്ങളുടെ ക്യാപ് ടേബിൾ തയ്യാറാണോ?')

desk('ctk004', 'messy_shares', 'A', 'വാക്കുകൊണ്ട് ഷെയർ\nനൽകാൻ പറ്റുമോ?', [('W', 'wide', 'സത്യം പറ, വാക്കാൽ ഷെയർ നൽകിയാൽ ഞാൻ പെട്ടുപോകുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ കമ്പനിയുടെ രേഖകൾ കൃത്യമായിരിക്കണം.'), ('W', 'close', 'ഇടപാടുകൾക്ക് എന്റെ കൈവശം തെളിവില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('K', 'panel:docs', 'ശരത് തന്റെ കമ്പനിയിലെ ഓഹരി ഉടമകളുടെ വിവരങ്ങൾ കൃത്യമാക്കി.'), ('W', 'think:scale', 'ഇൻവെസ്റ്റർ പരിശോധന നടത്തുമ്പോൾ ഇത് വലിയ പ്രശ്നമാകുമോ?'), ('K', 'panel:warning', 'ക്യാപ് ടേബിൾ ഒരേപോലെ ആയിരിക്കണം, ഇല്ലെങ്കിൽ പണിയാകും.'), ('K', 'panel:tick', 'എല്ലാ ഷെയർ ഇഷ്യൂവും ട്രാൻസ്ഫറും ROC രേഖകളിൽ ഉണ്ടാകണം.'), ('W', 'gag:shake', 'എന്റെ കണക്കുകൾ എല്ലാം തെറ്റിയോ, ഇനി ഞാൻ എന്ത് ചെയ്യും?'), ('K', 'react:laugh', 'വിവരങ്ങൾ എല്ലാം പരിശോധിച്ച് കൃത്യമായി സൂക്ഷിക്കുക.')],
 'വാക്കുകൾ പോരാ\nരേഖകൾ വേണം', topics.CTAS['cap'][0], example='ശരത്', theme='new', opener='cross',
 cap_ml='വാക്കുകൊണ്ട് ഷെയർ നൽകുന്നത് വലിയ പ്രശ്നമാണ്. ക്യാപ് ടേബിളും രേഖകളും ഒത്തുപോകണം. നിങ്ങളുടെ രേഖകൾ ശരിയാണോ?',
 cap_en='Verbal promises need formal records. Ensure cap table and filings match. Is your table clean?',
 cap_mg='വാക്കുകൊണ്ട് ഷെയർ നൽകുന്നത് വലിയ പ്രശ്നമാണ്. ക്യാപ് ടേബിളും രേഖകളും ഒത്തുപോകണം. നിങ്ങളുടെ രേഖകൾ ശരിയാണോ?')

