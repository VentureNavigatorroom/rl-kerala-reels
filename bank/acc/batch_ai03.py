# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('acd026', 'nil_filer', 'A', 'office', 'വിൽപന ഇല്ലെങ്കിലും GST റിട്ടേൺ വേണം', [('A', 'wide', 'രാഹുലേ, വിൽപന ഒന്നും ഇല്ലല്ലോ, പിന്നെ എന്തിനാ റിട്ടേൺ?'), ('V', 'V', 'നേഹ, പൂജ്യം ആണെങ്കിലും ഫയൽ ചെയ്യേണ്ടേ?'), ('A', 'A', 'വിൽപന ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നൽകണം.'), ('V', 'wide', 'മറന്നാൽ പോർട്ടൽ ബ്ലോക്കാകാൻ സാധ്യതയുണ്ട്.')],
 'വിൽപന ഇല്ലെങ്കിലും\nറിട്ടേൺ മുടക്കരുത്', topics.CTAS['acc'][1], theme='faq',
 cap_ml='വിൽപന ഒന്നും നടക്കാത്ത മാസങ്ങളിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ട്. ഇത് ചെയ്യാതിരുന്നാൽ പിന്നീട് പോർട്ടൽ ബ്ലോക്കാകാം. നിങ്ങളുടെ അക്കൗണ്ട്സ് കാര്യങ്ങൾ കൃത്യമായി ചെയ്യാറുണ്ടോ?',
 cap_en='GST returns must be filed even if there are no sales during the month. Failing to do so can block your portal access later.',
 cap_mg='Vilpana illenkilum GST return nilkendi varum. Portal block akathirikkan ithu sradhikkuka.')

duo('acd027', 'small_trader_acc', 'B', 'home', 'കടയിൽ കയറുന്ന എല്ലാ പണവും കണക്കിൽ വേണം', [('A', 'wide', 'അരുണേ, ചെറിയ കച്ചവടമല്ലേ, എല്ലാ ക്യാഷും കണക്കിൽ വേണോ?'), ('V', 'V', 'സ്നേഹേ, പിന്നില്ലാതെ, ഓരോ ചെറിയ വരവും അക്കൗണ്ടിൽ വേണം.'), ('A', 'A', 'കൈയിൽ കിട്ടുന്ന ഓരോ രസീതും അക്കൗണ്ടിൽ കയറ്റണം.'), ('V', 'wide', 'കണക്ക് കൃത്യമായാൽ പിന്നീട് ടെൻഷൻ വേണ്ട.')],
 'ചെറിയ വരവുകളും\nകണക്കിൽ എഴുതുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='കടയിലെ ചെറിയ ഇടപാടുകൾ പോലും അക്കൗണ്ടിൽ കൃത്യമായി രേഖപ്പെടുത്തണം. ഇത് ബിസിനസ് സുതാര്യമാക്കാൻ സഹായിക്കും. നിങ്ങളുടെ കടയിലെ കണക്കുകൾ എങ്ങനെയാണ് സൂക്ഷിക്കുന്നത്?',
 cap_en='Every small receipt and cash flow must enter your business books to maintain clear and accurate accounts.',
 cap_mg='Kadayile cheriya edapadukalum accounts-il ezhuthanam. Kanakku kooduthal clear aakki vekkuka.')

duo('acd029', 'new_company_acc', 'A', 'metro', 'GSTR-1 ലേയും 3B-യേയും കുറിച്ച് അറിയാമോ', [('A', 'wide', 'കിരണേ, ജി.എസ്.ടിയിൽ രണ്ട് പ്രധാന റിട്ടേണുകൾ ഉണ്ടല്ലോ.'), ('V', 'V', 'അഞ്ജലീ, ഇവ രണ്ടും തമ്മിൽ എന്താണ് വ്യത്യാസം?'), ('A', 'A', 'സെയിൽസ് വിവരങ്ങൾ GSTR-1-ൽ ആണ് നൽകേണ്ടത്.'), ('V', 'wide', 'GSTR-3B വഴി ടാക്സ് അടയ്ക്കുകയും ചെയ്യാം.')],
 'ജി.എസ്.ടി റിട്ടേണുകൾ\nകൃത്യമായി മനസ്സിലാക്കുക', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി ഫയൽ ചെയ്യുമ്പോൾ GSTR-1, GSTR-3B എന്നിവയുടെ വ്യത്യാസം അറിഞ്ഞിരിക്കണം. സെയിൽസ് വിവരങ്ങളും ടാക്സ് അടയ്ക്കുന്നതും എങ്ങനെയെന്ന് നോക്കാം. നിങ്ങളുടെ ജി.എസ്.ടി റിട്ടേണുകൾ ആര് ചെയ്യാനാണ് ഏൽപ്പിച്ചിരിക്കുന്നത്?',
 cap_en='Understand the difference between GSTR-1 for sales details and GSTR-3B for tax payment.',
 cap_mg='GSTR-1, GSTR-3B enna randu returns-ne kurichu clear aayi manassilakkuka.')

duo('acd030', 'freelancer_itr', 'B', 'library', 'പുതിയ ഇൻകം ടാക്സ് നിയമം വന്നു', [('A', 'wide', 'അനൂപേ, പഴയ സെക്ഷൻ നമ്പറുകൾ അല്ലല്ലോ ഇപ്പോൾ.'), ('V', 'V', 'ഗ്രീഷ്മേ, ആദായ നികുതി നിയമം മാറിയോ?'), ('A', 'A', 'ഇൻകം-ടാക്സ് ആക്ട് മാറിയിട്ടുണ്ട്.'), ('V', 'wide', 'ഇനി മുതൽ ടാക്സ് ഇയർ എന്നാണ് പറയുന്നത്.')],
 'പുതിയ നിയമങ്ങൾ\nമനസ്സിലാക്കി മുന്നോട്ട് പോവുക', topics.CTAS['acc'][0], theme='new',
 cap_ml='പുതിയ ആദായ നികുതി നിയമപ്രകാരം പല മാറ്റങ്ങളും വന്നിട്ടുണ്ട്. സെക്ഷൻ നമ്പറുകളും ടാക്സ് ഇയർ എന്ന പുതിയ രീതിയും അറിഞ്ഞിരിക്കുക. നിങ്ങളുടെ ഐ.ടി.ആർ ഫയൽ ചെയ്യാറുണ്ടോ?',
 cap_en='The new Income-tax Act has replaced the older framework with updated sections and terminology.',
 cap_mg='Puthiya income tax niyamam vanthathode mattangal vannittundu. ITR file cheyyubol ithu sradhikkuka.')

duo('acd031', 'small_trader_acc', 'A', 'office', 'ജി.എസ്.ടി റേറ്റ് മാറിയത് ശ്രദ്ധിച്ചോ', [('A', 'wide', 'രാഹുലേ, പഴയ ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയറിലെ റേറ്റ് തന്നെയാണോ?'), ('V', 'V', 'നേഹ, അല്ല, ജി.എസ്.ടി നിരക്കുകൾ മാറിയിട്ടുണ്ട്.'), ('A', 'A', 'പുതിയ നിരക്കുകൾ അനുസരിച്ച് ബിൽ ചെയ്യണം.'), ('V', 'wide', 'അല്ലെങ്കിൽ പിന്നീട് നോട്ടീസ് വരാം.')],
 'ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയർ\nപുതിയ നിരക്കിലേക്ക് മാറ്റുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ജി.എസ്.ടി നിരക്കുകൾ മാറിയതിന് ശേഷം നിങ്ങളുടെ ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയർ അപ്ഡേറ്റ് ചെയ്തിട്ടുണ്ടോ എന്ന് പരിശോധിക്കുക. ഇത് തെറ്റുകൾ ഒഴിവാക്കാൻ സഹായിക്കും. ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ensure your billing software reflects the updated GST rates to prevent errors and notices.',
 cap_mg='GST rates mariyappol billing software update cheythu ennurappu varuthuka. Ithu puthiri thudangunna kootukaranu ayachu kodukkuka.')
