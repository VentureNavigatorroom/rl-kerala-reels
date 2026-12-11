# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd012', 'freelancer', 'B', 'rooftop', 'കൈയിൽ പണമില്ലാതെ ബിസിനസ് നടക്കുമോ?', [('A', 'wide', 'ശ്യാമേ, പെട്ടെന്ന് പണം തീരുന്നതാണ് പലരുടെയും അവസ്ഥ'), ('V', 'V', 'ആര്യേ, ചെറുകിട സ്ഥാപനങ്ങൾക്ക് എത്ര ദിവസത്തെ പണമുണ്ട്?'), ('A', 'A', 'ജെപി മോർഗൻ ഇൻസ്റ്റിറ്റ്യൂട്ട് പഠനം ആശങ്കപ്പെടുത്തുന്നതാണ്'), ('V', 'wide', 'ഇരുപത്തിയേഴ് ദിവസത്തെ ക്യാഷ് ബഫർ മാത്രമേയുള്ളൂ')],
 'കണക്കുകൾ സൂക്ഷിക്കൂ\nകൈയിൽ കരുതൽ പണം വേണം', topics.CTAS['hacks'][0], theme='new',
 cap_ml='ജെപി മോർഗൻ ഇൻസ്റ്റിറ്റ്യൂട്ട് പഠനം പറയുന്നത് ചെറിയ ബിസിനസുകൾക്ക് ചുരുങ്ങിയ ദിവസത്തെ ക്യാഷ് ബഫർ മാത്രമേയുള്ളൂ എന്നാണ്. നിങ്ങളുടെ പണത്തിന്റെ കണക്കുകൾ എങ്ങനെയുണ്ട്?',
 cap_en='JPMorgan Chase Institute study shows small businesses hold very limited cash buffers. How do you track your business cash flow?',
 cap_mg='JPMorgan Chase Institute study പ്രകാരം small businesses ന് limited cash buffer മാത്രമേ ഉള്ളൂ. താങ്കൾ cash flow എങ്ങനെയാണ് track ചെയ്യുന്നത്?')

duo('hkd014', 'returnee', 'A', 'metro', 'പണം തരാൻ വൈകിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'കിരണേ, സപ്ലയർമാർക്ക് പണം വൈകുന്നത് പതിവാണ്'), ('V', 'V', 'അഞ്ജലീ, നിയമപ്രകാരം എത്ര ദിവസത്തിനുള്ളിൽ കിട്ടണം?'), ('A', 'A', 'എം എസ് എം ഇ നിയമപ്രകാരം കൃത്യസമയത്ത് നൽകണം'), ('V', 'wide', 'രേഖാമൂലം വ്യവസ്ഥകൾ ഉണ്ടാക്കുക')],
 'നിയമം അറിയൂ\nപണം കൃത്യം വാങ്ങൂ', topics.CTAS['hacks'][0], theme='new',
 cap_ml='എം എസ് എം ഇ നിയമപ്രകാരം രജിസ്റ്റർ ചെയ്ത സ്ഥാപനങ്ങൾക്ക് കൃത്യസമയത്ത് പണം നൽകേണ്ടതുണ്ട്. വൈകിയാൽ പലിശ സഹിതം അവകാശപ്പെടാം. നിങ്ങളുടെ കരാറുകൾ വ്യക്തമാണോ?',
 cap_en='Under MSME laws, registered suppliers have clear rights regarding timely payments. Do you have written payment terms in your agreements?',
 cap_mg='MSME act പ്രകാരം registered suppliers ന് timely payment കിട്ടാൻ അവകാശമുണ്ട്. താങ്കളുടെ agreements ൽ payment terms എഴുതി വെച്ചിട്ടുണ്ടോ?')

duo('hkt016', 'proprietor', 'A', 'office', 'ബിസിനസ് തുടങ്ങുകയാണോ ഈ നിയമം ഓർക്കുക', [('A', 'wide', 'രാഹുലേ, എൻക്വയറി വരുമ്പോൾ സമയം കളയരുത്'), ('V', 'V', 'നേഹ, ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകുക'), ('A', 'A', 'ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം ഇത് സാക്ഷ്യപ്പെടുത്തുന്നു'), ('V', 'wide', 'ഈ ശീലം ബിസിനസ് വളർത്താൻ സഹായിക്കും')],
 'ഇത് സുഹൃത്തിന് അയക്കൂ\nതുടക്കത്തിൽ ഇത് ഉപകരിക്കും', topics.CTAS['hacks'][0], theme='tip',
 cap_ml='ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം പിൻബലിക്കുന്ന ഈ പ്രധാന ശീലം പുതിയ സംരംഭകർക്ക് ഏറെ ഗുണം ചെയ്യും. ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='A proven habit backed by research helps early-stage founders succeed. Send this to a friend starting a business.',
 cap_mg='Harvard Business Review backed ആയ ഈ habit പുതിയ founders ന് ഉപകരിക്കും. Business തുടങ്ങുന്ന ഒരു friend ന് ഇത് send ചെയ്യൂ.')

