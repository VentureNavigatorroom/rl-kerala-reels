# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd043', 'mvp_builder', 'A', 'office', 'ആപ്പ് ഉണ്ടാക്കും മുൻപ് പ്രധാന റിസ്ക്\nഎന്താണ്?', [('A', 'wide', 'രാഹുലേ, ആദ്യം ആപ്പ് ഉണ്ടാക്കുന്നത് വലിയ ചെലവാണ്.'), ('V', 'V', 'നേഹ, എന്നാൽ ആളുകൾ ഇത് ഉപയോഗിക്കുമോ എന്ന് അറിയേണ്ടേ?'), ('A', 'A', 'ഏറ്റവും റിസ്ക് ഉള്ള കാര്യം ആദ്യം ടെസ്റ്റ് ചെയ്യുക.'), ('V', 'wide', 'ചെറിയ രീതിയിൽ പരീക്ഷിച്ചു നോക്കൂ.')],
 'ആപ്പ് പിന്നീട്;\nആദ്യം ടെസ്റ്റ്.', topics.CTAS['lean'][0], theme='crm',
 cap_ml='ബിസിനസ് തുടങ്ങും മുൻപ് പ്രധാന റിസ്ക് കണ്ടെത്തുക. ചെറിയ രീതിയിൽ പരീക്ഷിച്ചു നോക്കൂ.\n\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Find the main risk before building your app. Test it on a small scale first.\n\nWhat is your doubt on this? Comment below, and we will make a reel for good questions.',
 cap_mg='App undakkum munpu risk kandethuka. Cheriya reethiyil test cheyyu.\n\nNingalkku ithil enthu samshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('lnd044', 'preorder_test', 'A', 'library', 'പ്രീ-ഓർഡർ എടുത്തു. അടുത്ത പടി\nഎന്താണ്?', [('A', 'wide', 'അനൂപേ, പണം തന്നവരുടെ എണ്ണം നോക്കുക.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് ശക്തമായ ഒരു തെളിവാണ്.'), ('A', 'A', 'എന്നാൽ ഡെലിവറി തീയതി കൃത്യമായി പാലിക്കുക.'), ('V', 'wide', 'റിഫണ്ട് വ്യവസ്ഥകൾ വ്യക്തമായി പറയുക.')],
 'യഥാർത്ഥ പണം;\nശക്തമായ തെളിവ്.', topics.CTAS['lean'][0], theme='faq',
 cap_ml='പ്രീ-ഓർഡർ എടുത്തു കഴിഞ്ഞാൽ അടുത്ത പടി എന്താണ്? കൃത്യമായ ഡെലിവറി തീയതി നൽകുക.\n\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='What is the next step after taking pre-orders? Give clear delivery dates.\n\nWhat is your doubt on this? Comment below, and we will make a reel for good questions.',
 cap_mg='Pre-order eduthu kazhinjal adutha padi enthanu? Delivery theeyathi nalkuka.\n\nNingalkku ithil enthu samshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('lnd046', 'interview_mistake', 'B', 'home', 'കസ്റ്റമറോട് ചോദിക്കുമ്പോൾ ചെയ്യുന്ന\nതെറ്റ്.', [('A', 'wide', 'അരുണേ, നിങ്ങൾ ഇത് വാങ്ങുമോ എന്ന് ചോദിക്കാറുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, അത് തെറ്റായ ചോദ്യമാണ്.'), ('A', 'A', 'അവർ മുൻപ് എന്ത് ചെയ്തു എന്ന് ചോദിക്കുക.'), ('V', 'wide', 'അഭിനന്ദനങ്ങളെ തെളിവായി എടുക്കരുത്.')],
 'വാക്കുകൾ അല്ല;\nകഴിഞ്ഞകാല പ്രവർത്തി.', topics.CTAS['lean'][0], theme='crm',
 cap_ml='കസ്റ്റമറോട് സംസാരിക്കുമ്പോൾ മുൻപ് ചെയ്ത കാര്യങ്ങൾ ചോദിക്കുക. അഭിനന്ദനങ്ങൾ തെളിവല്ല.\n\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Ask customers what they did in the past when talking to them. Compliments are not proof.\n\nWhat is your doubt on this? Comment below, and we will make a reel for good questions.',
 cap_mg='Customerodu samsarikkumbol munpu cheytha karyangal chodykkuka. Abhinandanangal thelivalla.\n\nNingalkku ithil enthu samshayamanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')
