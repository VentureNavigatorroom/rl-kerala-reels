# intern: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ixd057', 'college_letter', 'B', 'office', 'കോളേജിൽ കൊടുക്കാൻ\nഇന്റേൺഷിപ്പ് സർട്ടിഫിക്കറ്റ്\nമാത്രം പോരാ', [('A', 'wide', 'രാഹുലേ, കോളേജിൽ സബ്മിറ്റ് ചെയ്യാൻ സർട്ടിഫിക്കറ്റ് മാത്രം മതിയോ?'), ('V', 'V', 'നേഹ, അത് മാത്രം പോരാ. ഇന്റേൺഷിപ്പ് ലെറ്ററും കൂടെ വേണം.'), ('A', 'A', 'അതിൽ എന്തൊക്കെ കാര്യങ്ങൾ എഴുതണം?'), ('V', 'wide', 'ജോലി സമയം, മെന്ററുടെ പേര്, പഠിക്കുന്ന കാര്യങ്ങൾ എന്നിവ വേണം.')],
 'ലെറ്ററിൽ മെന്ററുടെ പേരും\nപഠിക്കുന്ന കാര്യങ്ങളും വേണം', topics.CTAS['intern'][0], theme='faq',
 cap_ml='കോളേജ് ആവശ്യങ്ങൾക്കായി ഇന്റേൺഷിപ്പ് സർട്ടിഫിക്കറ്റ് മാത്രം നൽകിയാൽ പോരാ. കൃത്യമായ ഇന്റേൺഷിപ്പ് ലെറ്റർ കൂടി നൽകേണ്ടതുണ്ട്. ഇതിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം? താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Just an internship certificate is not enough for college requirements. A proper internship letter is also needed. What should be included in it? Comment below.',
 cap_mg='College aavashyathinu internship certificate mathram pora. Krithyamaya internship letter koodi venam. Ithil enthu venam? Comment cheyyoo.')

duo('ixd058', 'free_labour_trap', 'B', 'metro', 'ആറ് മാസമായി\nഇന്റേൺ ഇപ്പോഴും\nഫ്രീ ലേബർ!', [('A', 'wide', 'കിരണേ, നമ്മുടെ ഇന്റേൺ ആറ് മാസമായി ഫുൾടൈം ജോലി ചെയ്യുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇപ്പോഴും സ്റ്റൈപെൻഡ് ഒന്നും കൊടുക്കുന്നില്ലേ?'), ('A', 'A', 'ഇല്ല, പഠിക്കാൻ വന്നതല്ലേ എന്ന് കരുതി.'), ('V', 'wide', 'ഫുൾടൈം ജോലി ചെയ്യിക്കുമ്പോൾ ശമ്പളം നൽകണം, ഇല്ലെങ്കിൽ പ്രശ്നമാകും.')],
 'ഫുൾടൈം ജോലി ചെയ്യിച്ചാൽ\nകൃത്യമായ ശമ്പളം നൽകണം', topics.CTAS['intern'][0], theme='crm',
 cap_ml='ഇന്റേൺഷിപ്പ് എന്ന പേരിൽ ശമ്പളം നൽകാതെ ജോലി ചെയ്യിക്കുന്നത് നിയമപരമായി തെറ്റാണ്. ജോലിക്ക് അനുസരിച്ചുള്ള വേതനം നൽകണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Getting full-time work done without pay in the name of internship is legally wrong. Pay according to the work. What doubts do you have? Comment and we will make a reel for good questions.',
 cap_mg='Internship enna peril shambalam nalkathe joli cheyyippikkunnath thettaanu. Jolikk anusarichulla vethanam nalkanam. Ningalkku enthu samshayam aanu? Comment cheyyoo.')

duo('ixd060', 'intern_ip', 'A', 'library', 'ഇന്റേൺ ഉണ്ടാക്കിയ\nലോഗോ കമ്പനിക്ക്\nഉപയോഗിക്കാമോ?', [('A', 'wide', 'അനൂപേ, നമ്മുടെ ഡിസൈൻ ഇന്റേൺ ഉണ്ടാക്കിയ ലോഗോ അവൻ എടുത്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ലെറ്ററിൽ വർക്ക് ഓണർഷിപ്പിനെ കുറിച്ച് പറഞ്ഞിരുന്നോ?'), ('A', 'A', 'ഇല്ല, അത് എഴുതാൻ വിട്ടുപോയി.'), ('V', 'wide', 'ഇന്റേൺ ഉണ്ടാക്കുന്ന കാര്യങ്ങളുടെ ഉടമസ്ഥാവകാശം ലെറ്ററിൽ വേണം.')],
 'ഉണ്ടാക്കുന്ന വർക്കിന്റെ\nഉടമസ്ഥാവകാശം ലെറ്ററിൽ വേണം', topics.CTAS['intern'][0], theme='crm',
 cap_ml='ഇന്റേണുകൾ ചെയ്യുന്ന ജോലിയുടെ ഉടമസ്ഥാവകാശം കമ്പനിക്കായിരിക്കണം. ഇത് ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ പ്രത്യേകം എഴുതണം. പുതിയ ഷോപ്പ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ownership of work done by interns should belong to the company. This must be written in the internship letter. Send this to a friend starting a new shop.',
 cap_mg='Interns cheyyunna joliyude udamasthavakasam companykku aayirikkanam. Ithu letteril ezhuthanam. Puthiya shop thudangunna koottukaaranu ithu ayachu kodukkoo.')

duo('ixt061', 'student_interns', 'A', 'classroom', '3 കാര്യം:\nഇന്റേൺഷിപ്പ് ലെറ്ററിൽ\nഉണ്ടാവേണ്ടത്', [('A', 'wide', 'ആദർശേ, ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ എന്തൊക്കെയാണ് എഴുതേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, പഠന പ്ലാൻ, സമയം, മെന്റർ എന്നിവ നിർബന്ധമാണ്.'), ('A', 'A', 'സ്റ്റൈപെൻഡ് ഉണ്ടെങ്കിൽ അത് എഴുതണോ?'), ('V', 'wide', 'അതെ, സ്റ്റൈപെൻഡും കോൺഫിഡൻഷ്യാലിറ്റി കാര്യങ്ങളും വേണം.')],
 'മെന്ററും പഠന പ്ലാനും\nലെറ്ററിൽ ഉറപ്പാക്കുക', topics.CTAS['intern'][0], theme='tip',
 cap_ml='ഒരു നല്ല ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ പഠന പ്ലാൻ, സമയം, മെന്റർ എന്നിവ കൃത്യമായി രേഖപ്പെടുത്തണം. ഇത് ഇന്റേണിനും കമ്പനിക്കും ഒരുപോലെ നല്ലതാണ്. നിങ്ങൾക്ക് ഇതിൽ സംശയമുണ്ടോ?',
 cap_en='A good internship letter should clearly state the learning plan, duration, and mentor. This is good for both the intern and the company. Do you have doubts about this?',
 cap_mg='Oru nalla internship letteril learning plan, samayam, mentor ennivayundaakanam. Ithu ellavarkkum nallathaanu. Ningalkku samshayam undo?')

duo('ixd062', 'apprentice_trade', 'B', 'beach', 'അപ്രന്റിസിന്\nസ്റ്റൈപെൻഡ് നൽകാൻ\nസർക്കാർ സഹായം', [('A', 'wide', 'നിഖിലേ, അപ്രന്റിസിന് സ്റ്റൈപെൻഡ് നൽകാൻ സർക്കാരിന്റെ സഹായം ഉണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, NAPS പദ്ധതി പ്രകാരം 25 ശതമാനം സർക്കാർ നൽകും.'), ('A', 'A', 'ഇത് നേരിട്ട് അപ്രന്റിസിന് കിട്ടുമോ?'), ('V', 'wide', 'അതെ, ഗവൺമെന്റ് വിഹിതം നേരിട്ട് അവരുടെ അക്കൗണ്ടിലേക്ക് എത്തും.')],
 'NAPS വഴി സ്റ്റൈപെൻഡിന്\nസർക്കാർ സഹായം ലഭിക്കും', topics.CTAS['intern'][1], theme='new',
 cap_ml='NAPS പദ്ധതി പ്രകാരം അപ്രന്റിസുകൾക്ക് നൽകുന്ന സ്റ്റൈപെൻഡിന്റെ ഒരു ഭാഗം സർക്കാർ നേരിട്ട് നൽകുന്നു. ഇത് ചെറുകിട ബിസിനസ്സുകൾക്ക് വലിയ സഹായമാണ്. കൂടുതൽ അറിയണോ?',
 cap_en='Under the NAPS scheme, the government directly pays a portion of the stipend to apprentices. This is a great help for small businesses. Want to know more?',
 cap_mg='NAPS scheme vazhi stipendinte oru bhagam sarkar nalkunnu. Ithu cherya businessukalkku sahayam aanu. Kooduthal ariyanamo?')

duo('ixd063', 'student_interns', 'A', 'home', 'പത്ത് ഇന്റേൺ\nമാത്രമുള്ള കമ്പനിയിൽ\nപോഷ് വേണോ?', [('A', 'wide', 'അരുണേ, പത്ത് ഇന്റേൺസ് മാത്രമുള്ള ഓഫീസിൽ POSH കമ്മിറ്റി വേണോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, ഇന്റേണുകളെയും പത്ത് പേരുടെ കണക്കിൽ കൂട്ടണം.'), ('A', 'A', 'അപ്പോൾ ഇന്റേണൽ കമ്മിറ്റി നിർബന്ധമാണോ?'), ('V', 'wide', 'പത്ത് പേർ തികഞ്ഞാൽ ഇന്റേണൽ കമ്മിറ്റി ഉറപ്പായും വേണം.')],
 'ഇന്റേണുകളെയും\nപോഷ് ലിസ്റ്റിൽ കൂട്ടണം', topics.CTAS['intern'][0], theme='faq',
 cap_ml='പത്ത് പേരിൽ കൂടുതൽ ആളുകൾ ഉള്ള സ്ഥാപനങ്ങളിൽ POSH കമ്മിറ്റി നിർബന്ധമാണ്. ഇതിൽ ഇന്റേണുകളെയും ഉൾപ്പെടുത്തണം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='A POSH committee is mandatory for establishments with more than ten people. Interns must be included in this count. Spread this information.',
 cap_mg='Pathu peril kooduthal aalukalulla sthapanangalil POSH committee venam. Ithil internsineyum koottanam. Ee vivaram mattullavaril ethikkoo.')

