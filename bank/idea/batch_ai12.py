# idea: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd272', 'side_project', 'A', 'library', 'ഒന്നേ നിഷ് മാത്രം തിരഞ്ഞെടുക്കൂ', [('A', 'wide', 'അനൂപേ, ഒന്നേ നിഷ് തിരഞ്ഞെടുക്കാൻ സങ്കൽപ്പമുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, പല മേഖലകളിൽ ഒരേ സമയം ശ്രമിച്ചോ?'), ('A', 'A', 'ഒരു നിഷ്\u200cമേ മാത്രം ശ്രദ്ധിച്ച് ആദ്യ ഓർഡർ നേടൂ.'), ('V', 'wide', 'കേന്ദ്രീകരണം വിജയത്തിന്റെ ചാവി.')],
 'നിഷ് ഒരു ചുവടു\nപടി വീതം മുന്നേറൂ', topics.CTAS['idea'][1], theme='new',
 cap_ml='ഒരു നിഷ് മാത്രം തിരഞ്ഞെടുക്കുന്നത് വിജയത്തിന്റെ ചാവി. ഒന്നിലധികം മേഖലകളിൽ ചിതറരുത്. ഇതിൽ നിങ്ങൾക്ക് ആത്മവിശ്വാസം ഉണ്ടോ?',
 cap_en="Focusing on a single niche is the key to success. Don't spread across multiple areas. Does this give you confidence?",
 cap_mg='One niche focus successinte chave. Multiple areas spread cheyyaruth. Ithu ningalude confidence kittumo?')

duo('ivd275', 'occasion_products', 'A', 'beach', 'ഉദ്യം രജിസ്ട്രേഷൻ കൊണ്ട് തുടങ്ങാം', [('A', 'wide', 'നിഖിലേ, ഉദ്യം രജിസ്ട്രേഷൻ കൊണ്ട് ബിസിനസ് തുടങ്ങാമോ?'), ('V', 'V', 'ദിവ്യേ, അത് സൗജന്യവും എളുപ്പവുമാണ്.'), ('A', 'A', 'ഉദ്യം മാത്രം ഉപയോഗിച്ച് ആദ്യം ടെസ്റ്റ് ചെയ്യൂ, നിയമം ലളിതം.'), ('V', 'wide', 'ലഘു രജിസ്ട്രേഷൻ, വേഗം തുടക്കം.')],
 'ഉദ്യം മാത്രം മതി\nപിന്നെ വളർച്ച', topics.CTAS['idea'][0], theme='new',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ സൗജന്യവും വേഗവുമാണ്. ഇതിലൂടെ ആദ്യം മാർക്കറ്റ് ടെസ്റ്റ് ചെയ്യാം. നിങ്ങൾ ഇതിനകം ശ്രമിച്ചിട്ടുണ്ടോ?',
 cap_en='Udyam registration is free and fast. Use it to test the market first. Have you tried this already?',
 cap_mg='Udyam registration free um fast um. Market test first cheyyam. Ninge already try cheythittundo?')

duo('ivd276', 'build_first', 'A', 'home', 'ഗൾഫിലെ സഹോദരന്\u200d സ്റ്റോർ തുടങ്ങാൻ', [('A', 'wide', 'അരുണേ, ഗൾഫിലെ സഹോദരന്\u200d സ്റ്റോർ തുടങ്ങാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യ ഓർഡർ കൈയോടെ നേടൂ.'), ('A', 'A', 'ഇൻസ്റ്റാഗ്രാം-ൽ പ്രോഡക്റ്റ് പോസ്റ്റ് ചെയ്ത് ഓർഡർ പിടിക്കുക.'), ('V', 'wide', 'അവന്\u200d ഇത് പരീക്ഷണം വേണ്ട.')],
 'ഗൾഫിലെ സഹോദരന്\u200d പരീക്ഷണം\nചെയ്യൂ ഓർഡർ കൊണ്ട് ആരംഭിക്കുക', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ഗൾഫിലെ സഹോദരന്\u200d സ്റ്റോർ തുടങ്ങാൻ ആദ്യം ഓർഡർ ടെസ്റ്റ് ചെയ്യണം. Instagram-ൽ പ്രോഡക്റ്റ് പോസ്റ്റ് ചെയ്ത് ഉപഭോക്താക്കളെ കണ്ടെത്തുക. ഈ Reel സഹോദരന്\u200d അയക്കൂ.',
 cap_en='Your brother in the Gulf should test orders first before launching a store. Post the product on Instagram to find customers. Send this reel to your brother.',
 cap_mg='Gulfile sahodaran store start cheyyan munpe order test cheyyuka. Instagramil product post cheythu customers kandupidikkuka. Ee Reel sahodaran kku send cheyyu.')

desk('ivk001', 'marketplace_idea', 'A', 'ബിസിനസ് ആശയം?\nആദ്യം ടെസ്റ്റ് ചെയ്യണം', [('W', 'wide', 'സത്യം പറ, വലിയൊരു ആപ്പ് ഉണ്ടാക്കാതെ എനിക്ക് മാർക്കറ്റ്പ്ലേസ് തുടങ്ങാൻ പറ്റുമോ?'), ('K', 'react:mouth', 'തീർച്ചയായും. പക്ഷേ ധന്യ ചെയ്തതുപോലെ ആദ്യം നീ തന്നെ നേരിട്ട് കണക്റ്റ് ചെയ്യണം.'), ('W', 'close', 'ആപ്പില്ലാതെ വാങ്ങുന്നവരെയും വിൽക്കുന്നവരെയും എങ്ങനെ ബന്ധിപ്പിക്കും?'), ('K', 'panel:chat', 'ഒരു സോഷ്യൽ മീഡിയ പേജ് വഴിയോ ഗ്രൂപ്പ് വഴിയോ തുടക്കം കുറിക്കുക.'), ('K', 'panel:handshake', 'ആദ്യത്തെ കുറേ ഓർഡറുകൾ നീ തന്നെ നേരിട്ട് കൈകാര്യം ചെയ്ത് കൊടുക്കൂ.'), ('W', 'think:search', 'കസ്റ്റമർ ആണോ അതോ സപ്ലയർ ആണോ കൂടുതൽ പ്രയാസം ഉണ്ടാക്കുക?'), ('K', 'panel:shield', 'ഏത് സൈഡ് ആണ് കൂടുതൽ ബുദ്ധിമുട്ടെന്ന് ഈ പ്രക്രിയയിലൂടെ മനസ്സിലാക്കാം.'), ('K', 'panel:certificate', 'ആദ്യം ഉദ്യം രജിസ്ട്രേഷൻ എടുത്ത് ലീഗൽ വശങ്ങൾ ശരിയാക്കുക.'), ('W', 'gag:shake', 'എല്ലാ ഓർഡറുകളും ഒരുമിച്ച് വരുമ്പോൾ കൈകാര്യം ചെയ്യാൻ പറ്റുന്നില്ലേ!'), ('K', 'wide', 'യഥാർത്ഥ ഓർഡറുകൾ വരുന്നത് കണ്ടിട്ട് മാത്രം അടുത്ത ഘടിപ്പിലേക്ക് കടക്കുക.')],
 'ആപ്പ് വേണ്ട\nടെസ്റ്റ് ചെയ്യൂ', topics.CTAS['idea'][1], example='ധന്യ', theme='faq', opener='phone',
 cap_ml='വലിയ ആപ്പുകൾ ഉണ്ടാക്കി പണം കളയുന്നതിന് പകരം ആദ്യത്തെ ഓർഡറുകൾ നേരിട്ട് ബന്ധിപ്ചു നോക്കൂ. ഫ്രീ ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കുക.',
 cap_en='Connect buyers and sellers manually before building a large app. Register with Udyam for basic compliance.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')

