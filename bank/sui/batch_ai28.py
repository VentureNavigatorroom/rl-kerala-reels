# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud206', 'traditional_innovator', 'B', 'rooftop', 'ടേൺഓവർ 200 കോടി കവിഞ്ഞാൽ DPIIT പോகுമോ?', [('A', 'wide', 'ശ്യാമേ, നമ്മുടെ ടേൺഓവർ വളരെ കൂടിയിട്ടുണ്ട് സുഹൃത്തേ.'), ('V', 'V', 'ആര്യേ, ഇനി DPIIT അംഗീകാരം റദ്ദാകുമോ എന്നാണ് ടെൻഷൻ.'), ('A', 'A', 'ഏതെങ്കിലും വർഷം 200 കോടി കവിഞ്ഞാൽ പ്രശ്നമാണ്.'), ('V', 'wide', 'സ്ഥാപനത്തിന്റെ കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കുക.')],
 'പരിധി കടന്നാൽ\nഅംഗീകാരം നഷ്ടപ്പെടും', topics.CTAS['sui'][0], theme='new',
 cap_ml='സ്ഥാപനത്തിന്റെ ടേൺഓവർ പരിധി കഴിഞ്ഞാൽ എന്ത് സംഭവിക്കും? DPIIT നിയമങ്ങളെക്കുറിച്ച് കൃത്യമായി അറിയൂ. നിങ്ങളുടെ അഭിപ്രായങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='What happens when company turnover exceeds the limit? Know the rules about DPIIT. Share your thoughts below.',
 cap_mg='സ്ഥാപനത്തിന്റെ turnover പരിധി കഴിഞ്ഞാൽ എന്ത് സംഭവിക്കും? DPIIT നിയമങ്ങളെക്കുറിച്ച് കൃത്യമായി അറിയൂ. നിങ്ങളുടെ അഭിപ്രായങ്ങൾ പങ്കുവെക്കൂ.')

desk('uk007', 'tech_founder', 'A', 'DPIIT രജിസ്ട്രേഷൻ കിട്ടിയാൽ\nടാക്സ് ഒഴിവ് തനിയെ വരുമോ?', [('W', 'wide', 'സത്യം പറ, DPIIT സർട്ടിഫിക്കറ്റ് കിട്ടിയാൽ പിന്നെ ടാക്സ് അടയ്ക്കേണ്ടി വരില്ലേ?'), ('K', 'react:shock', 'ഇല്ല. അത് പലരും തെറ്റായി വിചാരിക്കുന്നതാണ്. നീ തന്നെ വേറെ അപേക്ഷിക്കണം.'), ('W', 'close', 'അതെന്താ? സർട്ടിഫിക്കറ്റ് കയ്യിൽ ഉണ്ടല്ലോ, പിന്നെ എന്തിനാ വേറെ അപേക്ഷ?'), ('K', 'panel:docs', 'ഫിലിപ്പ് ചെയ്തത് പോലെ ചെയ്യണം. അവൻ സ്റ്റാർട്ടപ്പ് ഇന്ത്യ അംഗീകാരം ആദ്യം വാങ്ങി.'), ('K', 'panel:office', 'എന്നിട്ട് ഇൻകം ടാക്സ് നിയമത്തിലെ സെക്ഷൻ നൂറ്റിനാൽപത് പ്രകാരം അപേക്ഷിച്ചു.'), ('K', 'panel:approved', 'പ്രത്യേക ബോർഡ് അത് അംഗീകരിച്ചാൽ മാത്രമേ നിനക്ക് ആ ആനുകൂല്യം ലഭിക്കൂ.'), ('K', 'panel:shield', 'ആദ്യ പത്ത് വർഷത്തിൽ മൂന്ന് വർഷം ലാഭത്തിന്മേൽ ടാക്സ് ഇളവ് കിട്ടിയേക്കാം.'), ('W', 'gag:papers', 'എന്റെ ദൈവമേ! ഞാൻ വിചാരിച്ചത് സർട്ടിഫിക്കറ്റ് വന്നാൽ എല്ലാം കഴിഞ്ഞു എന്നാണ്.'), ('K', 'react:laugh', 'അതുകൊണ്ട് ടാക്സ് ഹോളിഡേ വേണമെങ്കിൽ അതിനായി പ്രത്യേകം ശ്രമിക്കണം.')],
 'ടാക്സ് ഇളവ് തനിയെ കിട്ടില്ല\nപ്രത്യേകം അപേക്ഷ നൽകണം', topics.CTAS['sui'][0], example='ഫിലിപ്പ്', theme='faq', opener='rejected',
 cap_ml='DPIIT അംഗീകാരം ലഭിച്ചാലുടൻ ടാക്സ് ഇളവ് ലഭിക്കില്ല. ഇൻകം ടാക്സ് ആക്ട് പ്രകാരം ഇതിനായി പ്രത്യേകം അപേക്ഷ നൽകി അംഗീകാരം നേടണം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en="DPIIT recognition doesn't guarantee a tax holiday automatically. You must apply separately under Section 140 of the IT Act for approval. Want to know more?",
 cap_mg='DPIIT recognition labhichal udan tax ilavu labhikkilla. Income tax act prakaram ithinayi prathyekam apeksha nalki angeekaram nedanam. Ithinekkurichu kooduthal ariyanamo?')
