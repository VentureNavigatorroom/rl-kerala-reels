# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd305', 'career_switch', 'B', 'office', 'ജോലി വിട്ട് പുതിയ ഐഡിയയിലേക്ക്\nചാടണോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യം മുഴുവൻ സമയവും ഇറങ്ങി പുറപ്പെടരുത്.'), ('V', 'V', 'നേഹ, പിന്നെ എങ്ങനെയാണ് ഇത് പരിശോധിക്കേണ്ടത്?'), ('A', 'A', 'ജോലിക്ക് ഒപ്പം ഒരു സൈഡ് പ്രൊജക്റ്റ് ആയി ചെയ്യൂ.'), ('V', 'wide', 'യഥാർത്ഥ ഓർഡറുകൾ വരുന്നുണ്ടോ എന്ന് ആദ്യം നോക്കൂ.')],
 'ജോലി നഷ്ടപ്പെടുത്താതെ\nഐഡിയ ടെസ്റ്റ് ചെയ്യൂ', topics.CTAS['idea'][0], theme='faq',
 cap_ml='ജോലി ഉപേക്ഷിക്കുന്നതിന് മുൻപ് ഐഡിയ ടെസ്റ്റ് ചെയ്യുക. സൈഡ് പ്രൊജക്റ്റ് ആയി ഇത് എങ്ങനെ ചെയ്യാമെന്ന് കാണൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Test your idea before leaving your job. See how to do it as a side project. What is your doubt about this? Comment below and we will make a reel for good questions.',
 cap_mg='Joli upekshikkunathin munp idea test cheyyuka. Side project ayi ith engane cheyyamenn kanu. Ningalkkil ithil enth samshayamanu? Comment cheyyu.')

duo('ivd308', 'build_first', 'A', 'rooftop', 'ആദ്യം പ്രോഡക്റ്റ് ഉണ്ടാക്കിയാൽ\nഎന്ത്?', [('A', 'wide', 'ശ്യാമേ, ആളുകൾക്ക് ആവശ്യമില്ലാത്ത പ്രോഡക്റ്റ് നിർമ്മിക്കുന്നത് അപകടമാണ്.'), ('V', 'V', 'ആര്യേ, പിന്നെ എന്താണ് ആദ്യം ചെയ്യേണ്ടത്?'), ('A', 'A', 'സോഷ്യൽ മീഡിയയിൽ യഥാർത്ഥ കസ്റ്റമർ ഡിമാൻഡ് ടെസ്റ്റ് ചെയ്യൂ.'), ('V', 'wide', 'ലൈക്കുകൾ അല്ല, യഥാർത്ഥ ഓർഡറുകളാണ് പ്രധാനം.')],
 'ഡിമാൻഡ് ഉറപ്പാക്കൂ\nപിന്നെ പ്രോഡക്റ്റ് പണിയൂ', topics.CTAS['idea'][1], theme='faq',
 cap_ml='പ്രോഡക്റ്റ് ആദ്യം ഉണ്ടാക്കിയാൽ എന്ത് സംഭവിക്കും? ഡിമാൻഡ് എങ്ങനെ ടെസ്റ്റ് ചെയ്യാം എന്ന് അറിയൂ. IDEA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What happens if you build the product first? Know how to test demand. Comment IDEA.',
 cap_mg='Product adhyam undakkiyal enth sambhavikkum? Demand engane test cheyyam enn ariyu. Comment IDEA.')

duo('ivd310', 'career_switch', 'B', 'classroom', 'ഒരു നിഷ് മാത്രം പോരെങ്കിൽ?', [('A', 'wide', 'ആദർശേ, പലതരം ഉൽപ്പന്നങ്ങൾ ഒന്നിച്ച് വിൽക്കാൻ നോക്കാറുണ്ട്.'), ('V', 'V', 'നിമ്മീ, എല്ലാ വിഭാഗത്തിലും ഒരേപോലെ വിജയിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ആദ്യം ഒരു നിഷിൽ മാത്രം ശ്രദ്ധ കേന്ദ്രീകരിക്കൂ.'), ('V', 'wide', 'ബിസിനസ് വളരുമ്പോൾ അടുത്ത വിഭാഗത്തിലേക്ക് കടക്കൂ.')],
 'ഒരു നിഷ്\nതുടക്കത്തിൽ മതിയാകും', topics.CTAS['idea'][1], theme='crm',
 cap_ml='തുടക്കത്തിൽ ഒരു നിഷ് മാത്രം തിരഞ്ഞെടുക്കേണ്ടത് কেন? ബിസിനസ് വളർത്താൻ ഇത് എങ്ങനെ സഹായിക്കും? IDEA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Why choose only one niche at first? How does it help grow a business? Comment IDEA.',
 cap_mg='Thudakkathil oru niche mathram theranjedukkedathu enthu? Business valarthan ith engane sahayikkum? Comment IDEA.')
