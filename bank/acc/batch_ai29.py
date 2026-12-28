# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd138', 'small_trader_acc', 'B', 'library', 'കടയിൽ നിൽക്കുന്ന\nഎല്ലാ ബില്ലുകളും\nകണക്കിൽ വരുമോ?', [('A', 'wide', 'അനൂപേ, ചെറിയ കടകളിൽ പലപ്പോഴും രേഖകൾ സൂക്ഷിക്കാൻ മടികാണിക്കാറുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാ ചെറിയ വരവുകളും ചെലവുകളും ബുക്കിൽ എഴുതി വെക്കണം.'), ('A', 'A', 'കൈവശമുള്ള ഓരോ രസീതും അക്കൗണ്ടിൽ ഉൾപ്പെടുത്തേണ്ടത് അത്യാവശ്യമാണ്.'), ('V', 'wide', 'കൃത്യമായ സൂക്ഷ്മതയാണ് മികച്ച അക്കൗണ്ടിംഗിന്റെ അടിത്തറ.')],
 'ഓരോ രസീതും\nകണക്കിൽ പെടണം', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കടയിലെ ചെറിയ ബില്ലുകൾ പോലും അക്കൗണ്ടിൽ സൂക്ഷിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം.',
 cap_en="Let's see how even small bills in the shop need to be kept in accounts.",
 cap_mg='Kadayile cheriya billukal polum accountil sookshikkendathu enganeyennu nokkaam.')

duo('acd140', 'new_company_acc', 'B', 'rooftop', 'പുതിയ നിയമപ്രകാരം\nടാക്സ് വർഷം\nമാറിയത് അറിഞ്ഞോ?', [('A', 'wide', 'ശ്യാമേ, പുതിയ ഇൻകം ടാക്സ് നിയമങ്ങൾ വന്നതോടുകൂടി പല കാര്യങ്ങളും മാറി.'), ('V', 'V', 'ആര്യേ, ഇനി മുതൽ നികുതി കണക്കാക്കുന്ന രീതിയിലും മാറ്റങ്ങളുണ്ട്.'), ('A', 'A', 'പുതിയ നിയമപ്രകാരമുള്ള സെക്ഷനുകൾ അറിഞ്ഞിരിക്കേണ്ടത് ആവശ്യമാണ്.'), ('V', 'wide', 'കാലത്തിനൊത്ത മാറ്റങ്ങൾ അക്കൗണ്ടിൽ വരുത്തുക.')],
 'പുതിയ നിയമങ്ങൾ\nമനസ്സിലാക്കുക', topics.CTAS['acc'][0], theme='new',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് നിയമങ്ങളും ടാക്സ് വർഷവും അറിയാൻ ഇത് കാണൂ.',
 cap_en='Watch this to know the new income tax laws and tax year.',
 cap_mg='Puthiya income tax niyamangalum tax varshavum ariyaan ithu kaanu.')

duo('acd141', 'freelancer_itr', 'A', 'library', 'ഫ്രീലാൻസർമാർ\nശ്രദ്ധിക്കുക,\nഐ.ടി.ആർ വൈകിയാൽ?', [('A', 'wide', 'അനൂപേ, വരുമാനം കുറവാണെങ്കിലും ഐ.ടി.ആർ കൃത്യസമയത്ത് നൽകേണ്ടതുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, വൈകിയാൽ വലിയ തുക പിഴയായി നൽകേണ്ടി വരും.'), ('A', 'A', 'വരുമാനത്തിന്റെ അളവ് അനുസരിച്ച് ലേറ്റ് ഫീ വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'സമയത്തിന് മുൻപ് ഫയൽ ചെയ്ത് പിഴകൾ ഒഴിവാക്കുക.')],
 'വൈകിയുള്ള ഫയലിംഗ്\nപോക്കറ്റ് ചോർത്തും', topics.CTAS['acc'][0], theme='faq',
 cap_ml='ഐ.ടി.ആർ ഫയൽ ചെയ്യാൻ വൈകിയാൽ വരുന്ന പിഴകളെക്കുറിച്ച് അറിയൂ.',
 cap_en='Know about the penalties for delaying ITR filing.',
 cap_mg='ITR file cheyyan vaikiyal varunna pizhakaleppatchi ariyoo.')

duo('acd142', 'small_trader_acc', 'B', 'metro', 'GSTR-1-ൽ തെറ്റ്\nവന്നാൽ 3B\nഫയൽ ചെയ്യുമ്പോൾ?', [('A', 'wide', 'കിരണേ, സെയിൽസ് വിവരങ്ങൾ നൽകുന്നതിൽ ചെറിയൊരു തെറ്റ് പറ്റി.'), ('V', 'V', 'അഞ്ജലീ, നേരെ 3B ഫയൽ ചെയ്യാൻ തുടങ്ങിയാൽ പ്രശ്നമാകുമോ?'), ('A', 'A', 'ആദ്യം GSTR-1A വഴി ആ തെറ്റ് തിരുത്തേണ്ടതുണ്ട്.'), ('V', 'wide', 'പോർട്ടൽ ലോക്ക് ആകുന്നത് തടയാൻ ഈ മുൻകരുതൽ സഹായിക്കും.')],
 'തെറ്റുകൾ തിരുത്തിയ ശേഷം\nമാത്രം മുന്നോട്ട് പോവുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='GSTR-1 ലെ തെറ്റുകൾ എങ്ങനെ തിരുത്തണമെന്ന് അറിയാൻ ഇത് ഉപകാരപ്പെടും.',
 cap_en='This will be useful to know how to correct errors in GSTR-1.',
 cap_mg='GSTR-1 le thettukal engane thiruthenamenntu ariyaan ithu upakarappadum.')

duo('acd143', 'nil_filer', 'B', 'home', 'മൂന്ന് വർഷമായി\nറിട്ടേൺ ഇല്ലെങ്കിൽ\nപോർട്ടൽ ബ്ലോക്ക്?', [('A', 'wide', 'അരുണേ, തുടർച്ചയായി റിട്ടേൺ സമർപ്പിക്കാത്തവർക്ക് വലിയ തിരിച്ചടിയാണ്.'), ('V', 'V', 'സ്നേഹേ, നിശ്ചിത കാലയളവ് കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യപ്പെടാം.'), ('A', 'A', 'പെൻഡിങ് ആയ കണക്കുകൾ തീർക്കാൻ വൈകരുത്.'), ('V', 'wide', 'കൃത്യമായ ഫയലിംഗ് വഴി അക്കൗണ്ടുകൾ സുരക്ഷിതമാക്കുക.')],
 'കണക്കുകൾ കൃത്യമാക്കൂ,\nപോർട്ടൽ സേഫാക്കൂ', topics.CTAS['acc'][1], theme='faq',
 cap_ml='റിട്ടേൺ ഫയൽ ചെയ്യാതിരുന്നാൽ ജി.എസ്.ടി പോർട്ടൽ ബ്ലോക്ക് ആകുന്നത് എങ്ങനെയെന്ന് നോക്കൂ.',
 cap_en='See how the GST portal gets blocked if returns are not filed.',
 cap_mg='Return file cheyyathirunnal GST portal block aakunathu enganeyennu nokkoo.')

