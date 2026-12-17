# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd177', 'family_money', 'A', 'home', 'കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങി.\nപേപ്പറുകൾ വേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്നും സുഹൃത്തുക്കളിൽ നിന്നും പണം എടുത്തു.'), ('V', 'V', 'സ്നേഹേ, ഇതിന് ഷെയറും കരാറും ഒക്കെ ആവശ്യമുണ്ടോ?'), ('A', 'A', 'തീർച്ചയായും, കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങിയാലും ഷെയറും കരാറും വേണം.'), ('V', 'wide', 'എല്ലാ നിക്ഷേപത്തിനും ഒരേ നിയമമാണ് ബാധകം.')],
 'കരാറുകൾ ഉണ്ടാക്കൂ\nസുരക്ഷിതരായിരിക്കൂ', topics.CTAS['inv'][0], theme='faq',
 cap_ml='കുടുംബാംഗങ്ങളിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ പണം വാങ്ങിയാലും അത് നിക്ഷേപമാണ്. ഷെയറുകളും കൃത്യമായ കരാറുകളും ആവശ്യമാണ്.',
 cap_en='Taking money from family and friends for your business? Shares, agreements, and proper filings are still required just like any investment.',
 cap_mg='Familyyil ninnu panam vangiyalum adhu nkshepamanu. Sharesum agreementum kooduthal aavasyamanu.')

duo('vd178', 'nri_investor', 'A', 'rooftop', 'വിദേശത്തു നിന്ന് നിക്ഷേപം.\nആർബിഐ റിപ്പോർട്ട് വേണം.', [('A', 'wide', 'ശ്യാമേ, ദുബായിൽ നിന്ന് സുഹൃത്ത് പണം അയച്ചു തന്നു.'), ('V', 'V', 'ആര്യേ, ഇതിന് എന്തെങ്കിലും പ്രത്യേക നടപടിക്രമങ്ങൾ ഉണ്ടോ?'), ('A', 'A', 'റിപ്പാർട്ടേഷൻ അടിസ്ഥാനത്തിലുള്ള നിക്ഷേപത്തിന് എഫ് സി ജി പി ആർ നൽകണം.'), ('V', 'wide', 'മുപ്പത് ദിവസത്തിനകം ആർബിഐയെ അറിയിക്കണം.')],
 'കൃത്യസമയത്ത് റിപ്പോർട്ട് ചെയ്യൂ\nപ്രശ്നങ്ങൾ ഒഴിവാക്കൂ', topics.CTAS['inv'][1], theme='new',
 cap_ml='വിദേശ നിക്ഷേപകൻ പണം തരുമ്പോൾ ന്യായവില ഉറപ്പാക്കണം. മുപ്പത് ദിവസത്തിനകം ആർബിഐക്ക് എഫ് സി ജി പി ആർ റിപ്പോർട്ട് ചെയ്യുകയും വേണം.',
 cap_en='NRI or foreign investor funding your company on a repatriation basis? You must report FC-GPR to the RBI within 30 days of share allotment.',
 cap_mg='Foreign investor panam tharumbol fair valuation nokkanam. 30 days akam RBIkkku FC-GPR report cheyyanam.')

duo('vd179', 'angel', 'B', 'library', 'ആഞ്ചൽ ടാക്സ് ഇപ്പോഴുണ്ടോ?\nപുതിയ വർഷത്തെ നിയമം.', [('A', 'wide', 'അനൂപേ, പുതിയ നിക്ഷേപകർക്ക് കമ്പനി ഷെയർ നൽകുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇപ്പോൾ ആഞ്ചൽ ടാക്സ് ബാധകമാണോ?'), ('A', 'A', 'ഇല്ല, രണ്ട് ആയിരത്തി ഇരുപത്തിനാല് ഇരുപത്തിയഞ്ച് മുതൽ ആഞ്ചൽ ടാക്സ് എടുത്തുമാറ്റി.'), ('V', 'wide', 'എല്ലാ നിക്ഷേപകർക്കും ഇത് ബാധകമാണ്.')],
 'നിയമ മാറ്റങ്ങൾ അറിയൂ\nബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകൂ', topics.CTAS['inv'][0], theme='crm',
 cap_ml='ആഞ്ചൽ ടാക്സ് എല്ലാ നിക്ഷേപകർക്കും വേണ്ടി പൂർണ്ണമായി ഒഴിവാക്കിയിട്ടുണ്ട്. പുതിയ സാമ്പത്തിക വർഷം മുതൽ ഇത് ബാധകമാണ്.',
 cap_en='Angel tax has been abolished for all investors starting from the financial year 2024-25. Know the latest tax rules for your startup.',
 cap_mg='Angel tax ella investorskkum vendi ozhivakkittundu. Puthiya financial year muthal ithu badhakamamanu.')

duo('vt180', 'founder_raising', 'A', 'gym', '3 കാര്യം:\nനിക്ഷേപം സ്വീകരിക്കുന്നതിന്.', [('A', 'wide', 'ജസ്റ്റിനേ, ബിസിനസ്സിലേക്ക് പുതിയ നിക്ഷേപം വരുന്നു.'), ('V', 'V', 'റിയാ, ഏതൊക്കെ കാര്യങ്ങൾ ആദ്യം ശ്രദ്ധിക്കണം?'), ('A', 'A', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി ആയിരിക്കണം, ടേം ഷീറ്റ് അറിയണം, പാസ്-ഫോർ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ വളരെ പ്രധാനമാണ്.')],
 'കൃത്യമായ വഴിയിലൂടെ\nനിക്ഷേപം സ്വീകരിക്കൂ', topics.CTAS['inv'][0], theme='tip',
 cap_ml='നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി ആയിരിക്കണം, ടേം ഷീറ്റും പാസ്-ഫോർ രേഖകളും കൃത്യമായി മനസ്സിലാക്കണം.',
 cap_en='Three key things to remember when taking investment: only Pvt Ltd can take equity, understand the term sheet, and follow private placement rules.',
 cap_mg='Moonu karyangal nkshepm svikarikkumbol sradhikkuka. Pvt Ltd company aayirikkanam, term sheet manassilakkanam, PAS-4 follow cheyyannam.')

duo('vd181', 'family_money', 'A', 'classroom', 'കണ്ണൂരിലെ സുഹൃത്തിന്\nഈ റീൽ അയച്ചു കൊടുക്കൂ.', [('A', 'wide', 'ആദർശേ, പങ്കാളിത്ത ബിസിനസ്സിലേക്ക് ആളുകൾ പണം ഇറക്കുന്നു.'), ('V', 'V', 'നിമ്മീ, ഇത് നിയമപരമായി ശരിയാണോ?'), ('A', 'A', 'പങ്കാളിത്ത സ്ഥാപനങ്ങൾക്ക് ഇക്വിറ്റി ഓഹരികൾ നൽകാൻ കഴിയില്ല.'), ('V', 'wide', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി വേണം.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['inv'][1], theme='crm',
 cap_ml='പങ്കാളിത്ത സ്ഥാപനങ്ങൾക്കോ എൽ എൽ പികൾക്കോ ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ കഴിയില്ല. പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഷെയർ നൽകാൻ പറ്റൂ. ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Only a private limited company can take equity investment. Partnerships and LLPs cannot issue shares. Send this reel to a friend starting a business.',
 cap_mg='Partnershipinnu equity nkshepam edukkan pattilla. Pvt Ltd company aayirikkanam. Business thudanguna kootukarannu ee reel ayachu kodukkoo.')

