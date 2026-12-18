# esop: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd144', 'investor_pool', 'A', 'rooftop', 'നിക്ഷേപകർ കാണുന്നത്\nകാപ്പ് ടേബിൾ.\nനിങ്ങളുടെ ESOP പൂൾ?', [('A', 'wide', 'ശ്യാമേ, ESOP പൂൾ ഉണ്ടാക്കിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ആര്യേ, നിങ്ങളുടെ ശതമാനം കുറയുന്നു.'), ('A', 'A', 'കാപ്പ് ടേബിളിൽ ഇത് വ്യക്തമായി കാണും.'), ('V', 'wide', 'നിക്ഷേപകർ ഇത് ടെസ്റ്റ് ചെയ്യും.')],
 'കാപ്പ് ടേബിൾ\nക്ലിയർ ആക്കൂ', topics.CTAS['esop'][1], theme='new',
 cap_ml='ESOP പൂൾ ഉണ്ടാക്കുന്നത് ഫൗണ്ടറുടെ ശതമാനം കുറയ്ക്കുന്നു. ഇത് കാപ്പ് ടേബിളിൽ വ്യക്തമായി കാണും. നിക്ഷേപകർ ഇത് പരിശോധിക്കും. നിങ്ങളുടെ കാപ്പ് ടേബിൾ ക്ലിയറാണോ?',
 cap_en="Creating an ESOP pool reduces the founder's percentage. This is clearly visible in the cap table. Investors will check this. Is your cap table clear?",
 cap_mg='ESOP pool undaakkuthu founder percentage kuraykkum. This is visible in cap table. Investors will check. Is your cap table clear?')

duo('esd145', 'founder_esop', 'A', 'home', 'DPIIT സ്റ്റാർട്ടപ്പ്.\nപ്രൊമോട്ടർക്ക് ESOP.\n10 വർഷം മാത്രം.', [('A', 'wide', 'അരുണേ, ഞാൻ പ്രൊമോട്ടർ. എനിക്ക് ESOP കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, സാധാരണക്കാർക്ക് 10% കൂടുതലുള്ളവർക്ക് ഇല്ല.'), ('A', 'A', 'DPIIT സ്റ്റാർട്ടപ്പിൽ 10 വർഷം വരെ സാധ്യം.'), ('V', 'wide', 'ക്യാലൻഡർ മാർക്ക് ചെയ്യൂ.')],
 'ഡിഡിഐഐടി\nസർട്ടിഫിക്കറ്റ് വേണം', topics.CTAS['esop'][0], theme='crm',
 cap_ml='സാധാരണ പ്രൊമോട്ടർമാർക്ക് 10% കൂടുതൽ ഷെയർ ഉള്ളവർക്ക് ESOP ലഭിക്കില്ല. എന്നാൽ DPIIT സ്റ്റാർട്ടപ്പിൽ 10 വർഷം വരെ സാധ്യമാണ്. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പ് DPIIT റെക്കഗ്നൈസഡാണോ?',
 cap_en='Normally, promoters holding over 10% cannot get ESOPs. However, DPIIT startups can grant them for up to 10 years. Is your startup DPIIT recognized?',
 cap_mg="Normally promoters with >10% shares can't get ESOP. But DPIIT startups can for 10 years. Is your startup DPIIT recognized?")

duo('esd146', 'key_hire', 'A', 'library', 'കമ്പനി ബോർഡ്\nതീരുമാനിച്ചു.\nപോരേ? പാസാക്കിയില്ല.', [('A', 'wide', 'അനൂപേ, ബോർഡ് മീറ്റിംഗിൽ ESOP പാസാക്കി. പോരേ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല. ഷെയർഹോൾഡർ അപ്പ്രൂവൽ വേണം.'), ('A', 'A', 'സ്പെഷ്യൽ റെസോല്\u200dയൂഷൻ വഴി അനുമതി വേണം.'), ('V', 'wide', 'മനസ്സിൽ ഉള്ളത് മതിയല്ല. എഴുതി വാങ്ങണം.')],
 'ഷെയർഹോൾഡർ\nഅനുമതി വേണം', topics.CTAS['esop'][0], theme='faq',
 cap_ml='ബോർഡ് തീരുമാനം മാത്രം മതിയല്ല ESOP ന്. ഷെയർഹോൾഡർമാരുടെ സ്പെഷ്യൽ റെസോല്\u200dയൂഷൻ വഴി അനുമതി വേണം. നിങ്ങളുടെ ESOP ഷെയർഹോൾഡർ അനുമതി കിട്ടിയോ?',
 cap_en='Board decision alone is not enough for ESOP. You need shareholder approval via special resolution. Did your ESOP get shareholder approval?',
 cap_mg='Board decision alone is not enough for ESOP. Need shareholder approval via special resolution. Did your ESOP get shareholder approval?')
