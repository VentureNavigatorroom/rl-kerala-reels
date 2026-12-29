# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd277', 'career_switch', 'A', 'office', 'സൈഡ് പ്രൊജക്റ്റ് തുടങ്ങിയതാണോ?', [('A', 'wide', 'രാഹുലേ, ജോലി വിടാതെ തന്നെ ഐഡിയ ടെസ്റ്റ് ചെയ്യാം.'), ('V', 'V', 'നേഹ, മുഴുവൻ സമയവും ഇതിൽ ഇറക്കണോ?'), ('A', 'A', 'ആദ്യത്തെ കുറച്ചു ഓർഡറുകൾ നോക്കൂ.'), ('V', 'wide', 'റിസ്ക് കുറച്ച് ബിസിനസ് വളർത്താം.')],
 'ജോലിയും വേണം\nഐഡിയയും വേണം', topics.CTAS['idea'][1], theme='crm',
 cap_ml='ജോലി വിടാതെ എങ്ങനെ ഐഡിയ ടെസ്റ്റ് ചെയ്യാം എന്ന് നോക്കൂ.',
 cap_en='How to test your idea without quitting your job.',
 cap_mg='Joli vidathe engane idea test cheyyam ennu nokku.')

duo('ivd278', 'marketplace_idea', 'B', 'home', 'ആപ്പ് ഉണ്ടാക്കാൻ പണം മുടക്കിയോ?', [('A', 'wide', 'അരുണേ, ആപ്പ് ഇല്ലാതെയും കച്ചവടം തുടങ്ങാം.'), ('V', 'V', 'സ്നേഹേ, ആദ്യം ആപ്പ് വേണമെന്ന് ആരാണ് പറഞ്ഞത്?'), ('A', 'A', 'കൈകൊണ്ട് ഓർഡർ എടുത്ത് നോക്കൂ.'), ('V', 'wide', 'യഥാർത്ഥ ഡിമാൻഡ് അറിഞ്ഞ് തുടങ്ങാം.')],
 'ആപ്പ് വേണ്ട\nഓർഡർ മതി', topics.CTAS['idea'][0], theme='faq',
 cap_ml='ആപ്പ് ഉണ്ടാക്കുന്നതിന് മുൻപ് യഥാർത്ഥ ഓർഡറുകൾ നോക്കൂ.',
 cap_en='Check real orders before building an app.',
 cap_mg='App undakkunnathinu munpu yatharthya orders nokku.')

duo('ivd279', 'side_project', 'A', 'metro', 'ആദ്യം ഒരു നിഷ് മാത്രം തിരഞ്ഞെടുക്കൂ', [('A', 'wide', 'കിരണേ, എല്ലാർക്കും ഒരേപോലെ കൊടുക്കാൻ നോക്കരുത്.'), ('V', 'V', 'അഞ്ജലീ, ഒരു നിഷ് മാത്രം നോക്കിയാലോ?'), ('A', 'A', 'ആളുകൾക്ക് ആവശ്യമുള്ളത് കൃത്യമായി അറിയാം.'), ('V', 'wide', 'ചെറിയ തുടക്കം വലിയ വിജയമാകും.')],
 'ഒരു നിഷ്\nവ്യക്തമായ ലക്ഷ്യം', topics.CTAS['idea'][1], theme='new',
 cap_ml='ഒരു നിഷ് മാത്രം തിരഞ്ഞെടുത്ത് എങ്ങനെ കച്ചവടം തുടങ്ങാം.',
 cap_en='How to start a business by picking a single niche.',
 cap_mg='Oru niche mathram thereduthu engane kachavadam thudangam.')

duo('ivd281', 'occasion_products', 'B', 'rooftop', 'ഗിഫ്റ്റ് ബിസിനസ് തുടങ്ങിയവർ\nശ്രദ്ധിക്കുക', [('A', 'wide', 'ശ്യാമേ, ഓണത്തിന് മാത്രം ഓർഡർ വന്നാൽ മതിയോ?'), ('V', 'V', 'ആര്യേ, തുടർച്ചയായി വാങ്ങുന്നവർ ഉണ്ടോ?'), ('A', 'A', 'ആവർത്തിച്ചുള്ള ഓർഡറുകൾ പരിശോധിക്കണം.'), ('V', 'wide', 'സീസൺ കഴിഞ്ഞാലും കച്ചവടം വേണം.')],
 'റിപ്പീറ്റ് കസ്റ്റമർ\nവളരെ പ്രധാനം', topics.CTAS['idea'][1], theme='crm',
 cap_ml='ഗിഫ്റ്റ് ബിസിനസിൽ ആവർത്തിച്ചുള്ള ഓർഡറുകളുടെ പ്രാധാന്യം.',
 cap_en='The importance of repeat orders in gift businesses.',
 cap_mg='Gift businessil avarthichulla ordersinte pradhanyam.')

duo('ivd282', 'career_switch', 'A', 'library', 'ബിസിനസ് തുടങ്ങാൻ ഉദ്യം രജിസ്ട്രേഷൻ\nമതിയോ?', [('A', 'wide', 'അനൂപേ, ഫ്രീയായി ചെയ്യാവുന്ന ഒന്നാണ് ഉദ്യം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് കൊണ്ട് കച്ചവടം തുടങ്ങാമോ?'), ('A', 'A', 'വ്യക്തിഗത ഉത്തരവാദിത്തം ഇതിലുണ്ട്.'), ('V', 'wide', 'വളർച്ചയ്ക്ക് അനുസരിച്ച് ഘട്ടം മാറ്റാം.')],
 'ഉദ്യം പോർട്ടൽ\nസൗജന്യ രജിസ്ട്രേഷൻ', topics.CTAS['idea'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷനെ കുറിച്ച് അറിയേണ്ട കാര്യങ്ങൾ.',
 cap_en='Things to know about Udyam registration.',
 cap_mg='Udyam registratione kurichu ariyenda karyangal.')
