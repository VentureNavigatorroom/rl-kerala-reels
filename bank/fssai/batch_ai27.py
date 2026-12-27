# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd155', 'cloud_kitchen', 'B', 'office', 'ഫുഡ് ബിസിനസ്സിൽ\nFSSAI നമ്പർ നിർബന്ധമാണോ?', [('A', 'wide', 'രാഹുലേ, ക്ലൗഡ് കിച്ചൺ തുടങ്ങുമ്പോൾ FSSAI നമ്പർ നിർബന്ധമാണ്.'), ('V', 'V', 'നേഹ, ഒരേ കെട്ടിടത്തിൽ രണ്ട് കിച്ചൻ ഉണ്ടെങ്കിൽ ഒരെണ്ണം മതിയോ?'), ('A', 'A', 'ഓരോ പ്രെമിസസിനും വേറെ തന്നെ ലൈസൻസ് എടുക്കണം.'), ('V', 'wide', 'ഡെലിവറി ആപ്പുകളിൽ ഈ നമ്പർ കാണിക്കണം.')],
 'ബിസിനസ് സംശയങ്ങൾ\nകമന്റ് ചെയ്യൂ', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ഓരോ ഫുഡ് കിച്ചണിനും പ്രത്യേകം FSSAI ലൈസൻസ് വേണം. ഒരേ കെട്ടിടത്തിൽ വേറെ കിച്ചൺ ഉണ്ടെങ്കിലും പുതിയത് എടുക്കണം. ഫുഡ് ഡെലിവറി ആപ്പുകളിൽ നമ്പർ നൽകേണ്ടതുണ്ട്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Every premises needs a separate FSSAI licence or registration. Cloud kitchens must list their 14-digit number on food delivery platforms. Ask your questions in the comments below.',
 cap_mg='Oro kitchen-um vere FSSAI licence edukkanam. Delivery apps-il ee 14-digit number kaanikanam. Ninkalkk enthanu samsayam? Comment cheyyu!')

duo('fsd157', 'packaged_food', 'A', 'rooftop', 'ഫുഡ് പാക്കറ്റിൽ\n14 ഡിജിറ്റ് നമ്പർ ഉണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, പാക്ക് ചെയ്ത ഭക്ഷണത്തിൽ 14 ഡിജിറ്റ് FSSAI നമ്പർ നിർബന്ധമാണ്.'), ('V', 'V', 'ആര്യേ, നിയമ ലംഘനം ഉണ്ടായാൽ എന്താണ് സംഭവിക്കുക?'), ('A', 'A', 'FSSAI ഇല്ലാതെ വിറ്റാൽ തടവുശിക്ഷയും പിഴയും ലഭിക്കാം.'), ('V', 'wide', 'ലേബലിൽ നിർമ്മാതാവിന്റെ വിവരങ്ങളും വ്യക്തമായിരിക്കണം.')],
 'ലേബൽ കൃത്യമാക്കൂ\nസുരക്ഷിതമായി വിൽക്കൂ', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷ്യ ഉൽപ്പന്നങ്ങളിൽ 14 ഡിജിറ്റ് FSSAI നമ്പർ നിർബന്ധമായും അടിക്കണം. ലൈസൻസ് ഇല്ലാതെ വിറ്റാൽ ആറ് മാസം വരെ തടവും വലിയ പിഴയും വരാം. നിങ്ങളുടെ ലേബലുകൾ കൃത്യമാണോ എന്ന് പരിശോധിച്ച് ഉറപ്പാക്കൂ.',
 cap_en='Every packaged food item must display the 14-digit FSSAI number. Selling without it can lead to imprisonment up to 6 months and a penalty up to 5 lakh. Is your label fully compliant?',
 cap_mg='Packaged food-il 14 digit FSSAI number pakka aayirikkanam. Licence illathe vittaal jail-um fine-um varam. Ninngalude label check cheydho?')

duo('fsd158', 'packaged_food', 'A', 'library', 'ഫുഡ് ഫാക്ടറിയിൽ\nവെള്ളം ടെസ്റ്റ് ചെയ്തോ?', [('A', 'wide', 'അനൂപേ, ഭക്ഷണ നിർമ്മാണത്തിന് ഉപയോഗിക്കുന്ന വെള്ളം വർഷത്തിൽ ടെസ്റ്റ് ചെയ്യണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, വാട്ടർ അതോറിറ്റി വെള്ളമാണെങ്കിലും ടെസ്റ്റ് വേണമെന്നുണ്ടോ?'), ('A', 'A', 'വാട്ടർ അതോറിറ്റിയുടെ ബില്ല് സൂക്ഷിച്ചാൽ വേറെ ടെസ്റ്റ് വേണ്ട.'), ('V', 'wide', 'സ്വകാര്യ സപ്ലൈ ആണെങ്കിൽ ഒരു വർഷത്തിനുള്ളിലെ റിപ്പോർട്ട് വേണം.')],
 'വെള്ളത്തിന്റെ തനിമ\nക്വാളിറ്റി ഉറപ്പാക്കൂ', topics.CTAS['fssai'][0], theme='new',
 cap_ml='ഭക്ഷണത്തിൽ ചേരുവയായി ഉപയോഗിക്കുന്ന വെള്ളം BIS IS 10500 മാനദണ്ഡപ്രകാരം വർഷത്തിൽ ഒരിക്കൽ പരിശോധിക്കണം. വാട്ടർ അതോറിറ്റി കണക്ഷൻ ആണെങ്കിൽ ബില്ലുകൾ സൂക്ഷിച്ചാൽ മതിയാകും. നിങ്ങളുടെ ഉൽപ്പന്നത്തിന്റെ ക്വാളിറ്റി ഉറപ്പാക്കൂ.',
 cap_en='Water used as a food ingredient must be tested once every financial year against BIS IS 10500 standards. Municipal water supply requires keeping official bills instead of a fresh test. Are your quality checks updated?',
 cap_mg='Food-il use cheyyunna vellam kollathil orikkal test cheyyanam. Water authority connection aanengil bill mathi. Ninngalude lab test report ready aano?')

duo('fsd159', 'spice_exporter', 'B', 'metro', 'ഫുഡ് മാനുഫാക്ചറർ\nForm D-1 ഫയൽ ചെയ്തോ?', [('A', 'wide', 'കിരണേ, ലൈസൻസുള്ള ഫുഡ് മാനുഫാക്ചറർ ഫോം D-1 വാർഷിക റിട്ടേൺ നൽകണം.'), ('V', 'V', 'അഞ്ജലീ, കടക്കാർക്കും ചെറിയ വ്യാപാരികൾക്കും ഇത് ബാധകമാണോ?'), ('A', 'A', 'ലൈസൻസ് ഉള്ള ഉത്പാദകരും ഇംപോർട്ടർമാരും മെയ് 31-നകം നൽകണം.'), ('V', 'wide', 'വൈകിയാൽ ദിവസേന വൈകിയുള്ള തുക അടക്കേണ്ടി വരും.')],
 'റിട്ടേൺ കൃത്യമാക്കൂ\nവളർച്ച നേടൂ', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ലൈസൻസുള്ള ഫുഡ് ഉൽപ്പാദകരും ഇംപോർട്ടർമാരും എല്ലാ വർഷവും മെയ് 31-നകം FoSCoS വഴി ഫോം D-1 വാർഷിക റിട്ടേൺ സമർപ്പിക്കണം. റീട്ടെയിലർമാർക്കും രജിസ്ട്രേഷൻ മാത്രം ഉള്ളവർക്കും ഇത് ബാധകമല്ല. സമയബന്ധിതമായി റിട്ടേൺ സമർപ്പിക്കൂ.',
 cap_en='Licensed food manufacturers and importers must file Form D-1 annual return online on FoSCoS by May 31. Retailers and basic registration holders are exempt. Have you completed your yearly compliance?',
 cap_mg='Licensed food manufacturers May 31-nu munpe Form D-1 annual return file cheyyanam. Retailers-nu ithu vendilla. FoSCoS-il return file cheydho?')
