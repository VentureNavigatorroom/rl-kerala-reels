# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd183', 'unpaid_dues', 'A', 'office', 'സ്റ്റാമ്പ് പേപ്പർ ഇല്ലാത്ത കരാറിന്\nനിയമസാധുതയുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം സ്റ്റാമ്പ് ചെയ്യാത്ത കരാറുകൾ.'), ('V', 'V', 'നേഹ, ഇത്തരം രേഖകൾ കോടതിയിൽ തെളിവായി സ്വീകരിക്കുമോ?'), ('A', 'A', 'കുറവുളള ഡ്യൂട്ടിയും പിഴയും അടച്ചാൽ മാത്രമേ സ്വീകരിക്കൂ.'), ('V', 'wide', 'ഇ-സ്റ്റാമ്പിംഗ് സൗകര്യം ഇപ്പോൾ ലഭ്യമാണ്.')],
 'സ്റ്റാമ്പ് ഡ്യൂട്ടി\nനിയമങ്ങൾ അറിയുക', topics.CTAS['contract'][0], theme='new',
 cap_ml='കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം കരാറുകൾ സ്റ്റാമ്പ് ചെയ്യേണ്ടതിന്റെ ആവശ്യകത.',
 cap_en='Understanding the Kerala Stamp Act rules for business agreements.',
 cap_mg='Kerala Stamp Act anusarichu agreements cheyyu.')

desk('kck008', 'client_deal', 'A', 'ക്ലയന്റ് എക്സ്ട്രാ\nവർക്ക് തന്നോ?', [('W', 'wide', 'ക്ലയന്റ് എക്സ്ട്രാ വർക്ക് ചെയ്യിച്ചിട്ടും പണം തരുന്നില്ലേ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ മുരളി കോൺട്രാക്ടിൽ സ്കോപ്പ് വ്യക്തമായി എഴുതി വെച്ചു.'), ('W', 'close', 'ചാറ്റിൽ പറഞ്ഞ കാര്യങ്ങൾ പോരെ?'), ('K', 'panel:chat', 'വാട്സാപ്പ് ചാറ്റുകൾ തെളിവാകാം.'), ('K', 'panel:tick', 'എന്നാൽ ഒപ്പിട്ട റിട്ടൺ കോൺട്രാക്ട് വളരെ ശക്തമാണ്.'), ('W', 'think:docs', 'അതെന്താ അങ്ങനെ?'), ('K', 'panel:scale', 'കരാറിൽ എക്സ്ട്രാ ജോലികളുടെ വ്യവസ്ഥകൾ മുൻകൂട്ടി ഉണ്ടാകും.'), ('K', 'panel:approved', 'അതുവഴി തർക്കങ്ങൾ ഒഴിവാക്കാം.'), ('W', 'gag:papers', ''), ('K', 'react:laugh', 'കൃത്യമായ കരാർ ബിസിനസിന് എപ്പോഴും സുരക്ഷിതത്വമാണ്.'), ('W', 'close', 'ഇനിമുതൽ കരാർ ഒപ്പിടാതെ പണി തുടങ്ങില്ല!')],
 'കരാർ വേണം\nസുരക്ഷിതം', topics.CTAS['contract'][0], example='മുരളി', theme='faq', opener='docs',
 cap_ml='ക്ലയന്റുമായി ഡീൽ ചെയ്യുമ്പോൾ സ്കോപ്പും എക്സ്ട്രാ വർക്കുകളും കരാറിൽ വ്യക്തമായി എഴുതുക. വാട്സാപ്പ് ചാറ്റുകൾ സഹായിക്കുമെങ്കിലും ഒപ്പിട്ട കോൺട്രാക്ട് വളരെ ശക്തമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Always put scope and extra work in a written contract when dealing with clients. Comment CONTRACT for more details.',
 cap_mg='ക്ലയന്റ് ഡീൽ കരാർ')

