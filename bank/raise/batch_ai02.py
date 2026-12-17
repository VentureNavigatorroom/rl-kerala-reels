# raise: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rzd028', 'preseed_mvp', 'A', 'office', 'ആദ്യ ഫണ്ട് \nഎങ്ങനെ നേടാം?', [('A', 'wide', 'രാഹുലേ, ആദ്യം ബൂട്ട്സ്ട്രാപ്പിംഗ് വഴി സ്വന്തം പണം ഉപയോഗിച്ച് കമ്പനി വളർത്തുക.'), ('V', 'V', 'നേഹ, അതിന് ശേഷം ഫ്രണ്ട്സ് ആൻഡ് ഫാമിലി വഴി പണം കണ്ടെത്താമോ?'), ('A', 'A', 'അതെ, എന്നാൽ അത് ഷെയർ ആയിട്ടോ ലോൺ ആയിട്ടോ രേഖാമൂലം എഴുതി വെക്കണം.'), ('V', 'wide', 'കൈയടി മാത്രമല്ല, കൃത്യമായ പേപ്പറുകളും പ്രധാനം.')],
 'കരാർ ഇല്ലാതെ \nപണം വാങ്ങരുത്', topics.CTAS['raise'][0], theme='faq',
 cap_ml='ബിസിനസ് വളർത്താൻ ആദ്യ ഫണ്ട് കണ്ടെത്തുന്നത് എങ്ങനെയെന്ന് നോക്കാം. ബൂട്ട്സ്ട്രാപ്പിംഗ് മുതൽ സുഹൃത്തുക്കളുടെ സഹായം വരെ എങ്ങനെ കൃത്യമായി രേഖപ്പെടുത്താം? ഈ വീഡിയോ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how to secure early funding for your business through bootstrapping and structured agreements. Send this to a friend who needs to see it.',
 cap_mg='Bootstrapping mutal aadyam fund kandethuka. Ee reel koottukarkku ayachu kodukkoo.')

duo('rzd030', 'late_founder', 'B', 'rooftop', 'ഡെക്കിലെ തുകയും \nകോളിലെ തുകയും?', [('A', 'wide', 'ശ്യാമേ, പിച്ച് ഡെക്കിൽ ഒരു തുകയും ഇൻവെസ്റ്റർ മീറ്റിംഗിൽ മറ്റൊരു തുകയും പറഞ്ഞാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ആര്യേ, ഇൻവെസ്റ്റർമാർക്ക് വിശ്വാസം നഷ്ടപ്പെടും.'), ('A', 'A', 'എല്ലാ സ്ഥലത്തും ഒരേ കണക്കുകൾ തന്നെ കാണിക്കുക.'), ('V', 'wide', 'വ്യക്തതയാണ് ബിസിനസിന്റെ വിജയം.')],
 'സ്ഥിരതയാണ് \nഏറ്റവും പ്രധാനം', topics.CTAS['raise'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർമാരുടെ മുന്നിൽ അവതരിപ്പിക്കുമ്പോൾ കണക്കുകളിൽ എപ്പോഴും കൃത്യത പാലിക്കുക. ഈ പ്രധാന വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Consistency in your pitch deck and financial numbers builds investor trust. Share this with fellow founders.',
 cap_mg='Pitch deck-ilum call-ilum kanakkukal onnayi nikkuka. Ee reel share cheyyoo.')

duo('rzd031', 'marketplace_raise', 'A', 'home', 'ഷെയർ കൊടുക്കാതെ \nപണം കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, ഷെയറുകൾ നൽകാൻ താല്പര്യമില്ലെങ്കിൽ വെഞ്ച്വർ ഡെറ്റ് ഉപയോഗിക്കാമോ?'), ('V', 'V', 'സ്നേഹേ, അതൊരുതരം ലോൺ ആണ്, പക്ഷേ നിക്ഷേപകർക്ക് ഓഹരി നൽകേണ്ടി വരില്ല.'), ('A', 'A', 'വരുമാനത്തിന്റെ അടിസ്ഥാനത്തിലുള്ള ഫിനാൻസിംഗ് വഴികളും ലഭ്യമാണ്.'), ('V', 'wide', 'സ്ഥാപനത്തിന്റെ വളർച്ചയ്ക്ക് അനുസരിച്ച് തെരഞ്ഞെടുക്കുക.')],
 'ഓഹരി നഷ്ടപ്പെടാതെ \nവളർച്ച നേടാം', topics.CTAS['raise'][1], theme='faq',
 cap_ml='ഓഹരികൾ നൽകാതെ ബിസിനസിലേക്ക് ഫണ്ട് കണ്ടെത്താൻ വെഞ്ച്വർ ഡെറ്റ് എങ്ങനെ സഹായിക്കുമെന്ന് മനസ്സിലാക്കാം.',
 cap_en='Explore how venture debt can help you raise funds without diluting your equity shares.',
 cap_mg='Venture debt upayogichu share kodukkathe panam kandetham. Details arinjiddu thudanguka.')

duo('rzt032', 'angel_round', 'B', 'metro', '3 കാര്യം: \nഫണ്ട് റൈസിംഗ് തെറ്റുകൾ', [('A', 'wide', 'കിരണേ, നിശ്ചിത ലാഭം ഉറപ്പ് നൽകി നിക്ഷേപം സ്വീകരിക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, ഇക്വിറ്റി നിക്ഷേപകർ റിസ്ക് പങ്കിടുകയാണ് ചെയ്യുന്നത്.'), ('A', 'A', 'നിശ്ചിത ലാഭം വാഗ്ദാനം ചെയ്താൽ അത് നിയമപരമായി മാറും.'), ('V', 'wide', 'വ്യക്തതയോടെ മാത്രം നിക്ഷേപങ്ങൾ സ്വീകരിക്കുക.')],
 'ഉറപ്പുകൾ നൽകി \nഅപകടത്തിലാകരുത്', topics.CTAS['raise'][0], theme='tip',
 cap_ml='ഫണ്ട് റൈസിംഗ് വേളയിൽ ഒഴിവാക്കേണ്ട പ്രധാന മൂന്ന് കാര്യങ്ങൾ അറിയാം. ഈ അറിവ് സുഹൃത്തുക്കളുമായി പങ്കുവെക്കൂ.',
 cap_en='Three critical mistakes to avoid during startup fundraising. Share this helpful tip with your network.',
 cap_mg='Fundraising-il ottum cheyyakkatha moovaru karyangal arinjirikkuka. Ee tip share cheyyoo.')

duo('rzd033', 'preseed_mvp', 'A', 'classroom', 'വിദേശ നിക്ഷേപകൻ \nപണം തരുമ്പോൾ?', [('A', 'wide', 'ആദർശേ, വിദേശത്തുനിന്ന് നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ ഫെമ നിയമങ്ങൾ ബാധകമാണോ?'), ('V', 'V', 'നിമ്മീ, തീർച്ചയായും, ഫെമ വിലനിർണ്ണയ മാനദണ്ഡങ്ങളും ആർബിഐയുടെ എഫ്സി ജിപിആർ ഫയലിംഗും ചെയ്യണം.'), ('A', 'A', 'മുപ്പത് ദിവസത്തിനുള്ളിൽ ഈ നടപടികൾ പൂർത്തിയാക്കണം.'), ('V', 'wide', 'നിയമപരമായ എല്ലാ രേഖകളും കൃത്യമായി സൂക്ഷിക്കുക.')],
 'റിസർവ് ബാങ്ക് \nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['raise'][1], theme='crm',
 cap_ml='വിദേശ നിക്ഷേപങ്ങൾ സ്വീകരിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട ഫെമ ചട്ടങ്ങളെക്കുറിച്ച് അറിയുക.',
 cap_en='Important FEMA guidelines and RBI compliance rules when receiving investments from foreign nationals.',
 cap_mg='Videha naksheparil ninnu panam vangumbol FEMA rules palikkanam. Comment cheyyoo.')

duo('rzd034', 'community_first', 'A', 'gym', 'മാർക്കറ്റ് സൈസ് \nഎങ്ങനെ കാണിക്കണം?', [('A', 'wide', 'ജസ്റ്റിനേ, ഒരു വലിയ വ്യവസായത്തിന്റെ ഒരു ശതമാനം ഞങ്ങൾ പിടിച്ചെടുക്കും എന്ന് പറഞ്ഞാൽ പോരാേ?'), ('V', 'V', 'റിയാ, ഇല്ല, കസ്റ്റമർമാരുടെ എണ്ണം താഴെ നിന്ന് മുകളിലേക്ക് കൃത്യമായി കണക്കാക്കണം.'), ('A', 'A', 'യഥാർത്ഥ കസ്റ്റമർമാരെ കണ്ടെത്തുന്നത് നിക്ഷേപകർക്ക് വിശ്വാസം നൽകും.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ മാത്രം അവതരിപ്പിക്കുക.')],
 'യഥാർത്ഥ കണക്കുകൾ \nമാത്രം പറയുക', topics.CTAS['raise'][0], theme='faq',
 cap_ml='പിച്ച് ഡെക്കിൽ മാർക്കറ്റ് സൈസ് കാണിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ അറിവ് ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to calculate and present realistic market size to investors. Send this to a friend starting a business.',
 cap_mg='Market size kanikkumbol bottom-up count upayogikkuka. Ee reel friend-inu ayachu kodukkoo.')

