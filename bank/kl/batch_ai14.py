# kl: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd070', 'new_shop', 'A', 'office', 'ജിഎസ്ടി ഉണ്ടെങ്കിൽ\nഷോപ്സ് ആക്ട് വേണ്ടേ?', [('A', 'wide', 'രാഹുലേ, കടയുടെ GST രജിസ്ട്രേഷൻ എടുത്തു, ഇനി ഷോപ്സ് ആക്ട് വേണമെന്നുണ്ടോ?'), ('V', 'V', 'നേഹ, രണ്ടും രണ്ടല്ലേ, GST എടുത്താൽ മാത്രം പോരേ?'), ('A', 'A', 'പോരാ, വ്യവസായം തുടങ്ങിയാൽ 60 ദിവസത്തിനകം ഷോപ്സ് ആക്ട് എടുക്കണം.'), ('V', 'wide', 'രണ്ടും വേറെ നിയമങ്ങളാണ്, ലൈസൻസ് കൃത്യമായി എടുക്കുക.')],
 'നിയമങ്ങൾ കൃത്യമായി പാലിച്ച്\nബിസിനസ് ചെയ്യൂ', topics.CTAS['kl'][0], theme='crm',
 cap_ml='ജിഎസ്ടി ഉണ്ടെങ്കിലും കേരളത്തിൽ കട നടത്തുന്നവർ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കണം. ബിസിനസ് തുടങ്ങി 60 ദിവസത്തിനുള്ളിൽ അപേക്ഷിക്കണം. നിങ്ങളുടെ കടയുടെ രജിസ്ട്രേഷൻ കഴിഞ്ഞതാണോ?',
 cap_en='Even if you have GST registration, you must register under the Kerala Shops and Commercial Establishments Act within 60 days of starting. Is your shop registered?',
 cap_mg='GST undengilum Keralathil kada nadathunnavar Shops Act registration edukkanam. Business thudangi 60 divasathinnullil apekshikkanam. Ningalude kadayude registration kazhinjathano?')

duo('lcd071', 'salaried_staff_kl', 'B', 'library', 'പ്രൊഫഷണൽ ടാക്സ്\nപരമാവധി തുക എത്ര?', [('A', 'wide', 'അനൂപേ, ജീവനക്കാരുടെ ശമ്പളത്തിൽ നിന്നുള്ള പ്രൊഫഷണൽ ടാക്സ് തുക എങ്ങനെയാണ്?'), ('V', 'V', 'ഗ്രീഷ്മേ, തദ്ദേശ സ്ഥാപനമാണ് പ്രൊഫഷണൽ ടാക്സ് ഈടാക്കുന്നത്.'), ('A', 'A', 'ഒരു വർഷം പരമാവധി എത്ര തുക വരെ പിടിക്കാം?'), ('V', 'wide', 'വർഷത്തിൽ പരമാവധി 2,500 തുക മാത്രമേ ഈടാക്കാൻ പാടുള്ളൂ.')],
 'പ്രൊഫഷണൽ ടാക്സ് പരിധി\nകൃത്യമായി മനസ്സിലാക്കൂ', topics.CTAS['kl'][0], theme='crm',
 cap_ml='തദ്ദേശ സ്വയംഭരണ സ്ഥാപനങ്ങൾ ശേഖരിക്കുന്ന പ്രൊഫഷണൽ ടാക്സ് ഒരു വർഷം പരമാവധി 2,500 തുകയാണ്. തൊഴിലുടമ ഇത് ശമ്പളത്തിൽ നിന്ന് പിടിച്ച് അടയ്ക്കണം. പ്രൊഫഷണൽ ടാക്സിനെക്കുറിച്ച് എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='Professional tax collected by local bodies has a maximum limit of Rs 2,500 per year, deducted by employer. Do you have any questions on professional tax?',
 cap_mg='Thaddesa swayambharana sthapanangal shekharikkunna professional tax oru varsham paramavadhi 2,500 thukayanu. Thozhiludama ithu shambalathil ninnu pidichu adaykkanam. Professional tax-inekkurichu enthengilum samshayamundo?')

duo('lcd072', 'home_office', 'A', 'rooftop', 'ലൈസൻസ് എടുക്കാൻ ഏത്\nപഞ്ചായത്തിലാണ് അപേക്ഷിക്കേണ്ടത്?', [('A', 'wide', 'ശ്യാമേ, കടയുടെ തദ്ദേശ സ്ഥാപന ലൈസൻസ് ഏത് ഓഫീസിലാണ് അപേക്ഷിക്കേണ്ടത്?'), ('V', 'V', 'ആര്യേ, കട സ്ഥിതി ചെയ്യുന്ന സ്ഥലത്തെ പഞ്ചായത്തിലോ നഗരസഭയിലോ അപേക്ഷിക്കണം.'), ('A', 'A', 'നമ്മൾ താമസിക്കുന്ന സ്ഥലത്തെ വിലാസത്തിൽ അപേക്ഷിച്ചാൽ പോരേ?'), ('V', 'wide', 'പോരാ, ബിസിനസ്സ് കേന്ദ്രത്തിന്റെ പരിധിയിലെ തദ്ദേശ സ്ഥാപനത്തിലാണ് നൽകേണ്ടത്.')],
 'ബിസിനസ്സ് കേന്ദ്രത്തിന്റെ\nപരിധിയിൽ അപേക്ഷിക്കൂ', topics.CTAS['kl'][0], theme='faq',
 cap_ml='തദ്ദേശ സ്ഥാപന ലൈസൻസ് അപേക്ഷിക്കേണ്ടത് നിങ്ങൾ താമസിക്കുന്ന സ്ഥലത്തല്ല, നിങ്ങളുടെ കട അല്ലെങ്കിൽ ഓഫീസ് സ്ഥിതി ചെയ്യുന്ന പ്രദേശത്തെ പഞ്ചായത്തിലാണ്. ഈ ലൈസൻസ് കിട്ടിയ ശേഷമാണ് ഷോപ്സ് ആക്ട് അപേക്ഷിക്കേണ്ടത്. ഇതിനെക്കുറിച്ച് കൂടുതൽ സംശയമുണ്ടോ?',
 cap_en='Local-body licences must be applied at the local body where the shop is located, not where you live. Any questions regarding local licences?',
 cap_mg='Thaddesa sthapana licence apekshikkendathu ningal thamasikkunna sthalathalla, ningalude kada allekil office sthithi cheyyunna pradeshuthe panchayathilanu. Ithinkkurichu kooduthal samshayamundo?')

duo('lcd073', 'new_shop', 'A', 'gym', 'ഷോപ്സ് ആക്ട് പുതുക്കൽ\nഎപ്പോൾ ചെയ്യണം?', [('A', 'wide', 'ജസ്റ്റിനേ, ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് പുതുക്കാൻ എന്ന് അപേക്ഷിക്കണം?'), ('V', 'V', 'റിയാ, കാലാവധി തീരുന്നതിന് 30 ദിവസം മുമ്പെങ്കിലും LCAS വഴി അപേക്ഷിക്കണം.'), ('A', 'A', 'നേരത്തെ അപേക്ഷിച്ചാൽ ഓട്ടോമാറ്റിക് പുതുക്കൽ ലഭിക്കുമോ?'), ('V', 'wide', 'അതെ, സമയത്തിന് മുമ്പ് അപേക്ഷിച്ചാൽ പുതുക്കി ലഭിക്കും.')],
 'പുതിയ കട തുടങ്ങിയ\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['kl'][0], theme='crm',
 cap_ml='ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി തീരുന്നതിന് 30 ദിവസം മുമ്പെങ്കിലും LCAS പോർട്ടൽ വഴി പുതുക്കാൻ അപേക്ഷിക്കണം. സർട്ടിഫിക്കറ്റിലെ തീയതി കൃത്യമായി പരിശോധിക്കുക. പുതിയ കട തുടങ്ങിയ നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Apply for Shops Act renewal at least 30 days before expiry online via LCAS. Check the expiry date on your certificate. Send this to a friend who just started a business.',
 cap_mg='Shops Act certificate kalavadhi theerunnathinnu 30 divasam mumbengilum LCAS portal vazhi puthukkan apekshikkanam. Certificate-ile theeyathi krithyamayi parishodikkuka. Puthiya kada thudangiya ningalude suhruthinnu ee video ayachu kodukkoo.')
