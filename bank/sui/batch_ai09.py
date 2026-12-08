# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ud105', 'investor_ready', 'A', 'metro', 'നാല് കാര്യങ്ങൾ ഒരേപോലെയല്ല', [('A', 'wide', 'കിരണേ, അംഗീകാരം കിട്ടിയാൽ ടാക്സ് ഇളവ് ഓട്ടോമാറ്റിക് ആണോ?'), ('V', 'V', 'അഞ്ജലീ, പലരും അങ്ങനെയാണെന്ന് കരുതുന്നുണ്ടല്ലോ.'), ('A', 'A', 'അല്ല, അതൊരു പ്രത്യേക അപേക്ഷ വഴി ബോർഡ് അംഗീകരിക്കണം.'), ('V', 'wide', 'രണ്ടും രണ്ടായാണ് ചെയ്യേണ്ടത്.')],
 'തെറ്റിദ്ധാരണ വേണ്ട\nനിയമങ്ങൾ പഠിക്കൂ', topics.CTAS['sui'][0], theme='crm',
 cap_ml='DPIIT അംഗീകാരം ലഭിച്ചതുകൊണ്ട് മാത്രം ടാക്സ് ഹോളിഡേ ലഭിക്കില്ല. അതിനായി പ്രത്യേകമായി അപേക്ഷ നൽകി ബോർഡിന്റെ അംഗീകാരം നേടേണ്ടതുണ്ട്.',
 cap_en='Getting DPIIT recognition does not automatically give you the tax holiday. It requires a separate board application.',
 cap_mg='DPIIT recognition kittiyathu kondu matrum tax holiday kittilla. Athinayi seperate application nalkanam.')

duo('ud106', 'tech_founder', 'B', 'home', 'സ്വയം സാക്ഷ്യപ്പെടുത്താം നിയമങ്ങൾ', [('A', 'wide', 'അരുണേ, തൊഴിൽ നിയമങ്ങൾ പാലിക്കാൻ വലിയ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'സ്നേഹേ, പരിസ്ഥിതി നിയമങ്ങളും അതുപോലെ തന്നെയാണോ?'), ('A', 'A', 'സ്റ്റാർട്ടപ്പുകൾക്ക് സ്വയം സാക്ഷ്യപ്പെടുത്താനുള്ള സൗകര്യമുണ്ട്.'), ('V', 'wide', 'ഇത് അംഗീകൃത സ്ഥാപനങ്ങൾക്കാണ് ബാധകം.')],
 'സമയം ലാഭിക്കാം\nനിയമങ്ങൾ അറിയൂ', topics.CTAS['sui'][1], theme='new',
 cap_ml='അംഗീകൃത സ്റ്റാർട്ടപ്പുകൾക്ക് തൊഴിൽ, പരിസ്ഥിതി നിയമങ്ങൾ എന്നിവപ്രകാരം സ്വയം സാക്ഷ്യപ്പെടുത്താൻ സാധിക്കും. ഇത് പ്രവർത്തനങ്ങൾ എളുപ്പമാക്കും.',
 cap_en='Recognized startups can self-certify under various labor and environment laws to ease compliance.',
 cap_mg='Recognized startup-ukalku labor and environment laws-il swayam sakshyapettuthu nadathaan sadhikkum.')
