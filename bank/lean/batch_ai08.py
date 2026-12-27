# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd046', 'mvp_builder', 'B', 'office', 'ഏറ്റവും വലിയ റിസ്ക് എന്തെന്ന്\nകണ്ടെത്തിയോ?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് ഉണ്ടാക്കും മുൻപ് പ്രധാന റിസ്ക് നോക്കണം.'), ('V', 'V', 'നേഹ, റിസ്കോ? അത് എന്തൊക്കെയാണ്?'), ('A', 'A', 'ആളുകൾ പണം തരുമോ എന്ന് നോക്കണം.'), ('V', 'wide', 'ഏറ്റവും വലിയ റിസ്ക് ആദ്യം പരിശോധിക്കുക.')],
 'ചെലവ് കുറഞ്ഞ വഴിയിൽ\nആദ്യം പരീക്ഷിച്ചു നോക്കൂ', topics.CTAS['lean'][0], theme='crm',
 cap_ml='ബിസിനസ് തുടങ്ങും മുൻപ് പ്രധാന റിസ്ക് കണ്ടെത്തുക. പണം തരുമോ എന്ന് പരിശോധിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Find the biggest risk before building your product. Test if people will pay first. Comment your questions below.',
 cap_mg='Business thudangum munp risrisk kandethuka. Panam tharumo ennu parishodhikkuka. Ningalude samshyangal comment cheyyoo.')

duo('lnd047', 'preorder_test', 'A', 'rooftop', 'ലാൻഡിംഗ് പേജിൽ പ്രീ-ഓർഡർ എടുത്താലോ?', [('A', 'wide', 'ശ്യാമേ, പ്രീ-ഓർഡർ എടുത്താൽ ഉപഭോക്താക്കൾ വരുമോ?'), ('V', 'V', 'ആര്യേ, അതിന് വ്യക്തമായ റിഫണ്ട് വ്യവസ്ഥ വേണം.'), ('A', 'A', 'തീർച്ചയായും, കൃത്യമായ തീയതിയും നൽകണം.'), ('V', 'wide', 'ശരിയായ സിഗ്നൽ പ്രീ-ഓർഡറുകൾ തന്നെയാണ്.')],
 'വിശ്വസനീയമായ രീതിയിൽ\nപ്രീ-ഓർഡറുകൾ സ്വീകരിക്കുക', topics.CTAS['lean'][1], theme='faq',
 cap_ml='പ്രീ-ഓർഡർ എടുക്കുമ്പോൾ കൃത്യമായ റിഫണ്ട് വ്യവസ്ഥകൾ വെക്കുക. ഇത് ഉപഭോക്താക്കളുടെ വിശ്വാസം കൂട്ടും.',
 cap_en='Keep clear refund terms when taking pre-orders. This builds trust with customers.',
 cap_mg='Pre-order edukkuvopam krithyamaaya refund vyavasthakal vekkuka. Ithu upabhokthakkalude vishwasam kootum.')

duo('lnd048', 'pivot_point', 'A', 'library', 'ടെസ്റ്റ് പരാജയപ്പെട്ടാൽ ബിസിനസ്\nനിർത്തണോ?', [('A', 'wide', 'അനൂപേ, ടെസ്റ്റ് വിജയിച്ചില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാം പൂർണ്ണമായി മാറ്റേണ്ടി വരുമോ?'), ('A', 'A', 'ഇല്ല, കസ്റ്റമറെയോ ചാനലോ മാറ്റാം.'), ('V', 'wide', 'പഠിച്ച കാര്യങ്ങൾ വെച്ച് പിവറ്റ് ചെയ്യാം.')],
 'മാറ്റങ്ങൾ വരുത്തി\nബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാം', topics.CTAS['lean'][0], theme='new',
 cap_ml='ടെസ്റ്റ് പരാജയപ്പെട്ടാൽ ഉടൻ ബിസിനസ് നിർത്തേണ്ടതില്ല. കസ്റ്റമറെയോ ചാനലോ മാറ്റി പിവറ്റ് ചെയ്യാവുന്നതാണ്.',
 cap_en="If a test fails, you don't need to stop the business. You can pivot by changing the customer or channel.",
 cap_mg='Test parajayappettaal udan business nirthendathilla. Customereyo channelo maatti pivot cheyyaavunathanu.')

duo('lnt049', 'interview_mistake', 'B', 'metro', '3 കാര്യം: കസ്റ്റമർ ഇന്റർവ്യൂവിൽ\nചോദിക്കേണ്ടത്', [('A', 'wide', 'കിരണേ, നിങ്ങൾ ഇത് വാങ്ങുമോ എന്ന് ചോദിക്കാറുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, അത് തെറ്റായ ചോദ്യമാണോ?'), ('A', 'A', 'കഴിഞ്ഞകാലത്ത് അവർ എന്ത് ചെയ്തു എന്ന് നോക്കണം.'), ('V', 'wide', 'അഭിനന്ദനങ്ങൾ യഥാർത്ഥ തെളിവല്ല.')],
 'കഴിഞ്ഞകാല ശീലങ്ങൾ നോക്കുക\nപണം നൽകിയ ചരിത്രം പരിശോധിക്കുക', topics.CTAS['lean'][1], theme='tip',
 cap_ml='കസ്റ്റമറോട് വാങ്ങുമോ എന്ന് ചോദിക്കരുത്. കഴിഞ്ഞകാലത്ത് അവർ പണം നൽകി എന്ത് ചെയ്തു എന്ന് ചോദിക്കുക.',
 cap_en='Do not ask customers if they would buy. Ask what they paid for in the past instead.',
 cap_mg='Customarodu vaangumo ennu chodikkaruthu. Kazhinjakaalathu avar panam nalki entu cheythu ennu chodikkuka.')

duo('lnd051', 'preorder_test', 'A', 'office', 'ആദ്യം പണം തന്നാൽ മാത്രം വിശ്വസിക്കുക', [('A', 'wide', 'രാഹുലേ, നല്ല അഭിപ്രായങ്ങൾ കേട്ട് സന്തോഷിക്കാറുണ്ടോ?'), ('V', 'V', 'നേഹ, അത് മാത്രം പോരെ?'), ('A', 'A', 'പണവും പ്രീ-ഓർഡറുമാണ് വലിയ സിഗ്നൽ.'), ('V', 'wide', 'അഭിനന്ദനങ്ങൾ യഥാർത്ഥ തെളിവല്ല.')],
 'സുഹൃത്തായ ബിസിനസ് തുടങ്ങുന്ന\nആൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['lean'][0], theme='crm',
 cap_ml='ലൈക്കുകളും അഭിനന്ദനങ്ങളും മാത്രം പോരാ. പണവും പ്രീ-ഓർഡറുമാണ് ഏറ്റവും ശക്തമായ സിഗ്നൽ. ഇത് ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Likes and compliments are not enough. Money and pre-orders are the strongest signals. Send this to a friend starting a business.',
 cap_mg='Likesum abhinandanangalum mathram pora. Panamum pre-orderumaam ettavum shakthamaaya signal. Ithu business thudanguna suhruthinu ayachu kodukkoo.')

desk('lnk002', 'pivot_point', 'A', 'ടെസ്റ്റ് പാളിപ്പോയാൽ\nബിസിനസ് പൂട്ടേണ്ടി വരുമോ?', [('W', 'wide', 'ടെസ്റ്റ് പരാജയപ്പെട്ടാൽ ഇസ്മായിൽ ബിസിനസ് മുഴുവനായി മാറ്റേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ അവൻ കസ്റ്റമറെയോ ചാനലോ മാറ്റി പിിവോട്ട് ചെയ്തു.'), ('W', 'close', 'എല്ലാ കാര്യങ്ങളും പെട്ടെന്ന് മാറ്റേണ്ടി വരുമോ?'), ('K', 'panel:split', 'ഓരോ ടെസ്റ്റിലും ഒരു കാര്യം മാത്രം മാറ്റുക, എന്ത് വർക്കായി എന്ന് അറിയാൻ.'), ('K', 'panel:growth', 'ലഭിച്ച വിവരങ്ങൾ വെച്ച് കസ്റ്റമറെയോ പ്രശ്നമോ മാറ്റി മാറ്റങ്ങൾ വരുത്താം.'), ('W', 'think:search', 'എല്ലാ മാറ്റങ്ങളും ഒരുമിച്ച് ചെയ്താൽ എന്താണ് പ്രശ്നം?'), ('K', 'panel:cross', 'ഒരേ സമയം എല്ലാം മാറ്റിയാൽ ഏതാണ് ഫലം തന്നത് എന്ന് അറിയാൻ കഴിയില്ല.'), ('K', 'panel:shield', 'ലഭിച്ച അറിവുകൾ വെച്ച് അടുത്ത പടി കൃത്യമായി തീരുമാനിക്കാം.'), ('W', 'gag:shake', 'ഇങ്ങനെ പ്ലാൻ ചെയ്താൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാം.'), ('K', 'wide', 'ശരിയായ ദിശ കണ്ടെത്താൻ ലളിതമായ പരീക്ഷണങ്ങൾ സഹായിക്കും.'), ('W', 'close', 'തീർച്ചയായും ഇത് സഹായകരമാണ്.')],
 'ഒരു സമയം ഒന്നുമാത്രം\nമാറ്റി വിജയം കാണാം', topics.CTAS['lean'][1], example='ഇസ്മായിൽ', theme='faq', opener='notice',
 cap_ml='ടെസ്റ്റ് പരാജയപ്പെടുമ്പോൾ ബിസിനസ് എങ്ങനെ മാറ്റങ്ങൾ വരുത്തി മുന്നോട്ട് കൊണ്ടുപോകാം എന്ന് നോക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='How to pivot your business strategy correctly after a failed test without losing direction.',
 cap_mg='Pivot strategy startup testing lessons')

