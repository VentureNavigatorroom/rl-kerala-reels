# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd125', 'investor_pool', 'B', 'hospital', 'പൂൾ ഉണ്ടാക്കുമ്പോൾ ശതമാനം കുറയുമോ?', [('A', 'wide', 'ജോസഫേ, പുതിയ പൂൾ വന്നാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ലക്ഷ്മീ, എന്റെ ശതമാനം കുറയുമോ?'), ('A', 'A', 'ഫൗണ്ടർമാരുടെ ഓഹരി ശതമാനം കുറയാം.'), ('V', 'wide', 'നിക്ഷേപകർ ഇത് നോക്കാറുണ്ട്.')],
 'പൂൾ ഉണ്ടാക്കുമ്പോൾ\nശതമാനം മാറും', topics.CTAS['esop'][0], theme='faq',
 cap_ml='ഓപ്ഷൻ പൂൾ ഉണ്ടാക്കുമ്പോൾ ഫൗണ്ടർമാരുടെ ശതമാനം കുറയാൻ സാധ്യതയുണ്ട്. ക്യാപ് ടേബിൾ പരിശോധിക്കുക.',
 cap_en='Creating a pool can reduce the founders percentage. Always check the cap table.',
 cap_mg='Option pool undakkumbol foundersnte sathamanam kurayan sadhyat undu. cap table parishodhikkuka.')

desk('esk003', 'key_hire', 'A', 'വലിയ ശമ്പളം കൊടുക്കാൻ ഇല്ല\nനല്ല ആളെ കിട്ടാൻ എന്ത് ചെയ്യും?', [('W', 'wide', 'വലിയ ശമ്പളം കൊടുക്കാൻ ഇല്ല\nനല്ല ആളെ കിട്ടാൻ എന്ത് ചെയ്യും?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ആതിര ചെയ്തതുപോലെ\nഓപ്ഷൻ കൊടുക്കാൻ നോക്ക്.'), ('W', 'close', 'ഓപ്ഷൻ എന്ന് വെച്ചാൽ\nഷെയർ കിട്ടുമോ?'), ('K', 'panel:docs', 'അല്ല. ഒരു നിശ്ചിത വിലയ്ക്ക്\nഷെയർ വാങ്ങാനുള്ള അവകാശമാണ്.'), ('K', 'panel:office', 'കമ്പനി ആക്ട് സെക്ഷൻ അറുപത്തിരണ്ട്\nപ്രകാരമാണ് ഇത് നൽകുന്നത്.'), ('W', 'think:calendar', 'ഇത് നൽകാൻ എന്തെങ്കിലും\nകാലപരിധി ഉണ്ടോ?'), ('K', 'panel:clock', 'ഗ്രാന്റ് ചെയ്ത തീയതി മുതൽ\nഒരു വർഷമെങ്കിലും കഴിഞ്ഞേ നൽകാവൂ.'), ('K', 'panel:certificate', 'ഷെയർ ഹോൾഡേഴ്സിന്റെ പ്രത്യേക\nതീരുമാനവും ഇതിന് ആവശ്യമാണ്.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ\nഅറിയാതെ മുന്നോട്ട് പോയി!'), ('K', 'react:laugh', 'ഇനി പേടിക്കേണ്ട\nകാര്യമില്ലല്ലോ കൂട്ടുകാരാ.'), ('W', 'wide', 'തീർച്ചയായും, സഹായത്തിന്\nനന്ദി.')],
 'ഓപ്ഷനുകൾ നൽകാം\nനിയമങ്ങൾ അറിഞ്ഞ്', topics.CTAS['esop'][1], example='ആതിര', theme='new', opener='laptop',
 cap_ml='വലിയ ശമ്പളമില്ലാതെ നല്ല ജീവനക്കാരെ കിട്ടാൻ ഓപ്ഷനുകൾ എങ്ങനെ നൽകാമെന്ന് നോക്കാം. കമ്പനി നിയമങ്ങൾ അറിഞ്ഞ് മാത്രം മുന്നോട്ട് പോകൂ.',
 cap_en='Learn how to offer stock options to attract good employees without high salaries while following company rules.',
 cap_mg='ഉയർന്ന ശമ്പളമില്ലാതെ നല്ല ജീവനക്കാരെ ആകർഷിക്കാൻ ഓപ്ഷനുകൾ നൽകുന്നത് എങ്ങനെയെന്ന് അറിയാമോ?')

desk('esk004', 'esop_employee', 'A', 'ഓഫർ ലെറ്ററിൽ ഓപ്ഷൻ ഉണ്ട്\nഎന്നാൽ സംശയമുണ്ട്!', [('W', 'wide', 'ഓഫർ ലെറ്ററിൽ ഓപ്ഷൻ ഉണ്ട്\nഎന്നാൽ സംശയമുണ്ട്!'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ രശ്മി ചെയ്തതുപോലെ\nനിയമങ്ങൾ പരിശോധിക്കൂ.'), ('W', 'close', 'വാട്സ്ആപ്പിൽ പറഞ്ഞ വാക്ക്\nപോരേ ഇതിനായി?'), ('K', 'panel:notice', 'വാട്സ്ആപ്പ് വാഗ്ദാനം\nപോര, രേഖാമൂലമുള്ള സ്കീം വേണം.'), ('K', 'panel:bank', 'ഓപ്ഷൻ എക്സർസൈസ് ചെയ്യുമ്പോൾ\nവരുന്ന വ്യത്യാസം ശമ്പളമായി കണക്കാക്കും.'), ('W', 'think:search', 'നികുതി ഒഴിവാക്കാൻ\nഎന്തെങ്കിലും വഴിയുണ്ടോ?'), ('K', 'panel:shield', 'ഐഎംബി സർട്ടിഫിക്കറ്റ് ഉണ്ടെങ്കിൽ\nനികുതി അടക്കുന്നത് നീട്ടിവെക്കാം.'), ('K', 'panel:scale', 'ഡീപിഐഐടി അംഗീകാരം മാത്രം\nഇതിന് പോര എന്നത് ഓർക്കുക.'), ('W', 'gag:shake', 'ഇതൊന്നും എനിക്ക്\nഅറിയില്ലായിരുന്നു കേട്ടോ.'), ('K', 'wide', 'ഇനി ആ വിഷമം വേണ്ട\nഎല്ലാം കൃത്യമായി മനസ്സിലാക്കൂ.'), ('W', 'close', 'വളരെ നന്ദി\nകാര്യങ്ങൾ വ്യക്തമായി.')],
 'ഓപ്ഷൻ നിയമങ്ങൾ അറിയുക\nനികുതി ഇളവുകൾ മനസ്സിലാക്കുക', topics.CTAS['esop'][1], example='രശ്മി', theme='new', opener='phone',
 cap_ml='ഓഫർ ലെറ്ററിലെ ഓപ്ഷനുകളെക്കുറിച്ചുള്ള സംശയങ്ങൾ ദൂരീകരിക്കാം. നികുതി നിയമങ്ങളും ഐഎംബി സർട്ടിഫിക്കറ്റിന്റെ പ്രാധാന്യവും അറിയുക.',
 cap_en='Clear your doubts about job offer options and understand the tax rules and IMB certificate requirements.',
 cap_mg='ഓഫർ ലെറ്ററിലെ ഓപ്ഷനുകളെക്കുറിച്ചുള്ള സംശയങ്ങൾ എന്തൊക്കെയാണ്?')

