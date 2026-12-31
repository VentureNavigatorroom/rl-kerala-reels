# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd141', 'service_unit', 'A', 'library', 'സേവന യൂണിറ്റിന് ഉദ്യം എടുത്താൽ\n45 ദിവസത്തിൽ പണം കിട്ടുമോ?', [('A', 'wide', 'അനൂപേ, ബയർ തുക നൽകാൻ വൈകിയാൽ പ്രശ്നമാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, നിയമം എന്താണ്?'), ('A', 'A', 'പരമാവധി 45 ദിവസത്തിനകം പണം നൽകണം.'), ('V', 'wide', 'വൈകിയാൽ ഉയർന്ന നിരക്കിൽ പലിശ നൽകേണ്ടി വരും.')],
 'സമയബന്ധിതമായി പണം\nനൽകാൻ ശ്രദ്ധിക്കുക.', topics.CTAS['ud'][0], theme='faq',
 cap_ml='സേവന യൂണിറ്റുകൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ വഴി ലഭിക്കുന്ന പണമിടപാട് സമയപരിധിയെക്കുറിച്ച് അറിയുക.\nവൈകി നൽകിയാൽ ഉള്ള നിയമങ്ങൾ എന്തൊക്കെയാണ്?\nനിങ്ങൾക്ക് ഇതുപോലെയുള്ള അനുഭവം ഉണ്ടായിട്ടുണ്ടോ?',
 cap_en='Understand the payment timeline rules for service units with Udyam registration.\nKnow what happens on late payments.\nHave you faced similar issues?',
 cap_mg='സേവന യൂണിറ്റുകൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ വഴി ലഭിക്കുന്ന പണമിടപാട് ടൈംലൈൻ അറിയുക. ഇത് വളരെ പ്രധാനപ്പെട്ട ഒന്നാണ്.')

duo('yd142', 'supplier_unpaid', 'B', 'metro', 'ബിൽ തുക തരാത്ത ബയർക്ക്\nഎവിടെ പരാതിപ്പെടാം?', [('A', 'wide', 'കിരണേ, പണം തരാതെ ബയർ മുങ്ങി നടക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, നമുക്ക് എന്ത് ചെയ്യാൻ പറ്റും?'), ('A', 'A', 'എം എസ് എം ഇ സമാധാൻ പോർട്ടലിൽ പരാതി നൽകാം.'), ('V', 'wide', 'അവിടെ ഉചിതമായ നടപടികൾ സ്വീകരിക്കാം.')],
 'പരാതി നൽകാനുള്ള വഴികൾ\nമനസ്സിലാക്കുക.', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ബിൽ തുക തരാത്ത ബയർമാർക്കെതിരെ എവിടെയാണ് പരാതി നൽകേണ്ടത് എന്ന് നോക്കാം.\nഈ പോർട്ടൽ നിങ്ങൾക്ക് ഉപയോഗിക്കാം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Where to complain against buyers who refuse to clear bills?\nUse this portal.\nWhat is your doubt regarding this? Comment below, we will make a reel on good questions.',
 cap_mg='ബിൽ തുക തരാത്ത ബയർമാർക്കെതിരെ എവിടെയാണ് പരാതി നൽകേണ്ടത് എന്ന് നോക്കാം. ഈ പോർട്ടൽ ഉപയോഗിക്കാവുന്നതാണ്.')

duo('yd143', 'manufacturer', 'B', 'classroom', 'ഉദ്യം സർട്ടിഫിക്കറ്റ്\nപുതുക്കേണ്ടതുണ്ടോ?', [('A', 'wide', 'ആദർശേ, ഇത് ഓൺലൈൻ വഴി എടുത്തതാണ്.'), ('V', 'V', 'നിമ്മീ, പിന്നെ ഇത് പുതുക്കണം?'), ('A', 'A', 'ഇതിന് കാലഹരണ തീയതി ഇല്ല.'), ('V', 'wide', 'എന്നാൽ വിവരങ്ങൾ എപ്പോഴും പുതുക്കി വെക്കണം.')],
 'വിവരങ്ങൾ കൃത്യമായി\nഅപ്ഡേറ്റ് ചെയ്യുക.', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യം സർട്ടിഫിക്കറ്റിന് കാലാവധി ഉണ്ടോ എന്ന് പലർക്കും സംശയമുണ്ട്.\nഅത് എങ്ങനെയെന്ന് പരിശോധിക്കാം.\nഈ വിവരം എല്ലാവരിലേക്കും എത്തിക്കൂ.',
 cap_en="Many have doubts about whether the Udyam certificate expires.\nLet's check how it works.\nShare this information with others.",
 cap_mg='ഉദ്യം സർട്ടിഫിക്കറ്റിന് കാലാവധി ഉണ്ടോ എന്ന് പലർക്കും സംശയമുണ്ട്. ഇത് കൃത്യമായി മനസ്സിലാക്കുക.')

duo('yd144', 'service_unit', 'A', 'home', 'ബിസിനസ് വളരുമ്പോൾ ഉദ്യം\nവിഭാഗം മാറുமா?', [('A', 'wide', 'അരുണേ, ടേൺഓവർ വർദ്ധിച്ചാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'സ്നേഹേ, നമ്മുടെ വിഭാഗം മാറുമോ?'), ('A', 'A', 'പരിധി കഴിഞ്ഞാൽ അടുത്ത വിഭാഗത്തിലേക്ക് മാറും.'), ('V', 'wide', 'മൈക്രോയിൽ നിന്ന് സ്മോൾ ആയി മാറിയേക്കാം.')],
 'വളർച്ചയ്ക്ക് അനുസരിച്ച്\nവിഭാഗം മാറും.', topics.CTAS['ud'][1], theme='new',
 cap_ml='ബിസിനസ് വളരുമ്പോൾ ഉദ്യം വിഭാഗം എങ്ങനെ മാറുന്നു എന്ന് നോക്കാം.\nഈ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.\nബിസിനസ് നടത്തുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് ഉപകാരപ്പെടും.',
 cap_en='Check how the Udyam category changes as the business grows.\nSend this to your friend who is starting a business.\nHelp them know the rules.',
 cap_mg='ബിസിനസ് വളരുമ്പോൾ ഉദ്യം വിഭാഗം എങ്ങനെ മാറുന്നു എന്ന് നോക്കാം. പുതിയ ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.')

desk('yk011', 'supplier_unpaid', 'A', 'ബയർ പണം\nവൈകിച്ചാൽ?', [('W', 'wide', 'സത്യം പറ, ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ ഫൈസൽ പണം വൈകിയാൽ എന്ത് ചെയ്യും?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നിയമം നീ തന്നെ അറിയണം.'), ('W', 'close', 'പണം തരാൻ എത്ര ദിവസമാണ് സമയം ഉള്ളത്?'), ('K', 'panel:clock', 'ഫൈസൽ ഉദ്യം എടുത്തതുകൊണ്ട് കൃത്യം സമയം കിട്ടി.'), ('K', 'panel:shield', 'പതിനഞ്ച് ദിവസത്തിനകം പണം നൽകണം.'), ('W', 'think:calendar', 'കൂടുതൽ ദിവസത്തേക്ക് കരാർ ഉണ്ടാക്കാമോ?'), ('K', 'wide', 'പരമാവധി നാല്പത്തിയഞ്ച് ദിവസം വരെയാകാം.'), ('K', 'panel:warning', 'വൈകിയാൽ ആർബിഐ നിരക്കിന്റെ മൂന്നിരട്ടി പലിശ നൽകണം.'), ('W', 'gag:papers', 'ഇത്രയും കടുത്ത നിയമങ്ങൾ ഉണ്ടോ ഇത്?'), ('K', 'react:laugh', 'ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ ഈ സംരക്ഷണം കിട്ടും.'), ('W', 'close', 'ഇത് എല്ലാ ബിസിനസുകാർക്കും അറിയാമോ?')],
 'വൈകിയാൽ പലിശ\nനൽകണം.', topics.CTAS['ud'][1], example='ഫൈസൽ', theme='faq', opener='notice',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ളവർക്ക് ബയർമാർ പണം വൈകിച്ചാൽ എന്ത് ലഭിക്കും? അറിയുക.',
 cap_en='What protections do registered Udyam units get when buyers delay payment? Learn here.',
 cap_mg='പണം തരാത്ത ബയർമാരെക്കുറിച്ച് എന്താണ് സംശയം? കമന്റ് ചെയ്യൂ.')

