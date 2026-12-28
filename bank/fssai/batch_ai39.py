# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd224', 'home_baker', 'B', 'home', 'വീട്ടിൽ ഉണ്ടാക്കുന്ന കേക്ക്\nപാക്കറ്റിൽ നമ്പർ ഉണ്ടോ?', [('A', 'wide', 'അരുണേ, കേക്ക് പാക്കറ്റിന് മുകളിൽ FSSAI നമ്പർ അടിക്കണോ?'), ('V', 'V', 'സ്നേഹേ, ചെറിയ ലൈസൻസ് ഉള്ളവരും 14 ഡിജിറ്റ് നമ്പർ എഴുതണോ?'), ('A', 'A', 'ബേസിക് രജിസ്ട്രേഷൻ എടുത്തവരും 14 ഡിജിറ്റ് നമ്പർ ഇടണം.'), ('V', 'wide', 'രണ്ടിൽ തുടങ്ങുന്ന 14 ഡിജിറ്റ് നമ്പർ ലേബലിൽ വേണം.')],
 'ചെറിയ ബിസിനസ് ആണെങ്കിലും\n14 ഡിജിറ്റ് നമ്പർ വേണം', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='വീട്ടിൽ ഉണ്ടാക്കുന്ന കേക്കുകളും മറ്റ് ഭക്ഷണസാധനങ്ങളും പാക്ക് ചെയ്തു വിൽക്കുമ്പോൾ FSSAI നമ്പർ ലേബലിൽ വേണം. ബേസിക് രജിസ്ട്രേഷൻ എടുത്തവരുടെ 14 ഡിജിറ്റ് നമ്പർ 2 ലാണ് തുടങ്ങുന്നത്. ഡെലിവറി ആപ്പുകളിലും ഇത് നിർബന്ധമാണ്. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയാൻ FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Even small home bakers with basic registration must print their 14-digit FSSAI number starting with 2 on product labels. Delivery platforms also check for this. Comment FSSAI to know more.',
 cap_mg='Home bakers undakkunna food pack cheyyumbol 14 digit FSSAI number label-il venam. Basic registration number start cheyyunnat 2-il aanu. Kooduthal ariyan FSSAI enn comment cheyyu.')

duo('fsd226', 'packaged_food', 'A', 'metro', 'ഭക്ഷണ പാക്കറ്റിൽ ഏതൊക്കെ തീയതി\nഎഴുതണം?', [('A', 'wide', 'കിരണേ, പാക്ക് ചെയ്ത ഫുഡ് ലേബലിൽ എക്സ്പയറി തീയതി നിർബന്ധമാണോ?'), ('V', 'V', 'അഞ്ജലീ, ബെസ്റ്റ് ബിഫോർ മാത്രം പോരേ, വേറെ വേണമെന്നുണ്ടോ?'), ('A', 'A', 'നിർമ്മാണ തീയതിയും എക്സ്പയറി തീയതിയും ലേബലിൽ വേണം.'), ('V', 'wide', 'ഏഴ് ദിവസത്തിൽ കൂടുതൽ ഷെൽഫ് ലൈഫുണ്ടെങ്കിൽ ഇവ എഴുതണം.')],
 'ലേബലിൽ നിർമ്മാണ തീയതിയും\nഎക്സ്പയറി തീയതിയും വേണം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷണസാധനങ്ങൾ വിൽക്കുമ്പോൾ ലേബലിൽ പാക്കിംഗ് തീയതിയും എക്സ്പയറി തീയതിയും വ്യക്തമായി നൽകണം. ഷെൽഫ് ലൈഫ് 7 ദിവസത്തിൽ കൂടുതൽ ഉള്ള ഭക്ഷണങ്ങൾക്കാണ് ഇത് ബാധകം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ, അടുത്ത റീലിൽ ഞങ്ങൾ മറുപടി നൽകാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Pre-packaged food must clearly display the date of manufacture or packing along with the expiry date if shelf life exceeds 7 days. What doubts do you have on this? Comment below and we will make a reel on the best questions.',
 cap_mg='Pack cheytha food label-il packing date-um expiry date-um nadathanam. 7 days-il kooduthal shelf life ullavarkk ithu nirbandham aanu. Njangalute adutha reel-il utharam ariyan ningalute samshayam comment cheyyu.')
