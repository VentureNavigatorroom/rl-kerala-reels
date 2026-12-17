# web: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd188', 'insta_only', 'A', 'home', 'ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം \nമതിയോ ബിസിനസ് നടത്താൻ?', [('A', 'wide', 'അരുണേ, ഇൻസ്റ്റഗ്രാമിൽ നല്ല ബിസിനസ് ഉണ്ടല്ലോ പിന്നെ എന്തിനാ വെബ്സൈറ്റ്?'), ('V', 'V', 'സ്നേഹേ, പേജ് എപ്പോഴെങ്കിലും ബ്ലോക്ക് ആയാൽ ഉള്ള കസ്റ്റമേഴ്സിനെ എങ്ങനെ കിട്ടും?'), ('A', 'A', 'വെബ്സൈറ്റ് സ്വന്തം കട പോലെയാണ് അത് ആരും എടുത്തു മാറ്റില്ല.'), ('V', 'wide', 'കൈയിലുള്ള ഡാറ്റ വെച്ച് ബിസിനസ് എന്നും നമ്മുടേതായിരിക്കും.')],
 'സ്വന്തം പ്ലാറ്റ്\u200cഫോം \nബിസിനസ് സുരക്ഷയാണ്', topics.CTAS['web'][1], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം വിശ്വസിച്ച് ബിസിനസ് മുൻപോട്ട് കൊണ്ടുപോകുന്നത് സുരക്ഷിതമാണോ? ഒരു വെബ്സൈറ്റ് ഉണ്ടാകുന്നതിന്റെ ഗുണം എന്താണ്? കൂടുതൽ അറിയാൻ വീഡിയോ കാണൂ.',
 cap_en='Is relying only on Instagram safe for your business? Why having your own website matters for long-term control. Watch to find out.',
 cap_mg='Instagram page mathram vishwasichu business munpottu kondupogunnathu safe aano? Oru website undakunnathinte gunam enthanu? Kooduthal ariyan video kanoo.')

duo('wbd189', 'no_website', 'A', 'beach', 'ബിസിനസ് പേരിൽ \nഡൊമൈൻ എടുക്കുമ്പോൾ', [('A', 'wide', 'നിഖിലേ, വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ ഡൊമൈൻ ആരുടെ പേരിൽ ആയിരിക്കണം?'), ('V', 'V', 'ദിവ്യേ, ബിസിനസ് ഉടമയുടെയോ കമ്പനിയുടെയോ പേരിൽ തന്നെ വേണം.'), ('A', 'A', 'ഡെവലപ്പറുടെ പേരിൽ എടുത്താൽ പിന്നീട് കൺട്രോൾ കിട്ടാൻ പണിയാകും.'), ('V', 'wide', 'സ്വന്തം അഡ്രസ് സ്വന്തം പേരിൽ തന്നെ വാങ്ങുക.')],
 'ഡൊമൈൻ കൺട്രോൾ \nകൈവിടരുത്', topics.CTAS['web'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് വെബ്സൈറ്റിന്റെ ഡൊമൈൻ ആരുടെ പേരിൽ ആണ്? ഇത് ശ്രദ്ധിച്ചില്ലെങ്കിൽ പിന്നീട് സൈറ്റ് മാറ്റാൻ ബുദ്ധിമുട്ട് വരും. അയച്ചു കൊടുക്കൂ ഈ വിവരം.',
 cap_en='In whose name is your business domain registered? Not owning your domain can cause major issues later. Send this to a founder.',
 cap_mg='Ningale business website-inte domain aare peril aanu? Ithu sradhichillenkil pinnidu site mattan budhimuttu varum. Ayachu kodukkoo ee vivaram.')

duo('wbd190', 'app_idea', 'A', 'rooftop', 'ആപ്പ് ഐഡിയ ഉണ്ടോ? \nആദ്യം MVP മതി', [('A', 'wide', 'ശ്യാമേ, ആദ്യമേ എല്ലാ ഫീച്ചറും ഉള്ള വലിയ ആപ്പ് തന്നെ വേണോ?'), ('V', 'V', 'ആര്യേ, വേണ്ട ഏറ്റവും പ്രധാന പ്രശ്നം പരിഹരിക്കുന്ന MVP മതി.'), ('A', 'A', 'ആളുകൾ ഉപയോഗിച്ചു തുടങ്ങുമ്പോൾ ആവശ്യത്തിന് അനുസരിച്ച് മാറ്റാം.'), ('V', 'wide', 'തുടങ്ങാനാണ് ഏറ്റവും ബുദ്ധിമുട്ട് അത് ലളിതമാക്കൂ.')],
 'ലളിതമായി തുടങ്ങൂ \nപിന്നീട് വളർത്താം', topics.CTAS['web'][1], theme='faq',
 cap_ml='പുതിയൊരു ആപ്പ് തുടങ്ങാൻ പ്ലാൻ ഉണ്ടോ? ആദ്യം തന്നെ വലിയ ഇൻവെസ്റ്റ്\u200cമെന്റ് നടത്തുന്നതിന് പകരം MVP പരീക്ഷിക്കൂ. ഇത് എങ്ങനെ തുടങ്ങാം?',
 cap_en='Planning a new app? Instead of building everything at once, start with an MVP to test the market. Want to know more?',
 cap_mg='Puthiyoru app thudangan plan undo? Aadyam thanne valiya investment nadathunnathinu pakaram MVP pareekshikkoo. Ithu engane thudangam?')

duo('wbd191', 'ops_software', 'A', 'office', 'ടീമിന്റെ ജോലി എളുപ്പമാക്കാൻ \nഒരു സോഫ്റ്റ്\u200cവെയർ', [('A', 'wide', 'രാഹുലേ, ബുക്കിംഗും സ്റ്റോക്കും നോക്കാൻ ഇപ്പോഴും വാട്സാപ്പ് ആണോ?'), ('V', 'V', 'നേഹ, അതെ എല്ലാം കൂടി ഓർത്തു വെക്കാൻ വലിയ പാടാണ്.'), ('A', 'A', 'ടീമിന് വേണ്ടി ഒരു ഓട്ടോമേഷൻ സിസ്റ്റം ഉണ്ടെങ്കിൽ എല്ലാം ട്രാക്ക് ചെയ്യാം.'), ('V', 'wide', 'പണി കുറയും ബിസിനസ് വേഗത്തിൽ നടക്കും.')],
 'ഓട്ടോമേഷൻ വന്നാൽ \nബിസിനസ് സ്മാർട്ട്', topics.CTAS['web'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ ടീമിന്റെ ഡെയിലി വർക്കുകൾ മാനേജ് ചെയ്യാൻ ബുദ്ധിമുട്ടുന്നുണ്ടോ? ഒരു കസ്റ്റം സോഫ്റ്റ്\u200cവെയർ വഴി ഇത് എളുപ്പമാക്കാം. നിങ്ങളുടെ ബിസിനസ് ഏതാണ്?',
 cap_en='Struggling to manage team tasks manually? A custom software or automation can save hours of manual work. What is your business?',
 cap_mg='Ningale team-inte daily works manage cheyyan budhimuttundoo? Oru custom software vazhi ithu eluppamakkam. Ningale business ethanu?')

duo('wbd192', 'old_website', 'A', 'metro', 'വെബ്സൈറ്റ് ഉണ്ടല്ലോ \nപക്ഷേ ഫോണിൽ കിട്ടുന്നില്ല', [('A', 'wide', 'കിരണേ, പഴയ വെബ്സൈറ്റ് ഉണ്ട് പക്ഷെ ഫോണിൽ നോക്കുമ്പോൾ അക്ഷരം ചെറുതാണ്.'), ('V', 'V', 'അഞ്ജലീ, അത് മൊബൈൽ ഫ്രണ്ട്\u200cലി അല്ലാത്തത് കൊണ്ടാണ്.'), ('A', 'A', 'ഇന്ന് വരുന്ന കസ്റ്റമേഴ്സ് കൂടുതൽ ഫോണിലാണ് സൈറ്റ് നോക്കുന്നത്.'), ('V', 'wide', 'ഫോണിൽ സ്പീഡ് കുറവായാൽ അവർ വേറെ സൈറ്റിലേക്ക് പോകും.')],
 'മൊബൈൽ ഫ്രണ്ട്\u200cലി \nവെബ്സൈറ്റ് നിർബന്ധം', topics.CTAS['web'][1], theme='new',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് മൊബൈലിൽ സ്മൂത്ത് ആയി വർക്ക് ചെയ്യുന്നുണ്ടോ? പഴയ സൈറ്റുകൾ മാറ്റേണ്ട സമയം കഴിഞ്ഞു. ഈ വീഡിയോ ആ ബിസിനസ് ഫ്രണ്ടിന് അയക്കൂ.',
 cap_en="Is your website mobile-friendly? Old sites that don't load well on phones lose customers fast. Send this to a business friend.",
 cap_mg='Ningale website mobile-il smooth aayi work cheyyunnundo? Pazhaya site-ukal mattenda samayam kazhinju. Ee video aa business friend-inu ayachoo.')

