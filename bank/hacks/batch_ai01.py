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


