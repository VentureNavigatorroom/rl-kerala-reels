# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd211', 'online_seller', 'B', 'office', 'ആമസോണിൽ വിൽക്കാൻ ജി.എസ്.ടി വേണോ?', [('A', 'wide', 'രാഹുലേ, ആമസോണിൽ ചെറിയ കച്ചവടം തുടങ്ങാൻ നോക്കുകയാണ്.'), ('V', 'V', 'നേഹ, ആദ്യം തന്നെ ജി.എസ്.ടി എടുക്കണമെന്നാണോ നിയമം?'), ('A', 'A', 'കേരളത്തിനകത്ത് മാത്രമാണെങ്കിൽ പാൻ നമ്പർ മതിയാകും.'), ('V', 'wide', 'ഓൺലൈൻ വിൽപ്പനയ്ക്ക് ഈ ഒരു ഇളവുണ്ട്.')],
 'ഓൺലൈൻ വിൽപ്പനയിൽ\nശ്രദ്ധിക്കുക', topics.CTAS['gst'][0], theme='faq',
 cap_ml='ആമസോണിൽ ഓൺലൈൻ വഴി ഉൽപ്പന്നങ്ങൾ വിൽക്കുമ്പോൾ ജി.എസ്.ടി രജിസ്ട്രേഷൻ എപ്പോൾ വേണം? കേരളത്തിനകത്ത് മാത്രം വിൽക്കുന്ന ചെറിയ വിൽപ്പനക്കാർക്ക് ഇതിൽ എന്ത് ഇളവാണ് ഉള്ളത്? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='When is GST mandatory for selling on online marketplaces like Amazon? What is the PAN enrolment exception for sellers operating only within Kerala? Drop your thoughts below.',
 cap_mg='Amazon-il online vazhi vilkkumbol GST eppozhum veno? Kerala-kakath mathram vilkkunna sellers-ku pan enrolment eppol use cheyyam? comments-il parayoo.')

duo('gt216', 'trader', 'B', 'metro', '3 കാര്യം: ജി.എസ്.ടി പിഴ ഒഴിവാക്കാൻ', [('A', 'wide', 'കിരണേ, ജി.എസ്.ടി രജിസ്ട്രേഷൻ വൈകിയാൽ വലിയ തുക പിഴ വരും.'), ('V', 'V', 'അഞ്ജലീ, കൃത്യസമയത്ത് റിട്ടേൺ നൽകിയില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'നികുതിയും പലിശയും ഉയർന്ന പിഴയും അടക്കേണ്ടി വരും.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക എന്നത് പ്രധാനമാണ്.')],
 'പിഴ ഒഴിവാക്കാൻ\nശ്രദ്ധിക്കുക', topics.CTAS['gst'][0], theme='tip',
 cap_ml='ജി.എസ്.ടി നിയമങ്ങൾ പാലിക്കാതിരുന്നാൽ വരുന്ന പിഴകളും പലിശയും എത്രയാണ്? ചെറിയ വീഴ്ചകൾ പോലും ബിസിനസിനെ എങ്ങനെ ബാധിക്കും? ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What are the penalties and interest charges for delayed GST registration or late return filing? Avoid costly compliance mistakes by staying updated. Comment GST below.',
 cap_mg='GST rules palikkathirikkanam enkil enthellam penalty varum? Mistakes ozhivakkanulla vazhikal enthellam? GST ennu comment cheyyoo.')

desk('gk006', 'online_seller', 'A', 'ഓൺലൈൻ ജി.എസ്.ടി രജിസ്ട്രേഷൻ വേണോ?', [('W', 'wide', 'ജി.എസ്.ടി രജിസ്ട്രേഷൻ ഇല്ലെങ്കിൽ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നീ നിയമങ്ങൾ കൃത്യമായി അറിഞ്ഞിരിക്കണം.'), ('W', 'close', 'ഓൺലൈൻ വിൽപ്പനയ്ക്ക് ഇത് ബാധകമാണോ?'), ('K', 'panel:shop', 'നിമ്മി കേരളത്തിന് ഉള്ളിൽ മാത്രമാണ് വിൽപ്പന നടത്തിയത്.'), ('K', 'panel:tick', 'മാർക്കറ്റ്\u200cപ്ലേസ് വഴി പാൻ അടിസ്ഥാനത്തിലുള്ള എൻറോൾമെന്റ് എടുത്തു.'), ('W', 'think:phone', 'അപ്പോൾ കേരളത്തിന് പുറത്തേക്ക് വിൽക്കാതിരുന്നാൽ മതിയോ?'), ('K', 'panel:search', 'ചരക്കുകൾക്ക് നാற்பത് ലക്ഷം വരെ പരിധി ബാധകമാണ്.'), ('K', 'panel:shield', 'അതുകൊണ്ട് കേരളത്തിൽ മാത്രം വിൽക്കുമ്പോൾ ഇത് സഹായകരമാണ്.'), ('W', 'gag:papers', 'ഇത് വളരെ എളുപ്പമാണല്ലോ!'), ('K', 'react:laugh', 'നിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.'), ('W', 'close', 'ഇനി കാര്യങ്ങൾ വ്യക്തമാണ്!')],
 'കേരളത്തിൽ മാത്രം വിൽപ്പന\nപാൻ എൻറോൾമെന്റ് മതി', topics.CTAS['gst'][0], example='നിമ്മി', theme='faq', opener='laptop',
 cap_ml='കേരളത്തിൽ മാത്രം വിൽക്കുമ്പോൾ പാൻ എൻറോൾമെന്റ് മതി. ജി.എസ്.ടി രജിസ്ട്രേഷൻ നിയമങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Selling online in Kerala? Know the PAN enrolment rules for marketplaces.',
 cap_mg='കേരളത്തിൽ മാത്രം വിൽക്കുമ്പോൾ ജി.എസ്.ടി വേണോ?')

