# ud: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('yd208', 'supplier_unpaid', 'A', 'office', 'ബില്ല് തരാതെ\nബയർ മുങ്ങിയോ?', [('A', 'wide', 'രാഹുലേ, സാധനം കൊടുത്തു മൂന്ന് മാസമായിട്ടും ബയർ പണം തരുന്നില്ല, ഫോണും എടുക്കുന്നില്ല.'), ('V', 'V', 'നേഹ, നമ്മൾ കൊടുത്ത ഇൻവോയ്സിൽ ഡേറ്റ് ഉണ്ടല്ലോ, എന്നിട്ടും അവർ മിണ്ടുന്നില്ലേ?'), ('A', 'A', 'മാനുഫാക്ചറിംഗ് യൂണിറ്റുകൾക്ക് പേയ്മെന്റ് കിട്ടാൻ 45 ദിവസത്തെ നിയമപരമായ സംരക്ഷണം ഉണ്ട്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.')],
 'വൈകുന്ന പണത്തിന്\nപലിശയും ചോദിക്കാം', topics.CTAS['ud'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് പേയ്മെന്റുകൾ വൈകുന്നുണ്ടോ? ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള മാനുഫാക്ചറിംഗ് യൂണിറ്റുകൾക്ക് 45 ദിവസത്തിനുള്ളിൽ പണം ലഭിക്കാൻ നിയമപരമായ അവകാശമുണ്ട്. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Are your business payments getting delayed? Manufacturing units with Udyam registration have a legal right to receive payment within 45 days. Want to know more about this?',
 cap_mg='Ningalude business payments vaikunundo? Udyam registration ulla manufacturing unitsinu 45 divasathinu ullil panam labhikkan niyamaparamaya avakashamundu. Ithine kurichu kooduthal ariyano?')

duo('yd209', 'trader_ud', 'B', 'home', 'കടക്കാർക്ക് 45 ദിവസത്തെ\nസംരക്ഷണം കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, കടയ്ക്ക് ഉദ്യം ഉണ്ടല്ലോ, എന്നിട്ടും ബയർ പണം തരാൻ വൈകിയാൽ കേസ് കൊടുക്കാമോ?'), ('V', 'V', 'സ്നേഹേ, റീട്ടെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം ഉണ്ടെങ്കിലും പേയ്മെന്റ് സംരക്ഷണം കിട്ടില്ലെന്ന് കേട്ടു.'), ('A', 'A', 'വ്യാപാരികൾക്ക് ഉദ്യം എടുക്കാം, പക്ഷേ ലോൺ കാര്യങ്ങൾക്കേ അത് ഉപകരിക്കൂ.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.')],
 'വ്യാപാരികൾക്ക് ലോണിന്\nമാത്രം ഉദ്യം', topics.CTAS['ud'][1], theme='faq',
 cap_ml='റീട്ടെയിൽ, ഹോൾസെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ കൊണ്ട് എന്തൊക്കെ ഗുണങ്ങളുണ്ട്? പേയ്മെന്റ് സംരക്ഷണം ഇവർക്ക് ലഭിക്കുമോ? നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='What are the benefits of Udyam registration for retail and wholesale traders? Do they get payment protection? Ask your doubts.',
 cap_mg='Retail, wholesale vyaparikalkku Udyam registration kondu enthokke gunangalundu? Payment samrakshanam ivarkku labhikumo? Ningalude samshyangal chodikku.')

duo('yd210', 'loan_seeker', 'B', 'beach', 'ഈട് ഇല്ലാതെ ലോൺ\nവേണോ?', [('A', 'wide', 'നിഖിലേ, പുതിയ മെഷീൻ വാങ്ങാൻ ലോൺ വേണം, പക്ഷേ സെക്യൂരിറ്റി നൽകാൻ ഒന്നുമില്ല.'), ('V', 'V', 'ദിവ്യേ, ബാങ്കിൽ ചോദിച്ചപ്പോൾ CGTMSE വഴി നോക്കാം എന്ന് പറഞ്ഞു, എന്താണത്?'), ('A', 'A', 'ഉദ്യം ഉള്ളവർക്ക് കൊളാറ്ററൽ ഇല്ലാതെ ലോൺ കിട്ടാൻ ഈ സ്കീം സഹായിക്കും.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.')],
 'സെക്യൂരിറ്റി ഇല്ലാതെ\nബിസിനസ് ലോൺ', topics.CTAS['ud'][0], theme='new',
 cap_ml='സ്വന്തം ബിസിനസ് വളർത്താൻ കൊളാറ്ററൽ സെക്യൂരിറ്റി ഇല്ലാതെ ലോൺ ലഭിക്കാൻ ആഗ്രഹമുണ്ടോ? CGTMSE സ്കീമിനെക്കുറിച്ച് നിങ്ങൾക്ക് അറിയാമോ? കൂടുതൽ വിവരങ്ങൾക്ക് ബന്ധപ്പെടൂ.',
 cap_en='Do you want a loan without collateral security to grow your business? Do you know about the CGTMSE scheme? Contact us for more details.',
 cap_mg='Swantham business valarthan collateral security illathe loan labhikkan agrahimundo? CGTMSE schemine kurichu ningalkku ariyamo? Kooduthal vivarangalkku bandhappedu.')

duo('yd212', 'service_unit', 'B', 'library', 'പഴയ രജിസ്ട്രേഷൻ\nമാറ്റണോ?', [('A', 'wide', 'അനൂപേ, എന്റെ കയ്യിൽ പണ്ട് എടുത്ത SSI സർട്ടിഫിക്കറ്റ് ഉണ്ട്, ഇത് ഇപ്പോഴും നടക്കുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇപ്പോൾ ഉദ്യം രജിസ്ട്രേഷൻ നിർബന്ധമാണ്, പഴയത് മാറിക്കാണും.'), ('A', 'A', '2020 ജൂലൈ മുതൽ എല്ലാ MSME യൂണിറ്റുകളും ഉദ്യമിലേക്ക് മാറണമായിരുന്നു.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.')],
 'പഴയ സർട്ടിഫിക്കറ്റ് മാറ്റി\nഉദ്യം എടുക്കൂ', topics.CTAS['ud'][0], theme='faq',
 cap_ml='പഴയ SSI അല്ലെങ്കിൽ ഉദ്യോഗ് ആധാർ സർട്ടിഫിക്കറ്റുകൾ ഇപ്പോൾ നിലവിലുണ്ടോ? പുതിയ ഉദ്യം രജിസ്ട്രേഷനിലേക്ക് മാറേണ്ടത് എങ്ങനെയാണെന്ന് അറിയാമോ? ഈ വീഡിയോ ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Are old SSI or Udyog Aadhaar certificates still valid? Do you know how to switch to the new Udyam registration? Send this video to that friend.',
 cap_mg='Pazhaya SSI allenkil Udyog Aadhaar certificates ippol nilavilundo? Puthiya Udyam registrationilekku marendath enganeyannu ariyamo? Ee video aa suhruthinu ayachu kodukku.')
