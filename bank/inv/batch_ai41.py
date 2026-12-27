# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd226', 'family_money', 'A', 'home', 'സുഹൃത്തിന്റെ പണം വാങ്ങി\nപേപ്പറുകൾ ഒന്നും വെച്ചില്ലേ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്നും സുഹൃത്തുക്കളിൽ നിന്നും പണം വാങ്ങി ബിസിനസ് തുടങ്ങി.'), ('V', 'V', 'സ്നേഹേ, ഇത് സാധാരണ നിക്ഷേപമല്ലേ, പിന്നെ എന്തിനാണ് പേപ്പറുകൾ?'), ('A', 'A', 'കുടുംബത്തിന്റെ പണമായാലും ഷെയറും കരാറും ഫയലിംഗും കൃത്യമായി വേണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ പിന്നീട് വലിയ നിയമപ്രശ്നങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്.')],
 'കുടുംബത്തിന്റെ പണമായാലും\nകരാർ നിർബന്ധമാണ്', topics.CTAS['inv'][0], theme='crm',
 cap_ml='സുഹൃത്തുക്കളിൽ നിന്നും കുടുംബത്തിൽ നിന്നും വാങ്ങുന്ന പണവും നിക്ഷേപമാണ്. ഷെയറും കരാറും കൃത്യമായി സൂക്ഷിക്കണം.',
 cap_en='Money from friends and family is still an investment. You need shares, agreements and filings.',
 cap_mg='Friends and family ninnu vangunna panavum nishedamanu. Shareum kararum krithyamayi sookshikkanam.')

duo('vd229', 'cofounder_split', 'A', 'metro', 'ഷെയർഹോൾഡേഴ്സ് കരാർ\nആർട്ടിക്കിൾസിൽ എഴുതിയോ?', [('A', 'wide', 'കിരണേ, കരാറിൽ ഒപ്പിട്ടു, ഇനി കമ്പനി പൂർണ്ണമായും സുരക്ഷിതമാണോ?'), ('V', 'V', 'അഞ്ജലീ, അതെയല്ലോ, പ്രൊട്ടക്ഷൻ ക്ലോസുകൾ എല്ലാം അതിൽ ഉണ്ടല്ലോ.'), ('A', 'A', 'എന്നാൽ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ ഇത് ചേർത്തില്ലെങ്കിൽ പ്രശ്നമാണ്.'), ('V', 'wide', 'കമ്പനിയെ ബാധിക്കണമെങ്കിൽ ആർട്ടിക്കിൾസ് ഭേദഗതി ചെയ്യണം.')],
 'ആർട്ടിക്കിൾസ് മാറ്റിയാൽ\nമാത്രമേ കരാർ ബാധകമാകൂ', topics.CTAS['inv'][1], theme='crm',
 cap_ml='ഷെയർഹോൾഡേഴ്സ് കരാറിലെ അവകാശങ്ങൾ കമ്പനിയെ ബാധിക്കണമെങ്കിൽ അത് ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ എഴുതി ചേർക്കണം.',
 cap_en='SHA rights bind the company only if they are written into the Articles of Association.',
 cap_mg='Shareholders kararile avakasangal companyaye badhikkanamenkil athu articles of association il ezhuthi cherakkanam.')

duo('vt230', 'founder_raising', 'B', 'classroom', '3 കാര്യം: നിക്ഷേപ കരാറും\nപ്രധാന രേഖകളും', [('A', 'wide', 'ആദർശേ, ബിസിനസ്സിലേക്ക് ഫണ്ട് സ്വീകരിക്കുമ്പോൾ രേഖകൾ എങ്ങനെയൊക്കെയാണ്?'), ('V', 'V', 'നിമ്മീ, ആദ്യം ടേം ഷീറ്റ്, പിന്നെ ഷെയർ സബ്സ്ക്രിപ്ഷൻ കരാർ.'), ('A', 'A', 'അതിനുശേഷമാണ് ഷെയർഹോൾഡേഴ്സ് കരാർ ഒപ്പിടുന്നത്.'), ('V', 'wide', 'ഇവയെല്ലാം കൃത്യമായ ക്രമത്തിൽ പാലിക്കേണ്ടതുണ്ട്.')],
 'നിക്ഷേപത്തിന്റെ ഓരോ ഘട്ടവും\nവളരെ ശ്രദ്ധയോടെ ചെയ്യുക', topics.CTAS['inv'][1], theme='tip',
 cap_ml='നിക്ഷേപ നടപടികൾ ടേം ഷീറ്റിൽ തുടങ്ങി കരാറുകളിലൂടെയാണ് മുന്നോട്ട് പോകുന്നത്. ഓരോ ഘട്ടവും കൃത്യമായി പാലിക്കുക.',
 cap_en='The investment process goes from term sheet to share subscription agreement and shareholders agreement.',
 cap_mg='Nisheda nadapatikal term sheet il thudangi kararukaliludeyanu munnott pokuvathu. Oro ghatavum krithyamayi palikkuka.')

duo('vd231', 'family_money', 'B', 'hospital', 'സുഹൃത്തുക്കളിൽ നിന്ന് നിക്ഷേപം\nവാങ്ങുമ്പോൾ ശ്രദ്ധിക്കുക', [('A', 'wide', 'ജോസഫേ, ബന്ധുക്കളിൽ നിന്നും സുഹൃത്തുക്കളിൽ നിന്നും പണം വാങ്ങാൻ നോക്കുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ഇതിന് പ്രത്യേക നിയമങ്ങളോ കമ്പനി നടപടികളോ ആവശ്യമുണ്ടോ?'), ('A', 'A', 'തീർച്ചയായും, കൃത്യമായ പേപ്പറുകളും ഷെയർ അലോട്ട്മെന്റും വേണം.'), ('V', 'wide', 'അല്ലാത്തപക്ഷം ഇത് വലിയ നിയമക്കുരുക്കായി മാറിയേക്കാം.')],
 'ഈ വിവരം സ്റ്റാർട്ടപ്പ്\nതുടങ്ങുന്ന നിങ്ങളുടെ\nസുഹൃത്തിന് അയച്ചുകൊടുക്കൂ', topics.CTAS['inv'][0], theme='faq',
 cap_ml='ബന്ധുക്കളിൽ നിന്നും സുഹൃത്തുക്കളിൽ നിന്നും പണം സ്വീകരിക്കുമ്പോൾ നിയമപരമായ നടപടികൾ പാലിക്കണം. ഈ വിവരം കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Taking money from friends and family requires proper legal steps. Send this to your friend starting a business.',
 cap_mg='Bandhukkalil ninnu suhruthukkalil ninnu panam sweekarikkumbol niyamapara nadapatikal palikkanam. Itha vivaram koottukaran ayachukoduhoo.')

