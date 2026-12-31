# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd274', 'nil_filer', 'B', 'home', 'പുതിയ ഇൻകം ടാക്സ് ആക്ട് അനുസരിച്ച്\nഎന്തൊക്കെ?', [('A', 'wide', 'അരുണേ, പുതിയ ഇൻകം ടാക്സ് നിയമം പ്രാബല്യത്തിൽ വന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇനി ടാക്സ് ഇയർ എന്നാണ് കണക്കാക്കുന്നത്.'), ('A', 'A', 'സെക്ഷൻ നമ്പറുകളിലും മാറ്റങ്ങൾ വന്നിട്ടുണ്ട്.'), ('V', 'wide', 'പുതിയ നിയമപ്രകാരം കാര്യങ്ങൾ മനസ്സിലാക്കുക.')],
 'പുതിയ നിയമങ്ങൾ,\nകൃത്യമായി അറിയുക', topics.CTAS['acc'][0], theme='faq',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് നിയമത്തിലെ പ്രധാന മാറ്റങ്ങൾ എന്തൊക്കെയാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Understand the new Income-tax Act changes and Tax Year updates.',
 cap_mg='puthiya income tax niyamangal ariyan comment cheyyoo.')

duo('acd275', 'small_trader_acc', 'B', 'hospital', 'എല്ലാ ബില്ലുകളും അക്കൗണ്ടിൽ\nസൂക്ഷിക്കേണ്ടത് എന്തുകൊണ്ട്?', [('A', 'wide', 'ജോസഫേ, കടയിലെ ചെറിയ ചെലവുകളുടെ ബില്ലുകൾ കളയാറുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഓരോ രസീതും അക്കൗണ്ടിൽ കൃത്യമായി ചേർക്കണം.'), ('A', 'A', 'ഇല്ലെങ്കിൽ കണക്കുകളിൽ വലിയ വ്യത്യാസങ്ങൾ വരാം.'), ('V', 'wide', 'കൃത്യമായ സൂക്ഷ്മത ബിസിനസിന് അത്യാവശ്യമാണ്.')],
 'കണക്കുകൾ സൂക്ഷിക്കാൻ,\nബില്ലുകൾ സൂക്ഷിക്കൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ബിസിനസ് അക്കൗണ്ടുകളിൽ ബില്ലുകൾ സൂക്ഷിക്കേണ്ടതിന്റെ പ്രാധാന്യം എന്താണ്?',
 cap_en='Keep every receipt in your books for clean accounts.',
 cap_mg='Billukal accounts-il suthamaayi sookshikkuka.')

duo('acd276', 'small_trader_acc', 'A', 'beach', 'ബിസിനസ് അക്കൗണ്ട് ശരിയാക്കാൻ ഒരു വഴി', [('A', 'wide', 'നിഖിലേ, ജി.എസ്.ടി നിരക്കുകളിൽ മാറ്റങ്ങൾ വന്നിട്ടുണ്ട്.'), ('V', 'V', 'ദിവ്യേ, പുതിയ നിരക്കുകൾ അനുസരിച്ച് ബില്ലുകൾ നൽകുക.'), ('A', 'A', 'പഴയ രീതികൾ മാറ്റി പുതിയ ക്രമങ്ങൾ പാലിക്കുക.'), ('V', 'wide', 'ഇത് നിയമപരമായ പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.')],
 'ബിസിനസ് സുരക്ഷിതമാക്കാൻ, ഈ\nവീഡിയോ കൂട്ടുകാർക്ക് അയച്ചു\nകൊടുക്കൂ', topics.CTAS['acc'][1], theme='new',
 cap_ml='പുതിയ ജി.എസ്.ടി നിരക്കുകളും അക്കൗണ്ട് കാര്യങ്ങളും അറിയാൻ ഈ റീൽ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this reel with your business friends to help them stay updated.',
 cap_mg='Share this reel to your friend starting a shop.')
