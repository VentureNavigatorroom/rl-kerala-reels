# acc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd145', 'new_company_acc', 'A', 'metro', 'പുതിയ നിയമം:\nഇൻകം ടാക്സ് ആക്ട്\n2025', [('A', 'wide', 'കിരണേ, ഈ വർഷത്തെ ITR പഴയ നിയമം വെച്ചാണോ ഫയൽ ചെയ്യേണ്ടത്?'), ('V', 'V', 'അഞ്ജലീ, അല്ല, 2026 ഏപ്രിൽ ഒന്ന് മുതൽ ഇൻകം ടാക്സ് ആക്ട് 2025 ആണ് നിലവിൽ വന്നത്.'), ('A', 'A', 'സെക്ഷൻ നമ്പറുകളിലും ടാക്സ് ഇയർ എന്ന രീതിയിലും വലിയ മാറ്റങ്ങൾ ഉണ്ട്.'), ('V', 'wide', 'പുതിയ നിയമം അനുസരിച്ച് വേണം ഇനി അക്കൗണ്ടുകൾ നോക്കാൻ.')],
 'പുതിയ ടാക്സ് നിയമം\nഅറിഞ്ഞു തുടങ്ങാം', topics.CTAS['acc'][0], theme='new',
 cap_ml='ആദായനികുതി നിയമത്തിൽ വലിയ മാറ്റങ്ങൾ വന്നിരിക്കുന്നു. 1961-ലെ നിയമത്തിന് പകരം ഇൻകം ടാക്സ് ആക്ട് 2025 ആണ് ഇപ്പോൾ പ്രാബല്യത്തിലുള്ളത്. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='Major changes have arrived in Income Tax laws. The Income-tax Act, 2025 has replaced the old 1961 Act starting April 2026. Do you have any doubts regarding this change?',
 cap_mg='Income tax niyamanthil valiya mattangal vannirikkunnu. Puthiya Income-tax Act 2025 anusarichulla mattangal ningal arinjirunno? ITR ennu comment cheyyoo.')

duo('acd146', 'small_trader_acc', 'A', 'beach', 'GSTR-3B എഡിറ്റ്\nചെയ്യാൻ പറ്റുന്നില്ലേ?', [('A', 'wide', 'നിഖിലേ, എന്റെ GSTR-3B-ൽ സെയിൽസ് കണക്കുകൾ മാറ്റാൻ നോക്കിയിട്ട് പറ്റുന്നില്ല.'), ('V', 'V', 'ദിവ്യേ, ജൂലൈ 2025 മുതൽ GSTR-1-ലെ കണക്കുകൾ 3B-ൽ ലോക്ക് ആയി വരും.'), ('A', 'A', 'എന്തെങ്കിലും മാറ്റം ഉണ്ടെങ്കിൽ GSTR-1A വഴി ഫയൽ ചെയ്ത് ശരിയാക്കാം.'), ('V', 'wide', '3B ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് ഇത് ശ്രദ്ധിച്ചാൽ പിഴ ഒഴിവാക്കാം.')],
 '3B ലോക്ക് ആണ്\n1A വഴി മാറ്റാം', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ജി.എസ്.ടി പോർട്ടലിൽ 3B ഫയലിംഗ് രീതിയിൽ മാറ്റം വന്നിട്ടുണ്ട്. GSTR-1-ൽ നൽകുന്ന വിവരങ്ങൾ ഇപ്പോൾ 3B-ൽ ലോക്ക് ആയിരിക്കും. തെറ്റുകൾ തിരുത്താൻ GSTR-1A ഉപയോഗിക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കാൻ ഷെയർ ചെയ്യൂ.',
 cap_en='GST portal now locks sales figures in GSTR-3B based on your GSTR-1 filing. Use GSTR-1A to make any necessary corrections before filing 3B. Share this to help other business owners.',
 cap_mg='GSTR-3B file cheyyumpol sales figures ippo lock aayirikkum. GSTR-1A upayogichu mathrame mattangal varuthan kazhiyoo. Share cheyyan marakkalle.')

toon('acx22', 'small_trader_acc', 'B', {'A': 'സനൽ', 'B': 'അമ്മൂമ്മ', 'C': 'മീര'}, 'എല്ലാ രേഖകളും\nഅക്കൗണ്ടിൽ\nസൂക്ഷിക്കണം', [('A', 'മീരേ, ചെറിയ ഇടപാടുകൾ ഒക്കെ അല്ലേ, ഇതൊക്കെ അക്കൗണ്ടിൽ എഴുതേണ്ടി വരുമോ?'), ('C', 'സനലേ, ബിസിനസിലെ ഓരോ വരവും ചെലവും കൃത്യമായി അക്കൗണ്ടിൽ എത്തണം.'), ('A', 'ചെറിയ തുകയല്ലേ, അതൊക്കെ വിട്ടുകളഞ്ഞാൽ എന്തെങ്കിലും പ്രശ്നം വരുമോ?'), ('C', 'അമ്മൂമ്മ പറഞ്ഞതുപോലെ എല്ലാ രേഖകളും കണക്കുപുസ്തകത്തിൽ ഉണ്ടായിരിക്കണം.')],
 {'title': 'അക്കൗണ്ട് സൂക്ഷിക്കൽ', 'rows': [('ഓരോ വരവും', 'കണക്കിൽ വേണം'), ('ചെലവുകൾ', 'രേഖപ്പെടുത്തുക'), ('ശ്രദ്ധ', 'കൃത്യത പാലിക്കുക')], 'total': ('രേഖകൾ', 'സൂക്ഷിക്കുക')},
 ['ഓരോ രേഖയും അക്കൗണ്ടിൽ എത്തിക്കുക.', 'വരവും ചെലവും കൃത്യമായി രേഖപ്പെടുത്തുക.'],
 'എല്ലാ വരവും ചെലവും കൃത്യമായി\nരേഖപ്പെടുത്തുക. കണക്കുപുസ്തകം\nസൂക്ഷിക്കുന്നത് ശീലമാക്കുക.', topics.CTAS['acc'][1], mentor='B', series='സനലിന്റെ കണക്കുപുസ്തകം', ep=22, next='അടുത്ത എപ്പിസോഡിൽ പുതിയ വിഷയവുമായി കാണാം.', scene='office', theme='faq',
 cap_ml='സനലിന്റെ കണക്കുപുസ്തകം, എപ്പിസോഡ് 22: ബിസിനസിലെ എല്ലാ വരവും ചെലവും കൃത്യമായി അക്കൗണ്ടിൽ സൂക്ഷിക്കേണ്ടതുണ്ട്. ഇത് സംബന്ധിച്ച് പലർക്കും സംശയങ്ങൾ ഉണ്ടാകാറുണ്ട്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. ACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ. തുടർന്നും ഇതുപോലെയുള്ള അറിവുകൾക്കായി ഫോളോ ചെയ്യൂ.',
 cap_en='Sanalinte Kanakkupusthakam, episode 22: Every receipt and expense must be properly recorded in the accounts. What are your doubts regarding this? Comment below and we will make a reel for good questions. Comment ACCOUNTS. Follow for more useful updates.',
 cap_mg='Sanalinte Kanakkupusthakam, episode 22: Ellaa varavum chelavum krishtamaayi accountsil sookshikkanam. Ningalkku ithil enthu samshayamund? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum. ACCOUNTS ennu comment cheyyu. Thudarnnum arinjarikkan follow cheyyu.')

