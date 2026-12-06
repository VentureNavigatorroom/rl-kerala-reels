# sk: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('md078', 'idea_stage', 'B', 'office', 'ആദ്യം ഐഡിയ, പിന്നെ കമ്പനി രജിസ്ട്രേഷൻ.', [('A', 'wide', 'രാഹുലേ, ഐഡിയ ഗ്രാന്റിനായി അപേക്ഷിക്കാൻ കമ്പനി വേണോ?'), ('V', 'V', 'നേഹ, ഇല്ലേ? രജിസ്ട്രേഷൻ ഇല്ലാതെയും അപേക്ഷിക്കാമല്ലോ അല്ലേ?'), ('A', 'A', 'അതെ, എന്നാൽ പണം തരുന്നതിന് മുൻപ് കമ്പനി വേണം.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ സ്റ്റാർട്ടപ്പ് പോർട്ടൽ വഴി ചെയ്യൂ.')],
 'ഗ്രാന്റിന് മുൻപ് തന്നെ\nകമ്പനി രജിസ്റ്റർ ചെയ്യുക.', topics.CTAS['sk'][0], theme='crm',
 cap_ml='ഐഡിയ ഗ്രാന്റിന് അപേക്ഷിക്കാൻ കമ്പനി വേണോ എന്ന് നോക്കാം. പണം തരുന്നതിന് മുൻപ് കമ്പനിയും യുണീക്ക് ഐഡിയും വേണം. സ്റ്റാർട്ടപ്പ് പോർട്ടൽ വഴി ഇത് ചെയ്യാം. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Let us check if a company is needed to apply for an idea grant. A company and unique ID are needed before money is released. You can do this via the startup portal. Send this to your friends.',
 cap_mg='Idea grantinu apply cheyyan company veno ennu nokkam. Panam tharunnathinu munpu companyum unique IDyum venam. Startup portal vazhi ithu cheyyam. Ningalude suhruthukalkku ithu ayachu kodukku.')

duo('md079', 'kerala_registered', 'A', 'metro', 'കമ്പനി സജീവം അല്ലെങ്കിലോ?', [('A', 'wide', 'കിരണേ, ഗ്രാന്റിന് അപേക്ഷിക്കാൻ കമ്പനി മാത്രം മതിയോ?'), ('V', 'V', 'അഞ്ജലീ, പിന്നെ എന്തൊക്കെ വേണം?'), ('A', 'A', "MCA പോർട്ടലിൽ കമ്പനി 'ആക്ടീവ്' സ്റ്റാറ്റസ് ആയിരിക്കണം."), ('V', 'wide', 'ശരിയായ രേഖകൾ ഉണ്ടെങ്കിൽ മാത്രമേ തടസ്സങ്ങൾ ഒഴിവാകൂ.')],
 'ആക്ടീവ് സ്റ്റാറ്റസ് ഇല്ലെങ്കിൽ\nഗ്രാന്റ് തടസ്സപ്പെടും.', topics.CTAS['sk'][1], theme='faq',
 cap_ml='കേരളത്തിൽ രജിസ്റ്റർ ചെയ്ത കമ്പനിക്ക് ഗ്രാന്റ് കിട്ടാൻ MCA പോർട്ടലിൽ ആക്ടീവ് സ്റ്റാറ്റസ് നിർബന്ധമാണ്. DPIIT അംഗീകാരവും നോക്കണം. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Companies registered in Kerala need active status on the MCA portal to get grants. DPIIT recognition is also needed. Send this information to your friends.',
 cap_mg='Keralathil register cheytha companykku grant kittan MCA portalil active status nirbandhamanu. DPIIT angikaravum nokkanam. Ee vivaram kuttukalkku ayachu kodukku.')

toon('mx13', 'idea_stage', 'B', {'A': 'അഞ്ജലി', 'B': 'അപ്പൂപ്പൻ', 'C': 'കിരൺ'}, 'ഐഡിയ ഗ്രാന്റ് തുക\nബാങ്ക് അക്കൗണ്ടിൽ എത്താൻ\nഎന്താണ് വേണ്ടത്?', [('A', 'ഐഡിയ ഗ്രാന്റ് തുക അക്കൗണ്ടിൽ എത്താൻ എന്താണ് വേണ്ടത്, അപ്പൂപ്പാ?'), ('B', 'അനഘേ, പണം വരുന്നതിന് മുമ്പ് യുണീക്ക് ഐഡി വേണം.'), ('A', 'അത് ലഭിക്കാൻ എന്തെങ്കിലും പ്രത്യേക നിബന്ധനകൾ ഉണ്ടോ?'), ('B', 'ഐഡിയ ഗ്രാന്റിന് കമ്പനി രജിസ്ട്രേഷന് മുമ്പും അപേക്ഷിക്കാം.')],
 {'title': 'ഐഡിയ ഗ്രാന്റ് നിബന്ധനകൾ', 'rows': [('അടയാളം', 'യുണീക്ക് ഐഡി'), ('സമയം', 'പണത്തിന് മുമ്പ് വേണം'), ('രജിസ്ട്രേഷൻ', 'മുമ്പും അപേക്ഷിക്കാം')], 'total': ("['ശ്രദ്ധിക്കുക', 'ഐഡി നിർബന്ധം']",)},
 ['പണം വരുന്നതിന് മുമ്പ് യുണീക്ക് ഐഡി വേണം.', 'ഐഡിയ ഗ്രാന്റിന് കമ്പനി രജിസ്ട്രേഷന് മുമ്പും അപേക്ഷിക്കാം.'],
 'സമയബന്ധമായി രേഖകൾ സമർപ്പിക്കുക,\nസ്റ്റാർട്ടപ്പ് വളർത്തുക.', topics.CTAS['sk'][1], mentor='B', series='അഞ്ജലിയുടെ ഐഡിയ', ep=13, next='ഗ്രാന്റ് തുക ഗഡുക്കളായി ലഭിക്കുന്നത്', scene='office', theme='new',
 cap_ml='അഞ്ജലിയുടെ ഐഡിയ, എപ്പിസോഡ് 13: ഐഡിയ ഗ്രാന്റ് ലഭിക്കാൻ യുണീക്ക് ഐഡി എപ്പോഴാണ് വേണ്ടതെന്ന് അറിയാം.\n\nഗ്രാന്റ് വിവരങ്ങൾ അറിയാൻ GRANT എന്ന് കമന്റ് ചെയ്യൂ!',
 cap_en="Anjali's Idea, episode 13: Know when the Unique ID is required to receive the idea grant amount.\n\nComment GRANT to know more about grants!",
 cap_mg='Anjaliyude Idea, episode 13: Idea grant labhikkan unique ID eppozhanu vendathu ennu ariyam.\n\nGRANT enn comment cheyyoo!')

