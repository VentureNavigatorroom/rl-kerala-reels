# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd068', 'mvp_builder', 'A', 'office', 'ആപ്പ് ഉണ്ടാക്കും മുൻപ്\nപണം തരുമോ എന്ന് നോക്കൂ', [('A', 'wide', 'രാഹുലേ, ആപ്പ് ഉണ്ടാക്കാൻ ലക്ഷങ്ങൾ മുടക്കണോ?'), ('V', 'V', 'നേഹ, പിന്നെ എങ്ങനെ കസ്റ്റമറെ കണ്ടുപിടിക്കും?'), ('A', 'A', 'ആദ്യം ലാൻഡിംഗ് പേജിൽ പ്രീ-ഓർഡർ എടുക്കൂ.'), ('V', 'wide', 'പണം തന്നാൽ മാത്രം അടുത്ത പടിയിലേക്ക് കടക്കൂ.')],
 'യഥാർത്ഥ പണമാണ്\nഏറ്റവും വലിയ തെളിവ്', topics.CTAS['lean'][0], theme='crm',
 cap_ml='ആപ്പ് ഉണ്ടാക്കുന്നതിന് മുൻപ് പ്രീ-ഓർഡർ എടുത്തു നോക്കൂ. കസ്റ്റമർ പണം തരുന്നുണ്ടോ എന്ന് ഉറപ്പിക്കാൻ ഇത് സഹായിക്കും. ഈ വീഡിയോ നിങ്ങളുടെ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Test pre-orders before building your app to confirm real demand. Send this reel to a friend who is starting a business.',
 cap_mg='App undakkunathinu munpu pre-order eduthu nokku. Customer panam tharunundu ennu urappikkan ithu sahayamakkum. ee video nide business thudanguna suhruthinu ayachu kodukku.')

duo('lnd069', 'preorder_test', 'B', 'library', 'പ്രീ-ഓർഡർ എടുത്താൽ\nറീഫണ്ട് വ്യവസ്ഥ വേണം', [('A', 'wide', 'അനൂപേ, മുൻകൂട്ടി പണം വാങ്ങുമ്പോൾ പ്രശ്നമാകില്ലേ?'), ('V', 'V', 'ഗ്രീഷ്മേ, എങ്ങനെയാണ് ഇത് ശരിയാക്കേണ്ടത്?'), ('A', 'A', 'വ്യക്തമായ റീഫണ്ട് വ്യവസ്ഥയും തീയതിയും വെക്കണം.'), ('V', 'wide', 'വിശ്വാസ്യതയാണ് ബിസിനസിന്റെ ഏറ്റവും വലിയ മുതൽക്കൂട്ടും.')],
 'വ്യക്തമായ റീഫണ്ട് വ്യവസ്ഥ\nഎപ്പോഴും കൂടെയുണ്ടാകണം', topics.CTAS['lean'][1], theme='faq',
 cap_ml='മുൻകൂട്ടി പണം വാങ്ങുമ്പോൾ കൃത്യമായ റീഫണ്ട് വ്യവസ്ഥകൾ വെക്കാൻ ശ്രദ്ധിക്കുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Make sure to keep clear refund terms when taking pre-orders. Share this with your business circle.',
 cap_mg='Munkooti panam vangumbol kruthyamaya refund vyavasthakal vekkan shraddhikkuka. ee vivaram nide business kootukarilekku ethikku.')

duo('lnd070', 'pivot_point', 'B', 'rooftop', 'ടെസ്റ്റ് പാളിയാൽ\nഎല്ലാം മാറ്റേണ്ടതില്ല', [('A', 'wide', 'ശ്യാമേ, ഒരു ടെസ്റ്റ് പരാജയപ്പെട്ടാൽ ബിസിനസ് പൂട്ടണോ?'), ('V', 'V', 'ആര്യേ, പിന്നെ എന്ത് ചെയ്യണം?'), ('A', 'A', 'ഒരു കാര്യം മാത്രം മാറ്റി വീണ്ടും ടെസ്റ്റ് ചെയ്യൂ.'), ('V', 'wide', 'മാറ്റങ്ങൾ വരുത്തി വിജയം കണ്ടെത്താൻ ശ്രമിക്കൂ.')],
 'ചെറിയ മാറ്റങ്ങൾ നൽകും\nവലിയ വിജയത്തിന്റെ വഴി', topics.CTAS['lean'][0], theme='new',
 cap_ml='ടെസ്റ്റ് പരാജയപ്പെട്ടാൽ ഉടൻ എല്ലാം ഉപേക്ഷിക്കാതെ ചെറിയ മാറ്റങ്ങൾ പരീക്ഷിക്കുക. ഈ വീഡിയോ ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do not give up everything if a test fails; try changing one thing. Send this video to a friend.',
 cap_mg='Test parajayappettal udan ellam upekshikathe cheriya mattangal pareekshikkuka. ee video oru suhruthinu ayachu kodukku.')

duo('lnd073', 'mvp_builder', 'A', 'hospital', 'വിജയം ഉറപ്പാക്കാൻ\nപാസ് മാർക്ക് വെക്കൂ', [('A', 'wide', 'ജോസഫേ, ടെസ്റ്റ് വിജയിച്ചോ എന്ന് എങ്ങനെ അറിയാം?'), ('V', 'V', 'ലക്ഷ്മീ, നമ്മൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'തുടங்கு മുൻപ് തന്നെ പാസ് മാർക്ക് തീരുമാനിക്കൂ.'), ('V', 'wide', 'ലക്ഷ്യം കണ്ടാൽ മാത്രം അടുത്ത ഘട്ടത്തിലേക്ക് പോകൂ.')],
 'വ്യക്തമായ ലക്ഷ്യത്തോടെ\nമാത്രം മുന്നോട്ട് പോവുക', topics.CTAS['lean'][1], theme='new',
 cap_ml='ഏത് പരീക്ഷണത്തിനും മുൻപ് പാസ് മാർക്ക് നിശ്ചയിക്കുക. ഈ വിവരം ബിസിനസ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Set a pass mark before every test. Share this information with your business circle.',
 cap_mg='Ethu pareekshanathinum munpu pass mark nishchayikkuka. ee vivaram business plan cheyyuna kootukarilekku ethikku.')
