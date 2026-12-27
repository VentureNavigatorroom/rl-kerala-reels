# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd213', 'no_website', 'A', 'office', 'ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം.\nസൈറ്റ് ഇല്ലെങ്കിൽ\nഎന്ത് പ്രശ്നം?', [('A', 'wide', 'രാഹുലേ, ഇൻസ്റ്റഗ്രാം അക്കൗണ്ട് പൂട്ടിയാൽ ബിസിനസ് തീർന്നു.'), ('V', 'V', 'നേഹ, പേജ് ഒക്കെ ഉണ്ടല്ലോ പിന്നെ എന്താ?'), ('A', 'A', 'സ്വന്തം വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് മാത്രമാണ് നമ്മുടെ മേൽവിലാസം.'), ('V', 'wide', 'ഡിജിറ്റൽ ലോകത്ത് സ്വന്തം ഇടം വേണം.')],
 'സ്വന്തം ഡൊമെയ്ൻ വേണം\nപേജ് മാത്രം പോരാ', topics.CTAS['web'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം ഉള്ളവർ ശ്രദ്ധിക്കുക. അക്കൗണ്ടിന് എന്തെങ്കിലും സംഭവിച്ചാൽ എല്ലാം പോകും. സ്വന്തമായി ഒരു വെബ്സൈറ്റ് തുടങ്ങാൻ എന്താണ് ചെയ്യേണ്ടത്?',
 cap_en="Don't rely only on an Instagram page for your business. A website or app belongs entirely to you. Start building your digital presence today.",
 cap_mg='Instagram page mathram ulla biz-kkar sradhikkuka. Account poyaal ellam poyille? Oru website enthu kondu nallathaahnenn nokku.')

duo('wbd216', 'ops_software', 'B', 'library', 'സ്റ്റോക്ക് നോക്കാൻ\nഇപ്പോഴും ബുക്കാണോ?', [('A', 'wide', 'അനൂപേ, ഓർഡറും സ്റ്റോക്കും ബുക്കിൽ നോക്കി നടക്കാനാവില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, പിന്നെ എന്താണ് വഴി?'), ('A', 'A', 'ടീമിനായി സോഫ്റ്റ്\u200cവെയറും ഓട്ടോമേഷനും വേണം.'), ('V', 'wide', 'ബിസിനസ് വളരുമ്പോൾ സിസ്റ്റം മാറണം.')],
 'സോഫ്റ്റ്\u200cവെയർ വേണം\nസമയം ലാഭിക്കാൻ', topics.CTAS['web'][0], theme='new',
 cap_ml='ബിസിനസ് വളരുമ്പോൾ ഓർഡറും സ്റ്റോക്കും നോക്കാൻ ചെറിയ സോഫ്റ്റ്\u200cവെയറുകൾ സഹായിക്കും. കൃത്യമായ സിസ്റ്റം ഉണ്ടാക്കുക.',
 cap_en='Manage your orders, stock, and team operations with custom software as your business grows.',
 cap_mg='Stockum orderum nookkan software venam. Business valarumbol system maaranam.')

duo('wbd217', 'old_website', 'B', 'home', 'ഫോണിൽ സൈറ്റ്\nതുറന്നാൽ അക്ഷരം കാണുന്നില്ലേ?', [('A', 'wide', 'അരുണേ, പഴയ വെബ്സൈറ്റ് ഫോണിൽ കാണാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, അതൊക്കെ ആര് നോക്കുന്നു?'), ('A', 'A', 'വരുന്ന ഉപഭോക്താക്കൾ ഉടൻ മടങ്ങിപ്പോകും.'), ('V', 'wide', 'സൈറ്റ് മൊബൈൽ ഫ്രണ്ട്\u200cലി ആയിരിക്കണം.')],
 'ഫോണിൽ തുറക്കുമ്പോൾ\nവ്യക്തമായി കാണണം', topics.CTAS['web'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് മൊബൈലിൽ ശരിയായി ലോഡ് ആകുന്നുണ്ടോ? സ്മാർട്ട്ഫോണിൽ കാണാൻ പറ്റാത്ത സൈറ്റുകൾ ആളുകൾ ഒഴിവാക്കും.',
 cap_en='Make sure your website is mobile-friendly and loads fast. Customers leave instantly if it looks broken on phones.',
 cap_mg='Mobile-il site open cheyyumbol presnam undo? Mobile friendly allaatha sites aalugal ozhivaakkum.')

duo('wbd218', 'app_idea', 'A', 'metro', 'ആപ്പ് വേണോ\nവെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'കിരണേ, ആദ്യം എന്താണ് ഉണ്ടാക്കേണ്ടത് എന്ന് സംശയമുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, എന്തായാലും വലിയ ആപ്പ് ആയാലോ?'), ('A', 'A', 'ആവശ്യത്തിന് അനുസരിച്ച് ചെറിയ വെബ്സൈറ്റിൽ തുടങ്ങാം.'), ('V', 'wide', 'ബിസിനസിന് ഏതാണ് വേണ്ടത് എന്ന് നോക്കുക.')],
 'ആവശ്യം അറിഞ്ഞ്\nതുടങ്ങുക', topics.CTAS['web'][0], theme='faq',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ വെബ്സൈറ്റ് മതിയോ അതോ ആപ്പ് വേണോ? ബിസിനസിന്റെ സ്വഭാവം അറിഞ്ഞ് മാത്രം തിരഞ്ഞെടുക്കുക.',
 cap_en='Should you build a website or an app first? Choose based on what your business actually needs at this stage.',
 cap_mg='Website veno app veno? Business-nte aavasyam arinju thudanguka.')

duo('wbd219', 'service_business', 'B', 'office', 'ഡൊമെയ്ൻ പേര്\nആരുടെ പേരിൽ?', [('A', 'wide', 'രാഹുലേ, വെബ്സൈറ്റ് ഡൊമെയ്ൻ വേറെ ആരുടെയോ പേരിലാണ്.'), ('V', 'V', 'നേഹ, അതുകൊണ്ട് എന്താ കുഴപ്പം?'), ('A', 'A', 'ഡൊമെയ്ൻ സ്വന്തം ബിസിനസ് പേരിൽ തന്നെ ആയിരിക്കണം.'), ('V', 'wide', 'ഉടമസ്ഥത നമ്മുടേത് ആയിരിക്കണം.')],
 'ഡൊമെയ്ൻ നമ്മുടെ\nപേരിൽ വേണം', topics.CTAS['web'][1], theme='crm',
 cap_ml='വെബ്സൈറ്റ് ഡൊമെയ്ൻ നിങ്ങളുടെ ബിസിനസിന്റെ പേരിൽ തന്നെയാണോ രജിസ്റ്റർ ചെയ്തിരിക്കുന്നത്? നോക്കിക്കോളൂ.',
 cap_en='Always ensure the website domain and hosting are registered under your own business name.',
 cap_mg='Domain name aarude peril aanu? Business-nte peril thanne edukkuka.')

toon('wbx15', 'ops_software', 'B', {'A': 'റിയ', 'B': 'അമ്മൂമ്മ', 'C': 'സോണിയ'}, 'ടീമിന് വേണ്ട സോഫ്റ്റ്വെയർ\nഎങ്ങനെ?', [('A', 'സ്റ്റോക്കും ഓർഡറും നോക്കാൻ സോഫ്റ്റ്വെയർ വേണം എന്ന് റിയ പറഞ്ഞു.'), ('B', 'അമ്മൂമ്മ പറഞ്ഞു: ബുക്കിംഗും സ്റ്റോക്കും സോഫ്റ്റ്വെയർ നോക്കും.'), ('A', 'ഓർഡർ മാനേജ് ചെയ്യാൻ ഇത് സഹായിക്കുമോ എന്ന് റിയ ചോദിച്ചു.'), ('B', 'തീർച്ചയായും റിയേ, ഓട്ടോമേഷൻ വഴി ജോലികൾ എളുപ്പമാകും.')],
 {'title': 'ടീം സോഫ്റ്റ്വെയർ', 'rows': [('ബുക്കിംഗ്', 'ഓട്ടോമേറ്റ് ചെയ്യുക'), ('സ്റ്റോക്ക്', 'കൃത്യമായി സൂക്ഷിക്കുക'), ('ഓർഡർ', 'എളുപ്പത്തിൽ നോക്കുക')], 'total': ('സോഫ്റ്റ്വെയർ', 'സഹായം')},
 ['സ്റ്റോക്കും ഓർഡറും ട്രാക്ക് ചെയ്യുക.', 'ആവർത്തിച്ചുള്ള ജോലികൾ ഓട്ടോമേറ്റ് ചെയ്യുക.'],
 'സോഫ്റ്റ്വെയർ ഉപയോഗിക്കൂ.\nസമയം ലാഭിക്കൂ.', topics.CTAS['web'][1], mentor='B', series='റിയയുടെ ബുട്ടീക്', ep=15, next='ഓൺലൈൻ പേയ്മെന്റ്', scene='shop', theme='faq',
 cap_ml='റിയയുടെ ബുട്ടീക്, എപ്പിസോഡ് 15: ടീമിന് വേണ്ട സോഫ്റ്റ്വെയറും ഓട്ടോമേഷനും നോക്കാം. സ്റ്റോക്കും ഓർഡറും ബുക്കിംഗും മാനേജ് ചെയ്യാൻ സോഫ്റ്റ്വെയർ സഹായിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.\n\nവെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് നിർമ്മിക്കാൻ WEBPLAN എന്ന് കമന്റ് ചെയ്യൂ.\n\nതുടർന്നും ഇത്തരം അറിവുകൾ ലഭിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en='Riyayude Boutique, episode 15: Learn about team software and automation. Manage stock, orders, and bookings efficiently. Comment your questions below.\n\nComment WEBPLAN for website or app development.\n\nFollow for more business tips.',
 cap_mg='Riyayude Boutique, episode 15: Team software and automation. Stock and orders manage cheyyu. Comment cheyyu sathyangal.\n\nComment WEBPLAN to know more.\n\nFollow cheyyu.')

