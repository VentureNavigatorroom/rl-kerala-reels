# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd186', 'small_trader_acc', 'A', 'library', 'കണക്കുപുസ്തകത്തിൽ\nഎല്ലാ ബില്ലുകളും\nസൂക്ഷിക്കാറുണ്ടോ?', [('A', 'wide', 'അനൂപേ, ചെറിയ രസീതുകൾ നമ്മൾ കളയാറുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതെല്ലാം കണക്കിൽ വേണോ?'), ('A', 'A', 'വരുന്നതും പോകുന്നതുമായ ഓരോ രേഖയും വേണം.'), ('V', 'wide', 'കണക്കിലെ ചെറിയ പിഴവ് പോലും പ്രശ്നമാകും.')],
 'ഓരോ രസീതും\nകണക്കുപുസ്തകത്തിൽ വേണം.', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ബിസിനസിലെ ചെറിയ ബില്ലുകൾ പോലും കണക്കുപുസ്തകത്തിൽ സൂക്ഷിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. ഈ വിവരം നിങ്ങളുടെ കച്ചവടക്കാരനായ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Every single receipt matters in your books. Share this with your merchant friend.',
 cap_mg='Small billsyum kanakkupusthakathil sookshikkuka. ee vivaram kadekaraya koottukarakku ayachu kodukkoo.')

duo('acd187', 'notice_holder', 'B', 'rooftop', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ\nപോർട്ടൽ ബ്ലോക്ക്\nആകുന്നത് എപ്പോൾ?', [('A', 'wide', 'ശ്യാമേ, പഴയ റിട്ടേണുകൾ ബാക്കി കിടപ്പുണ്ട്.'), ('V', 'V', 'ആര്യേ, ഇനി എപ്പോൾ വേണമെങ്കിലും ഫയൽ ചെയ്യാം?'), ('A', 'A', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ആകും.'), ('V', 'wide', 'സമയബന്ധിതമായി കണക്കുകൾ തീർക്കുക.')],
 'വൈകിയാൽ പിന്നെ\nപോർട്ടൽ തുറക്കില്ല.', topics.CTAS['acc'][1], theme='new',
 cap_ml='മൂന്ന് വർഷം കഴിഞ്ഞാൽ ജി.എസ്.ടി പോർട്ടൽ വഴി റിട്ടേൺ ഫയൽ ചെയ്യാൻ സാധിക്കില്ല. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='The portal blocks returns after three years have passed. Share this with your business friend.',
 cap_mg='Moonu varsham kazhinjal portal block akum. ee vivaram business cheyyunna koottukarakku ayachu kodukkoo.')

duo('acd188', 'small_trader_acc', 'B', 'classroom', 'GSTR-1 ഉം 3B ഉം\nരണ്ടും ഒന്നാണോ?', [('A', 'wide', 'ആദർശേ, രണ്ട് റിട്ടേണുകൾ നൽകേണ്ടി വരുന്നുണ്ട്.'), ('V', 'V', 'നിമ്മീ, ഇത് രണ്ടും വെവ്വേറെയാണോ?'), ('A', 'A', 'സെയിൽസും ടാക്സ് ഒടുക്കലും വെവ്വേറെയാണ്.'), ('V', 'wide', 'ഒന്നിലെ തെറ്റ് മറ്റതിനെ ബാധിക്കും.')],
 'കണക്കുകൾ തമ്മിൽ\nപൊരുത്തം വേണം.', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി റിട്ടേണുകളായ GSTR-1 ഉം GSTR-3B ഉം തമ്മിലുള്ള വ്യത്യാസം എന്താണെന്ന് നോക്കാം. ഈ വിവരം നിങ്ങളുടെ കച്ചവടക്കാരനായ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Are GSTR-1 and GSTR-3B the same? Share this with your merchant friend.',
 cap_mg='GSTR-1 um 3B um onnanoda? ee vivaram kadekaraya koottukarakku ayachu kodukkoo.')

duo('acd189', 'new_company_acc', 'A', 'hospital', 'പുതിയ ഇൻകം ടാക്സ്\nആക്ട് വന്നത്\nഎപ്പോഴാണ്?', [('A', 'wide', 'ജോസഫേ, പഴയ നിയമങ്ങൾ മാറി പുതിയത് വന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ഇനി സെക്ഷൻ നമ്പറുകൾ മാറുമോ?'), ('A', 'A', 'വരുമാന കണക്കുകൾ പുതിയ നിയമപ്രകാരമാണ്.'), ('V', 'wide', 'മാറ്റങ്ങൾ അറിഞ്ഞ് പ്രവർത്തിക്കുക.')],
 'പുതിയ നിയമങ്ങൾ\nകൃത്യമായി പാലിക്കുക.', topics.CTAS['acc'][0], theme='new',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് നിയമപ്രകാരമാണ് ഇനി കാര്യങ്ങൾ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='The new Income Tax Act brings changes to compliance. Share this with your business friend.',
 cap_mg='Puthiya income tax act vannath eppozhanu? ee vivaram business cheyyunna koottukarakku ayachu kodukkoo.')
