# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd220', 'no_website', 'B', 'office', 'ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം വെച്ച് ബിസിനസ് നടത്തുമ്പോൾ ഒരു പ്രശ്നമുണ്ട്.'), ('V', 'V', 'നേഹ, പേജ് എന്തെങ്കിലും കാരണത്താൽ പൂട്ടിയാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'അത് നഷ്ടപ്പെട്ടാൽ പിന്നെ ആരെയും കിട്ടില്ല.'), ('V', 'wide', 'സ്വന്തമായി ഒരു വെബ്സൈറ്റ് ഉണ്ടെങ്കിൽ ആ പേടി വേണ്ട.')],
 'ഡിജിറ്റൽ ലോകത്ത് സുരക്ഷിതത്വം\nസ്വന്തം വെബ്സൈറ്റ് ആണ്', topics.CTAS['web'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം ആശ്രയിച്ചു ബിസിനസ് ചെയ്യുമ്പോൾ ഉള്ള അപകടം എന്താണ്? സ്വന്തമായി ഒരു വെബ്സൈറ്റ് ഉണ്ടാക്കേണ്ടതിന്റെ പ്രാധാന്യം എന്തുകൊണ്ട് പ്രധാനമാകുന്നു? ഈ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why relying only on Instagram for business is risky and why you need your own website. Send this to a friend who needs it.',
 cap_mg='Instagram page mathram vechu business cheyyumpol ulla apadakham enthannu? Send this to your friend.')

duo('wbd223', 'ops_software', 'B', 'metro', 'സ്റ്റോക്ക് നോക്കാൻ ഡയറി മതിയോ?', [('A', 'wide', 'കിരണേ, ഓർഡറുകളും സ്റ്റോക്കും ഡയറിയിൽ എഴുതി വെക്കുന്ന രീതി ഇനിയെങ്കിലും മാറ്റാം.'), ('V', 'V', 'അഞ്ജലീ, ടീമിനായി സോഫ്റ്റ്\u200cവെയർ ഉപയോഗിച്ചാൽ എന്ത് ലാഭമുണ്ട്?'), ('A', 'A', 'ബുക്കിംഗും സ്റ്റോക്കും ഒരിടത്ത് തന്നെ കൃത്യമായി നടക്കും.'), ('V', 'wide', 'കണക്കുകൾ തെറ്റാതെ നോക്കാൻ ഡിജിറ്റൽ സംവിധാനം വേണം.')],
 'ബിസിനസ് വളരുമ്പോൾ\nസോഫ്റ്റ്\u200cവെയർ വേണം', topics.CTAS['web'][1], theme='crm',
 cap_ml='ബിസിനസ് വളരുമ്പോൾ സ്റ്റോക്കും ഓർഡറുകളും കൈകാര്യം ചെയ്യാൻ സോഫ്റ്റ്\u200cവെയർ എങ്ങനെ സഹായിക്കും? നിങ്ങളുടെ അനുഭവം പങ്കുവെക്കൂ.',
 cap_en='How software helps manage stock and orders as your business grows. Share your experience in the comments.',
 cap_mg='Business valarumbol software eppadi sahayamakum? Share your experience.')

duo('wbd224', 'app_idea', 'A', 'home', 'ആപ്പ് ഐഡിയ ഉണ്ടോ?', [('A', 'wide', 'അരുണേ, കൈയിൽ നല്ലൊരു ആപ്പ് ഐഡിയ ഉണ്ടെങ്കിൽ ആദ്യം ചെയ്യേണ്ടത് എന്താണ്?'), ('V', 'V', 'സ്നേഹേ, നേരെ വലിയൊരു ആപ്പ് ഉണ്ടാക്കാൻ തുടങ്ങിയാൽ പണം നഷ്ടപ്പെടാം.'), ('A', 'A', 'ആദ്യം ഉപഭോക്താക്കൾക്ക് വേണ്ട പ്രധാന പ്രശ്നം പരിഹരിക്കുക.'), ('V', 'wide', 'ബിസിനസ് ലക്ഷ്യങ്ങൾ മനസ്സിലാക്കി ടെക് ടീമിനെ കാണുക.')],
 'ആശയം വ്യക്തമായി കണ്ട്\nതുടങ്ങി നോക്കൂ', topics.CTAS['web'][1], theme='faq',
 cap_ml='പുതിയ ആപ്പ് ആശയം നടപ്പിലാക്കാൻ ആഗ്രഹിക്കുന്നുണ്ടോ? ആദ്യ ഘട്ടത്തിൽ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം? അഭിപ്രായങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Got a new app idea? What should you focus on in the initial stages? Drop your comments below.',
 cap_mg='Puthiya app idea undo? What to do first? Comment below.')

duo('wbd225', 'old_website', 'A', 'office', 'ഡെവലപ്പർ ഫോൺ എടുക്കുന്നില്ലേ?', [('A', 'wide', 'രാഹുലേ, വെബ്സൈറ്റ് ഉണ്ടാക്കിയ ഡെവലപ്പർ ഇപ്പോൾ ഫോൺ എടുക്കുന്നില്ല.'), ('V', 'V', 'നേഹ, സൈറ്റിന്റെ അഡ്രസ് പോലും അയാളുടെ പേരിലാണോ രജിസ്റ്റർ ചെയ്തത്?'), ('A', 'A', 'ഇത് പിന്നീട് വലിയ പ്രശ്നങ്ങൾക്ക് കാരണമാകും.'), ('V', 'wide', 'ഡൊമെയ്\u200cനും ആക്സസും എപ്പോഴും നമ്മുടെ പേരിൽ തന്നെ ആയിരിക്കണം.')],
 'ഡിജിറ്റൽ ഉടമസ്ഥത എപ്പോഴും\nനിങ്ങളുടെ പേരിൽ തന്നെയാകട്ടെ', topics.CTAS['web'][1], theme='new',
 cap_ml='വെബ്സൈറ്റ് ഡൊമെയ്\u200cനും അക്കൗണ്ട് ആക്സസും സ്വന്തം പേരിൽ ആയിരിക്കേണ്ടത് എന്തുകൊണ്ട്? നിങ്ങളുടെ അഭിപ്രായം അറിയിക്കൂ.',
 cap_en='Why website domain and account access must always be in your name. Let us know your thoughts.',
 cap_mg='Website domain evvidam unmaiyil nimmude peril aanoth? Comment below.')

desk('wbk002', 'insta_only', 'A', 'ഇൻസ്റ്റഗ്രാം പേജ് ബാൻ ആയാൽ\nഎന്റെ ഓർഡർ എവിടെ പോകും?', [('W', 'wide', 'സത്യം പറ, ഇൻസ്റ്റഗ്രാം പേജ് ഹാക്ക് ആയാൽ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'പൂട്ടില്ല. പക്ഷേ പേജ് നിന്റേതല്ല; അത് പോയാൽ ഓർഡർ പോകും.'), ('W', 'close', 'അപ്പോൾ എന്റെ കസ്റ്റമറും ഓർഡറും എവിടെ പോകും?'), ('K', 'panel:phone', 'ജോബി ആദ്യം സ്വന്തം പേരിൽ ഒരു ഡൊമെയിൻ എടുത്തു, ചെറിയ സൈറ്റ് തുടങ്ങി.'), ('K', 'panel:shop', 'സൈറ്റ് അവന്റെ പേരിൽ; പേജ് പോയാലും ഓർഡർ അവന് കിട്ടും.'), ('W', 'think:warning', 'എന്റെ പേജ് പോയാൽ പിന്നെ ഞാൻ എവിടെ പോകും?'), ('K', 'panel:shield', 'ഇൻസ്റ്റഗ്രാം പേജ് ഹാക്ക് ആകാം, ബാൻ ആകാം; സൈറ്റ് നിന്റെ സ്വന്തം.'), ('K', 'panel:docs', 'ഡൊമെയിൻ ബിസിനസിന്റെ പേരിൽ; ഫോൺ നമ്പർ സൈറ്റിൽ വ്യക്തം.'), ('W', 'gag:papers', 'അയ്യോ, ഇന്ന് രാത്രി തന്നെ ഡൊമെയിൻ നോക്കണം, അല്ലേ?'), ('K', 'react:laugh', 'ധൈര്യമായി തുടങ്ങൂ; സൈറ്റ് നിന്റെ പേരിൽ ആക്കുന്നതാണ് നല്ലത്.')],
 'ഇൻസ്റ്റഗ്രാം നഷ്ടമാകാം\nസൈറ്റ് നിന്റേത്', topics.CTAS['web'][0], example='ജോബി', theme='faq', opener='phone',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജ് ഹാക്ക് ആകാം, ബാൻ ആകാം; സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് നിങ്ങളുടേത് തന്നെയാണ്. ഡൊമെയിൻ ബിസിനസിന്റെ പേരിൽ ആക്കുക, ഫോണിൽ വേഗം തുറക്കുന്നതും വ്യക്തമായ കോൺടാക്റ്റ് വിവരവും ഉണ്ടാക്കുക. നിങ്ങളുടെ ബിസിനസ് ഇപ്പോൾ എവിടെയാണ് ഓർഡർ വാങ്ങുന്നത്?',
 cap_en="An Instagram page alone can be hacked or banned, while a website or app stays yours. Keep the domain in the business's name, make it load fast on mobile and show clear contact details. Where does your business take orders today?",
 cap_mg='Instagram page hack aakam, ban aakam; website or app ningaludethu thanne. Domain businessinte perilaakuka, mobile-il vegam thurannu, clear contact details ittukuka. Ningalude business ippol evide ninnanu order vaangunnathu?')

