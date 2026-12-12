# gtm: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd054', 'first_customers', 'B', 'classroom', 'എല്ലാവരും വാങ്ങുമെന്ന് സ്വപ്നം', [('A', 'wide', 'ആദർശേ, ഞാൻ കേരളം മുഴുവൻ ലക്ഷ്യമാക്കി പ്ലാൻ ചെയ്തു'), ('V', 'V', 'നിമ്മീ, സാധനം എങ്ങനെ വാങ്ങും? ആരാണ് ആദ്യം വാങ്ങുന്നത്?'), ('A', 'A', 'ഒരു നിക്കേ, ഒരു പ്രശ്നം, ഒരിടം മാത്രം തിരഞ്ഞെടുക്കണം'), ('V', 'wide', 'ആദ്യം ഒരാളെ മാത്രം സന്തോഷിപ്പിക്കൂ')],
 'ഒരാൾ മതി\nപിന്നെ വരും', topics.CTAS['gtm'][1], theme='faq',
 cap_ml="പലർക്കും ആദ്യത്തെ പിഴവ് 'എല്ലാവരും' എന്ന ലക്ഷ്യമാണ്. ഒരു നിർദ്ദിഷ്ട ഗ്രൂപ്പിനെയും ഒരു പ്രശ്നത്തെയും മാത്രം പരിഹാരം ചെയ്യാൻ ശ്രമിക്കൂ. നിങ്ങളുടെ ആദ്യത്തെ വാങ്ങുന്നവൻ ആരാണ്?",
 cap_en="Many founders aim for 'everyone' at the start. Instead, pick one niche and one specific problem to solve. Who is your very first customer?",
 cap_mg="Aneru 'everyone'-ku target cheyyunna pularum. One niche, one problem koodum focus cheyyo. Neru first customer aar?")

duo('jmd055', 'local_shop_gtm', 'A', 'office', 'ഗൂഗിളിൽ കടം കാണാനില്ല', [('A', 'wide', 'രാഹുലേ, കടം നല്ലതാണ്, പക്ഷേ ആളുകൾ ഗൂഗിളിൽ തിരയുമ്പോൾ കാണാനില്ല'), ('V', 'V', 'നേഹ, ആരാണ് അവിടെ റിസപ്ഷൻ ചെയ്യുന്നത്? റിവ്യൂവില്ലേ?'), ('A', 'A', 'ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ അപ്ഡേറ്റ് ചെയ്ത് പഴയ സൗഹൃദങ്ങൾക്ക് വാട്ട്സാപ്പ് അയക്കൂ'), ('V', 'wide', 'ഡിജിറ്റൽ കാർഡ് മുൻപാസാക്കൂ')],
 'ഗൂഗിളിൽ കാണണം\nവാട്ട്സാപ്പിൽ ഉണ്ടാകണം', topics.CTAS['gtm'][0], theme='new',
 cap_ml='ലോക്കൽ ബിസിനസുകൾക്ക് ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ അത്യാവശ്യമാണ്. പഴയ ഉപഭോക്താക്കളെ വാട്ട്സാപ്പിലൂടെ ഉപയോഗിക്കൂ. നിങ്ങളുടെ കടം ഗൂഗിളിൽ ലിസ്റ്റുണ്ടോ?',
 cap_en='Local shops need a proper Google Business Profile. Use WhatsApp to stay in touch with past customers. Is your shop listed on Google?',
 cap_mg='Local business-kku Google Business Profile athavashyam. Old customers-ku WhatsApp through connect cheyuth. Nee shop Google-il list ayidachu?')

duo('jmd056', 'b2b_service_gtm', 'B', 'metro', 'മെയിൽ അയച്ചു. മറുപടിയില്ല', [('A', 'wide', 'കിരണേ, 20 കമ്പനികൾക്ക് മെയിൽ അയച്ചു, ഒരാൾ പോലും മറുപടി പറഞ്ഞില്ല'), ('V', 'V', 'അഞ്ജലീ, നിങ്ങൾ ആരോട് മെയിൽ ചെയ്തു? ഉപയോക്താവോ ഉടമയോ?'), ('A', 'A', 'നിലവിലെ ഉപയോക്താവിനെ മറികടന്ന്, തീരുമാനം采取യ്ക്കുന്ന വ്യക്തിയെ കണ്ടെത്തണം'), ('V', 'wide', 'ശരിയായ വ്യക്തിയെ നിർദ്ദേശിക്കൂ')],
 'ഉപയോക്താവല്ല\nതീരുമാനം കാരൻ', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='ബി2ബി വിൽപ്പനയിൽ ഉപയോക്താവ് അല്ല, തീരുമാനം കൈക്കൊള്ളുന്ന വ്യക്തിയെയാണ് കണ്ടെത്തേണ്ടത്. ശരിയായ വ്യക്തിയെ അറിയൂ. നിങ്ങൾക്ക് ഇപ്പോഴും മെയിൽ ചെയ്യുന്നുണ്ടോ?',
 cap_en='In B2B sales, you must find the decision-maker, not just the user. Identify the right person. Are you still sending general emails?',
 cap_mg='B2B selling-il user aar, decision maker aar anu purikkunna kooda. Right person-ku identify cheyyo. Neru mael ayithunna?')

duo('jmd058', 'first_customers', 'B', 'beach', 'ഒരു ആളിനെ വിശേഷിപ്പിച്ചാൽ', [('A', 'wide', 'നിഖിലേ, ഞാൻ എന്റെ ഉത്പന്നം എല്ലാവർക്കും ഇഷ്ടമാകുമെന്ന് വിശ്വസിച്ചു'), ('V', 'V', 'ദിവ്യേ, ഒരു ആളിനെയും സന്തോഷിപ്പിക്കാൻ സമയമില്ലാതെ പോയി'), ('A', 'A', 'ആദ്യം ഒരാളെ മാത്രം ലക്ഷ്യമാക്കി, അവരുടെ പ്രശ്നം പരിഹാരം ചെയ്താൽ മതി'), ('V', 'wide', 'ഈ വീഡിയോ ഒരു ക്ഷേമത്തിലുള്ള ക്ഷേമം അയക്കൂ')],
 'യഥാർത്ഥ തോറ്റത്\nഒരു ആൾ', topics.CTAS['gtm'][1], theme='crm',
 cap_ml="എല്ലാവരെയും സന്തോഷിപ്പിക്കാൻ ശ്രമിക്കരുത്. ഒരു നിർദ്ദിഷ്ട ഗ്രൂപ്പിനെ മാത്രം ലക്ഷ്യമാക്കി അവരുടെ പ്രശ്നം പരിഹാരം ചെയ്താൽ മതി. നിങ്ങളുടെ 'ഒരാൾ' ആരാണ്?",
 cap_en="Don't try to please everyone. Focus on one specific niche and solve their problem. Who is your 'one person'?",
 cap_mg="Everyone-ku happy cheyyan try cheyyathe. One niche ku focus cheyyo, unna problem solve cheyyo. Nee 'one person' aan?")

duo('jmt059', 'd2c_launch', 'B', 'gym', '3 കാര്യം: ചെറുതായി തുടങ്ങാം', [('A', 'wide', 'ജസ്റ്റിനേ, മൂന്ന് കാര്യം മനസ്സിലാക്കിയാൽ ലോഞ്ച് എളുപ്പമാണ്'), ('V', 'V', 'റിയാ, എങ്ങനെയാണ് ഇത് സഹായിക്കുന്നത്?'), ('A', 'A', 'ഒരു നഗരം, ഒരു പ്രശ്നം, ഒരു ചാനൽ മാത്രം തിരഞ്ഞെടുക്കൂ'), ('V', 'wide', 'ചെറുതായി തുടങ്ങി, പഠിച്ച്, വ്യാപകമാക്കൂ')],
 'ചെറുതായി തുടങ്ങൂ\nപിന്നെ വ്യാപകമാക്കൂ', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='ലോഞ്ച് ചെയ്യുമ്പോൾ ഒരേസമയം എല്ലാം ചെയ്യരുത്. ഒരു നഗരം, ഒരു പ്രശ്നം, ഒരു ചാനൽ മാത്രം തിരഞ്ഞെടുക്കൂ. നിങ്ങളുടെ ആദ്യ നഗരം ഏതാണ്?',
 cap_en="Don't do everything at launch. Pick one city, one problem, and one channel. What is your first city?",
 cap_mg='Launch aagunne ellam ekakali cheyyathe. One city, one problem, one channel select cheyyo. Nee first city ente?')

