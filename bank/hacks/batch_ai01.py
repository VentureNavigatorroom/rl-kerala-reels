# hacks: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkt005', 'freelancer', 'A', 'metro', '3 കാര്യം: ക്യാഷ് ബഫർ നിയമം', [('A', 'wide', 'കിരണേ, 1. ക്യാഷ് ഫ്ലോ വാച്ച് ചെയ്യൂ: ജെപിമോർഗൻ ചേസ് ഇൻസ്റ്റിറ്റ്യൂട്ട് 2016 സർവേ: മിഡിയൻ സ്മോൾ ബിസിനസ് 27 ദിവസം ക്യാഷ് ബഫർ മാത്രം.'), ('V', 'V', 'അഞ്ജലീ, 2. ഇൻവോയ്സ് ട്രാക്ക് ചെയ്യൂ: എംഎസ്എംഇഡ് ആക്ട് 2006: 45 ദിവസത്തിനുള്ളിൽ പേയ്മെന്റ്.'), ('A', 'A', '3.ബഫർ വാരിക്കെട്ടൂ: 27 ദിവസം ക്യാഷ് ബഫർ.'), ('V', 'wide', '3 കാര്യം: ക്യാഷ് ബഫർ നിയമം, ബിസിനസ് സേഫ്.')],
 '3 കാര്യം\nക്യാഷ് ബഫർ', topics.CTAS['hacks'][1], theme='tip',
 cap_ml='3 കാര്യം: 1. ക്യാഷ് ഫ്ലോ വാച്ച് ചെയ്യൂ, 2. ഇൻവോയ്സ് ട്രാക്ക് ചെയ്യൂ, 3.ബഫർ വാരിക്കെട്ടൂ. ജെപിമോർഗൻ ചേസ് ഇൻസ്റ്റിറ്റ്യൂട്ട് 2016 സർവേ: മിഡിയൻ സ്മോൾ ബിസിനസ് 27 ദിവസം ക്യാഷ് ബഫർ മാത്രം. നിങ്ങളുടെ ക്യാഷ് ബഫർ എത്ര ദിവസം?',
 cap_en='3 things: 1. Watch cash flow, 2. Track invoices, 3. Build buffer. JPMorgan Chase Institute 2016 survey: median small business holds only 27 days of cash buffer. How many days is your cash buffer?',
 cap_mg='3 things: 1. Watch cash flow, 2. Track invoices, 3. Build buffer. JPMorgan Chase Institute 2016 survey: median small business holds only 27 days of cash buffer. How many days is your cash buffer?')

desk('hkk002', 'women_founder', 'A', 'എൻക്വയറിക്ക് വൈകിയാൽ\nബിസിനസ് പൂട്ടേണ്ടി വരുമോ?', [('W', 'wide', 'സത്യം പറ, കസ്റ്റമർ എൻക്വയറി വൈകിയാൽ ഞാൻ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകണമെന്ന് ഒരു പഠനം.'), ('W', 'close', 'അതൊരു മണിക്കൂറോ? അത്ര പെട്ടെന്ന് എങ്ങനെ സാധിക്കും?'), ('K', 'panel:phone', 'ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ നടത്തിയ പഠനത്തിലാണ് ഇക്കാര്യം ഉള്ളത്.'), ('K', 'panel:growth', 'അശ്വതി എൻക്വയറി വന്ന ഉടൻ തന്നെ മറുപടി നൽകി ലീഡ് ഉറപ്പിച്ചു.'), ('W', 'think:clock', 'ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകിയാൽ ഇത്രയും മാറ്റമോ?'), ('K', 'panel:tick', 'വൈകുന്നവരെക്കാൾ ഏഴിരട്ടി സാധ്യതയാണ് ലഭിക്കുന്നത്.'), ('K', 'panel:search', 'ഒരു ദിവസം കഴിഞ്ഞാണ് റിപ്ലൈ എങ്കിൽ അറുപതിൽ അധികം മടങ്ങ് കുറവ്.'), ('W', 'gag:papers', 'അയ്യോ, ഇനി ഒരു എൻക്വയറിയും വൈകിക്കാൻ പാടില്ലല്ലോ!'), ('K', 'react:laugh', 'വേഗത്തിൽ മറുപടി നൽകിയാൽ കസ്റ്റമർ സന്തോഷത്തോടെ നിൽക്കും.'), ('W', 'close', 'ശരി, ഇനി മുതൽ സമയത്തിന് റിപ്ലൈ നൽകാം.')],
 'വേഗത്തിലുള്ള മറുപടി\nവലിയ മാറ്റം നൽകും', topics.CTAS['hacks'][0], example='അശ്വതി', theme='faq', opener='phone',
 cap_ml='കസ്റ്റമർ എൻക്വയറികൾക്ക് വേഗത്തിൽ മറുപടി നൽകുന്നത് ബിസിനസിന് എത്രത്തോളം ഗുണം ചെയ്യും എന്ന് നോക്കാം. ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം ഇത് വ്യക്തമാക്കുന്നു.\n\nനിങ്ങളുടെ ബിസിനസിൽ വേഗത്തിലുള്ള മറുപടി നൽകാൻ എന്തൊക്കെ ചെയ്യാറുണ്ട്?',
 cap_en='How fast responses to customer enquiries impact business growth based on Harvard Business Review study findings.',
 cap_mg='HBR study on response times.')

desk('hkk003', 'women_founder', 'A', 'കസ്റ്റമർ പോയാൽ\nബിസിനസ് പൂട്ടുമോ?', [('W', 'wide', 'സത്യം പറ, പഴയ കസ്റ്റമേഴ്സിനെ നിലനിർത്തിയില്ലെങ്കിൽ ഞാൻ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ചെറിയ ശതമാനം കൂട്ടിയാൽ വലിയ ലാഭം നേടാം.'), ('W', 'close', 'ചെറിയ ശതമാനമോ? അതുകൊണ്ട് എങ്ങനെ ലാഭം കൂടും?'), ('K', 'panel:shield', 'ബെയ്ൻ ആൻഡ് കമ്പനി നടത്തിയ റിസർച്ച് പ്രകാരമുള്ള കണക്കാണിത്.'), ('K', 'panel:growth', 'വീണ തന്റെ കടയിലെ സ്ഥിരം കസ്റ്റമേഴ്സിനെ കൃത്യമായി നിലനിർത്തി.'), ('W', 'think:scale', 'അഞ്ച് ശതമാനം കൂട്ടിയാൽ ബിസിനസിൽ എന്താണ് സംഭവിക്കുക?'), ('K', 'panel:tick', 'കസ്റ്റമർ റിട്ടൻഷൻ അഞ്ച് ശതമാനം കൂട്ടിയാൽ ലാഭം ഇരുപത്തിയഞ്ച് ശതമാനമാകും.'), ('K', 'panel:growth', 'ചിലപ്പോൾ ഇത് തൊണ്ണൂറ്റിഅഞ്ച് ശതമാനം വരെ ഉയരാമെന്നും പഠനം പറയുന്നു.'), ('W', 'gag:papers', 'ഇത്രയും വലിയ ലാഭമോ, ഇത് ഞാൻ അറിഞ്ഞിരുന്നില്ല!'), ('K', 'react:laugh', 'പുതിയ ആളുകളെ പിടിക്കുന്നതിനേക്കാൾ എളുപ്പം പഴയവരെ നിലനിർത്തുന്നതാണ്.'), ('W', 'close', 'ശരി, ഇനി പഴയ കസ്റ്റമേഴ്സിനെ നന്നായി നോക്കാം.')],
 'റിട്ടൻഷൻ കൂട്ടുക\nലാഭം ഉയർത്തുക', topics.CTAS['hacks'][1], example='വീണ', theme='faq', opener='shop',
 cap_ml='പഴയ കസ്റ്റമേഴ്സിനെ നിലനിർത്തുന്നത് ബിസിനസിന്റെ ലാഭം എങ്ങനെ വർദ്ധിപ്പിക്കും എന്ന് നോക്കാം. ബെയ്ൻ ആൻഡ് കമ്പനി റിസർച്ച് ഇക്കാര്യം വ്യക്തമാക്കുന്നു.\n\nനിങ്ങളുടെ ബിസിനസിൽ കസ്റ്റമർ റിട്ടൻഷനായി എന്താണ് ചെയ്യാറുള്ളത്?',
 cap_en='How increasing customer retention boosts business profits based on Bain and Company research findings.',
 cap_mg='Bain & Company research on retention.')

