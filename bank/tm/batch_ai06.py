# tm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('tmd039', 'copied_brand', 'B', 'office', 'കമ്പനി പേര് കിട്ടി\nബ്രാൻഡ് പേര് പോയി', [('A', 'wide', 'രാഹുലേ, കമ്പനി പേര് രജിസ്റ്റർ ചെയ്തല്ലോ, ഇനി ബ്രാൻഡ് സുരക്ഷിതമല്ലേ?'), ('V', 'V', 'നേഹ, ROC തരുന്ന പേര് കമ്പനിക്കാണ്, ബ്രാൻഡിനല്ല.'), ('A', 'A', 'അപ്പൊ ഞങ്ങളുടെ ഉൽപ്പന്നത്തിന്റെ പേര് വേറെ ആരോ എടുത്താലോ?'), ('V', 'wide', 'ട്രേഡ്മാർക്ക് പോർട്ടലിൽ വേറെ ഫയൽ ചെയ്താലേ ബ്രാൻഡ് സംരക്ഷണം കിട്ടൂ.')],
 'കമ്പനി വേറെ\nബ്രാൻഡ് വേറെ', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ROC വഴി കമ്പനി പേര് കിട്ടിയാൽ ബ്രാൻഡ് സുരക്ഷിതമായെന്ന് കരുതരുത്. ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ ഫയൽ ചെയ്താൽ മാത്രമേ ബ്രാൻഡ് പേരിന് നിയമപരമായ സംരക്ഷണം ലഭിക്കൂ. നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാണോ എന്ന് പരിശോധിച്ചോ?',
 cap_en='Getting approval for a company name does not mean your brand is protected. You must file with the Trade Marks Registry to secure your brand name. Have you checked if your brand is safe?',
 cap_mg='Company peru kittiyalo brand safe ayo? ROC peru companykk mathramulla thaanu. Trade Marks Registry-yil file cheythal mathrame brand-inu samrakshanam kittu. Ningaludeya brand safe aaano?')

duo('tmd040', 'food_brand', 'B', 'home', 'ഫയൽ ചെയ്ത പിറ്റേന്ന്\nലോഗോയിൽ R വേണോ?', [('A', 'wide', 'അരുണേ, ഇന്നലെ ട്രേഡ്മാർക്ക് അപേക്ഷ കൊടുത്തു, ഇനി ലേബലിൽ R ഇടാമോ?'), ('V', 'V', 'സ്നേഹേ, ഇല്ല, ഫയൽ ചെയ്താൽ TM ചിഹ്നം മാത്രമേ വെക്കാൻ പറ്റൂ.'), ('A', 'A', 'എപ്പോഴാണ് R ചിഹ്നം ഉപയോഗിക്കാൻ സാധിക്കുന്നത്?'), ('V', 'wide', 'രജിസ്ട്രേഷൻ പൂർത്തിയായി സർട്ടിഫിക്കറ്റ് കിട്ടിയാൽ മാത്രമേ R വെക്കാവൂ.')],
 'ഫയൽ ചെയ്താൽ TM\nകിട്ടിയാൽ മാത്രം R', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷ സമർപ്പിച്ച ഉടൻ ലേബലിൽ R ചിഹ്നം ചേർക്കുന്നത് തെറ്റാണ്. ഫയൽ ചെയ്തു കഴിഞ്ഞാൽ TM ചിഹ്നവും, രജിസ്ട്രേഷൻ പൂർണ്ണമായി ലഭിച്ച ശേഷം മാത്രമേ R ചിഹ്നവും ഉപയോഗിക്കാവൂ. നിങ്ങളുടെ ലേബൽ ശരിയാണോ?',
 cap_en='Do not use the R symbol right after filing a trademark. Use the TM symbol after filing, and switch to R only after official registration. Is your product packaging compliant?',
 cap_mg='Trademark application kodutha udane logo-yil R vekko? Application nalkiya shesham TM symbol-um, registration kittiya shesham mathram R-um use cheyyu. Ningaludeya brand logo shariyaano?')

duo('tmd041', 'd2c_brand', 'A', 'metro', 'ഷർട്ടിന് ട്രേഡ്മാർക്ക്\nചെരുപ്പിനും കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, വസ്ത്രങ്ങൾക്ക് ഉള്ള ട്രേഡ്മാർക്ക് വെച്ച് ചെരുപ്പ് ഇറക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, ബിസിനസ്സ് ചെയ്യുന്ന ഓരോ ക്ലാസിലും വേറെ ഫയൽ ചെയ്യണം.'), ('A', 'A', 'ആകെ എത്ര ക്ലാസുകൾ ട്രേഡ്മാർക്ക് സിസ്റ്റത്തിൽ ഉണ്ട്?'), ('V', 'wide', 'ആകെ 45 ക്ലാസുകൾ ഉണ്ട്, കച്ചവടം ചെയ്യുന്ന ക്ലാസിൽ ഫയൽ ചെയ്യണം.')],
 'ക്ലാസ് മാറി ഫയൽ ചെയ്താൽ\nസംരക്ഷണം കിട്ടില്ല', topics.CTAS['tm'][0], theme='new',
 cap_ml='ട്രേഡ്മാർക്കിൽ ആകെ 45 ക്ലാസുകൾ ഉണ്ട്. നിങ്ങളുടെ ബിസിനസ് ഏത് മേഖലയിലാണോ അതിന് അനുയോജ്യമായ ക്ലാസുകളിൽ തന്നെ ഫയൽ ചെയ്താലേ പൂർണ്ണ സംരക്ഷണം ലഭിക്കൂ. നിങ്ങളുടെ ബ്രാൻഡ് ഏത് ക്ലാസിലാണ് വരുന്നതെന്ന് അറിയാമോ?',
 cap_en='There are 45 classes in the Trade Marks Registry. You need to file specifically in the classes you trade in to ensure full legal protection. Do you know which class your business belongs to?',
 cap_mg='Trade mark-il aake 45 classes undu. Ningal kachavadam cheyyunna class-il mathrame file cheyyan padullu. Ningaludeya business eyth class-il aanu varunnath?')

duo('tmd043', 'app_founder', 'A', 'gym', 'ജേണലിൽ വന്നാൽ\nതീർന്നു എന്ന് കരുതരുത്', [('A', 'wide', 'ജസ്റ്റിനേ, ആപ്പിന്റെ ട്രേഡ്മാർക്ക് ജേണലിൽ പ്രസിദ്ധീകരിച്ചു, ഇനി പേടിക്കേണ്ടല്ലോ?'), ('V', 'V', 'റിയാ, ഇല്ല, 4 മാസത്തേക്ക് ആർക്കും ഓപ്പോസിഷൻ നൽകാൻ സമയമുണ്ട്.'), ('A', 'A', 'ആ സമയത്ത് വേറെ ആരെങ്കിലും എതിർത്താൽ എന്താകും?'), ('V', 'wide', 'അവർ എതിർത്താൽ രജിസ്ട്രേഷൻ നടപടികൾ അതിനുശേഷം മാത്രമേ പൂർത്തിയാകൂ.')],
 '4 മാസം കഴിഞ്ഞാലേ\nഉറപ്പ് പറയാൻ പറ്റൂ', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് ജേണലിൽ പ്രസിദ്ധീകരിച്ചു കഴിഞ്ഞാൽ 4 മാസത്തെ ഓപ്പോസിഷൻ കാലാവധിയുണ്ട്. ഈ സമയത്ത് മറ്റ് ബ്രാൻഡുകൾക്ക് എതിർപ്പ് അറിയിക്കാം. അത് കഴിഞ്ഞാലേ സർട്ടിഫിക്കറ്റ് ലഭിക്കൂ. നിങ്ങളുടെ ആപ്പിന് ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്തോ?',
 cap_en='After publication in the Trade Marks Journal, there is a 4-month opposition window. Other brands can raise concerns during this time before registration is granted. Is your startup brand filed yet?',
 cap_mg='Journal-il vanne pinne 4 maasaththe opposition window undu. Ee samayath matullavarkku ethirppu ariyikkam. Ningaludeya app-inu trademark file cheytho?')

duo('tmd044', 'food_brand', 'B', 'beach', 'ഒരു തവണ എടുത്താൽ\nആയുഷ്കാലം മുഴുവൻ കിട്ടുമോ?', [('A', 'wide', 'നിഖിലേ, ഞങ്ങളുടെ സോസ് ബ്രാൻഡിന്റെ ട്രേഡ്മാർക്ക് കാലാവധി കഴിഞ്ഞോ?'), ('V', 'V', 'ദിവ്യേ, ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷന് 10 വർഷത്തെ കാലാവധിയാണ് ഉള്ളത്.'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ ബ്രാൻഡ് പേര് നഷ്ടപ്പെടുമോ?'), ('V', 'wide', 'ഇല്ല, 10 വർഷം കഴിയുമ്പോൾ പുതുക്കി നൽകിയാൽ സംരക്ഷണം തുടരാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷന്റെ കാലാവധി 10 വർഷമാണ്. അത് കഴിഞ്ഞ് കൃത്യമായി പുതുക്കിയാൽ ബ്രാൻഡ് പേര് എപ്പോഴും നിങ്ങളുടേതായി തന്നെ തുടരും. പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='A trademark registration is valid for 10 years and can be renewed indefinitely. Keep your brand safe by renewing on time. Send this to a friend starting a new shop.',
 cap_mg='Trademark registration-u 10 kollam aanu kalavadhi. Kriyathamaayi renew cheythal brand safe aayi nikum. Puthiya business thudangunna koottukaaranu ithu ayachu kodukku.')

duo('tmt045', 'copied_brand', 'A', 'classroom', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടവ', [('A', 'wide', 'ആദർശേ, ബ്രാൻഡ് രജിസ്റ്റർ ചെയ്യുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നിമ്മീ, കമ്പനി പേരും ബ്രാൻഡ് പേരും ഒന്നല്ലെന്ന് ആദ്യം മനസ്സിലാക്കുക.'), ('A', 'A', 'കച്ചവടം ചെയ്യുന്ന ശരിയായ 45 ക്ലാസുകളിൽ ഫയൽ ചെയ്യുക.'), ('V', 'wide', 'അപേക്ഷിച്ച ശേഷം ഒബ്ജക്ഷൻ മറുപടിക്ക് 30 ദിവസം ഓർക്കുക.')],
 'നിയമങ്ങൾ മനസ്സിലാക്കി\nബ്രാൻഡ് വളർത്താം', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് എടുക്കുമ്പോൾ ഈ 3 അടിസ്ഥാന കാര്യങ്ങൾ മറക്കരുത്: കമ്പനി പേരും ബ്രാൻഡും വേറെയാണ്, ശരിയായ ക്ലാസിൽ ഫയൽ ചെയ്യണം, ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം. നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാണോ?',
 cap_en='Keep these 3 basics in mind for trademarks: company name and brand name are different, file in the correct class, and reply to objections within 30 days. Is your brand protected?',
 cap_mg='Trademark cheyyumbol ee 3 karyangal orkkuka: company perum brand perum vere aanu, shariyaya class-il file cheyyuka, objection-u 30 days-il reply nalkuka. Ningaludeya brand safe aano?')

