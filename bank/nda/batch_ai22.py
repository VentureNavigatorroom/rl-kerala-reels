# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd139', 'freelancer_nda', 'A', 'home', 'പബ്ലിക്കായ വിവരങ്ങൾക്ക് NDA ബാധകമാണോ?', [('A', 'wide', 'അരുണേ, ഡിസൈൻ എല്ലാവർക്കും കാണാം.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എന്തിന് എൻഡിഎ?'), ('A', 'A', 'പൊതുവെയുള്ള കാര്യങ്ങൾ അതിൽ വராт.'), ('V', 'wide', 'രഹസ്യ സ്വഭാവമുള്ളവ മാത്രം.')],
 'പബ്ലിക്കായ വിവരങ്ങൾ\nഎൻഡിഎയിൽ വരില്ല', topics.CTAS['nda'][1], theme='faq',
 cap_ml='എല്ലാവർക്കും അറിയാവുന്ന പൊതുവായ വിവരങ്ങൾ എൻഡിഎ വഴി സംരക്ഷിക്കാൻ ആകില്ല. സീക്രട്ട് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='You cannot protect publicly available information using an NDA. Comment SECRET for more details.',
 cap_mg='എല്ലാവർക്കും അറിയാവുന്ന പൊതുവായ വിവരങ്ങൾ എൻഡിഎ വഴി സംരക്ഷിക്കാൻ ആകില്ല. സീക്രട്ട് എന്ന് കമന്റ് ചെയ്യൂ.')

duo('ndd141', 'vendor_supplier', 'A', 'library', 'സപ്ലയർക്ക് കൊടുത്ത ഡിസൈൻ ചോർന്നാൽ?', [('A', 'wide', 'അനൂപേ, നമ്മുടെ ഐഡിയ അവർക്ക് നൽകി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇൻജങ്ഷൻ ഓർഡർ കിട്ടുമോ?'), ('A', 'A', 'കൃത്യമായ കരാർ ഉണ്ടെങ്കിൽ തടയാം.'), ('V', 'wide', 'കോടതിയിൽ നിന്ന് പരിഹാരം കാണാം.')],
 'രഹസ്യ വിവരങ്ങൾ ചോർന്നാൽ\nനിയമപരമായ പരിഹാരം തേടാം', topics.CTAS['nda'][1], theme='crm',
 cap_ml='സപ്ലയർമാർക്ക് വിവരങ്ങൾ കൈമാറുമ്പോൾ എൻഡിഎ വഴിയുള്ള സുരക്ഷ വളരെ 중요하다. സീക്രട്ട് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Protect your business designs and data when sharing with suppliers. Comment SECRET to learn more.',
 cap_mg='സപ്ലയർമാർക്ക് വിവരങ്ങൾ കൈമാറുമ്പോൾ എൻഡിഎ വഴിയുള്ള സുരക്ഷ വളരെ 중요하다. സീക്രട്ട് എന്ന് കമന്റ് ചെയ്യൂ.')

duo('ndd142', 'agency_client', 'A', 'metro', 'ഒരു വഴി മാത്രമുള്ള NDA എന്നാൽ എന്ത്?', [('A', 'wide', 'കിരണേ, നമ്മുടെ ഡാറ്റ മാത്രമാണ് സേഫ്.'), ('V', 'V', 'അഞ്ജലീ, അവരുടെ വിവരങ്ങൾ നൽകുന്നില്ല.'), ('A', 'A', 'ഇത് വൺ വേ എൻഡിഎ ആണ്.'), ('V', 'wide', 'ഇരുകൂട്ടർക്കും മ്യൂച്വൽ ആകാം.')],
 'ആവശ്യത്തിനനുസരിച്ച്\nവൺ വേയോ മ്യൂച്വലോ തിരഞ്ഞെടുക്കാം', topics.CTAS['nda'][0], theme='faq',
 cap_ml='എൻഡിഎ വൺ വേ ആയിട്ടോ അതോ ഇരുകൂട്ടർക്കും ബാധകമായ മ്യൂച്വൽ ആയിട്ടോ ഉണ്ടാക്കാം. എൻഡിഎ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Understand the difference between one-way and mutual NDAs for your agreements. Comment NDA.',
 cap_mg='എൻഡിഎ വൺ വേ ആയിട്ടോ അതോ ഇരുകൂട്ടർക്കും ബാധകമായ മ്യൂച്വൽ ആയിട്ടോ ഉണ്ടാക്കാം. എൻഡിഎ എന്ന് കമന്റ് ചെയ്യൂ.')

duo('ndd144', 'employee_nda', 'A', 'office', 'ജീവനക്കാരൻ ജോലി മാറുമ്പോൾ രഹസ്യങ്ങൾ?', [('A', 'wide', 'രാഹുലേ, പഴയ കമ്പനിയുടെ കോഡ് കൊണ്ടുപോയി.'), ('V', 'V', 'നേഹ, അവരുമായി എൻഡിഎ ഒപ്പിട്ടിരുന്നു.'), ('A', 'A', 'സ്വന്തമായി വികസിപ്പിച്ചതാണെന്ന് പറയാമോ?'), ('V', 'wide', 'ഇൻഡിപെൻഡന്റ് ഡെവലപ്മെന്റ് ഒഴിവാക്കാം.')],
 'സ്വയം വികസിപ്പിച്ചതാണെങ്കിൽ\nചിലപ്പോൾ ബാധകമാകില്ല', topics.CTAS['nda'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. എൻഡിഎ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Send this reel to a friend who is starting a new business and needs to know about NDAs.',
 cap_mg='പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.')

