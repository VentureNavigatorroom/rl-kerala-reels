# tm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd131', 'copied_brand', 'A', 'office', 'ബ്രാൻഡ് ഫയൽ ചെയ്തില്ല.\nരജിസ്ട്രേഷൻ ഫീ കുറഞ്ഞപ്പോ\nപണി പാളി', [('A', 'wide', 'രാഹുലേ, ട്രേഡ്മാർക്ക് ജേണലിൽ നമ്മുടെ ബ്രാൻഡ് പേര് വേറെ ഒരാൾ കൊടുത്തു.'), ('V', 'V', 'നേഹ, നമ്മൾ ഫയൽ ചെയ്തതല്ലേ? ഇതെങ്ങനെ വേറെ ഒരാൾക്ക് കൊടുക്കാൻ പറ്റും?'), ('A', 'A', 'നമ്മൾ പ്ലാൻ ചെയ്തതേ ഉള്ളൂ, ഫയൽ ചെയ്തില്ല. നാല് മാസത്തിനുള്ളിൽ എതിർക്കണം.'), ('V', 'wide', 'ജേണലിൽ വന്നാൽ നാല് മാസം ടൈം ഉണ്ട്. എതിർപ്പ് അറിയിച്ചില്ലെങ്കിൽ പേര് പോകും.')],
 'ജേണൽ ചെക്ക് ചെയ്യാൻ\nമറക്കരുത്', topics.CTAS['tm'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ ബ്രാൻഡ് പേര് മറ്റൊരാൾ സ്വന്തമാക്കുന്നത് തടയാൻ ട്രേഡ്മാർക്ക് ജേണൽ കൃത്യമായി ശ്രദ്ധിക്കണം. നാല് മാസത്തിനുള്ളിൽ ഒപ്പോസിഷൻ ഫയൽ ചെയ്തില്ലെങ്കിൽ പേര് കൈവിട്ടുപോകും. നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാണോ?',
 cap_en="Keep a close eye on the Trade Marks Journal to protect your brand name. If you don't file an opposition within 4 months of publication, you might lose your brand. Is your brand identity safe?",
 cap_mg='Ningalude brand peru mattoral swanthamakkunnathu thadayan Trademark Journal sradhikkanam. 4 maasathinullil opposition file cheythillenkil peru nashtapedum. Ningalude brand safe aano?')

duo('tmd132', 'food_brand', 'B', 'beach', 'അച്ചാറിന് കൊടുത്ത പേര്\nജ്യൂസിന് കിട്ടുമോ?\nക്ലാസ്സ് മാറ്റം അറിയണം', [('A', 'wide', 'നിഖിലേ, അച്ചാറിന്റെ അതേ പേര് ജ്യൂസിനും വേണം. ട്രേഡ്മാർക്ക് ഒരെണ്ണം മതിയല്ലോ?'), ('V', 'V', 'ദിവ്യേ, അത് പറ്റില്ല. അച്ചാറിനും ജ്യൂസിനും വെവ്വേറെ ക്ലാസ്സുകളിൽ ഫയൽ ചെയ്യണം.'), ('A', 'A', 'ആകെ 45 ക്ലാസ്സുകൾ ഉണ്ട്. നമ്മൾ കച്ചവടം ചെയ്യുന്ന എല്ലാത്തിലും ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'പേര് ഒന്നാണെങ്കിലും ചെയ്യുന്ന ബിസിനസ് മാറുന്നതനുസരിച്ച് ക്ലാസ്സും മാറും.')],
 'ബിസിനസ് ക്ലാസ്സ് നോക്കി\nഫയൽ ചെയ്യൂ', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് എടുക്കുമ്പോൾ നിങ്ങളുടെ ബിസിനസ് ഏത് കാറ്റഗറിയിൽ വരുമെന്ന് കൃത്യമായി അറിയണം. ആകെ 45 ക്ലാസ്സുകളിൽ നിങ്ങളുടെ ഉൽപ്പന്നത്തിന് ചേരുന്നവ തിരഞ്ഞെടുക്കണം. നിങ്ങൾ ശരിയായ ക്ലാസ്സിലാണോ ഫയൽ ചെയ്തത്?',
 cap_en="When filing for a trademark, you must select the correct classes among the 45 available. One registration for pickles won't protect your juice brand. Have you filed in all relevant classes?",
 cap_mg='Trademark edukkuonbol ningalude business ethu category-il varumennu krithyamayi ariyanam. Aake 45 class-ukalil ningalude product-inu cherunnava thiranjedukkanam. Ningal correct class-ilaano file cheythathu?')

duo('tmd134', 'd2c_brand', 'A', 'rooftop', 'ഒബ്ജക്ഷൻ വന്നു!\n30 ദിവസം കഴിഞ്ഞാൽ\nഅപേക്ഷ ക്യാൻസലാകും', [('A', 'wide', 'ശ്യാമേ, ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്നിട്ട് 25 ദിവസമായി. ഇനിയും ടൈം ഉണ്ടല്ലോ?'), ('V', 'V', 'ആര്യേ, ഇല്ല, ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനുള്ളിൽ മറുപടി കൊടുത്തിരിക്കണം.'), ('A', 'A', 'മറുപടി വൈകിയാൽ അപേക്ഷ ക്യാൻസലാകും. പിന്നെ ആദ്യം മുതൽ തുടങ്ങേണ്ടി വരും.'), ('V', 'wide', 'സമയത്തിന് മറുപടി കൊടുത്തില്ലെങ്കിൽ കഷ്ടപ്പെട്ടതെല്ലാം വെറുതെയാകും.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ\nവേഗം മറുപടി നൽകൂ', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ ലഭിച്ചാൽ 30 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകേണ്ടത് നിർബന്ധമാണ്. വൈകിയാൽ നിങ്ങളുടെ അപേക്ഷ റദ്ദാക്കപ്പെടും. നിങ്ങൾക്ക് ഇത്തരം നോട്ടീസ് ലഭിച്ചിട്ടുണ്ടോ?',
 cap_en='It is mandatory to reply to a trademark objection within 30 days. Delays will lead to the cancellation of your application. Have you received any such notices from the registry?',
 cap_mg='Trademark objection labhichal 30 divasathinullil marupadi nalkendathu nirbandham aanu. Vaikiyal ningalude apeksha raddakkapedum. Ningalkku itharam notice labhichittundo?')

duo('tmd135', 'salon_clinic', 'A', 'home', 'കമ്പനി പേര് കിട്ടി.\nബ്രാൻഡും സേഫ് ആണെന്ന്\nകരുതരുത്', [('A', 'wide', 'അരുണേ, ക്ലിനിക്കിന് ROC വഴി പേര് കിട്ടി. ഇനി ട്രേഡ്മാർക്ക് എന്തിനാ?'), ('V', 'V', 'സ്നേഹേ, കമ്പനി പേര് കിട്ടിയാൽ ബ്രാൻഡ് പേര് സുരക്ഷിതമാണെന്ന് അർത്ഥമില്ല.'), ('A', 'A', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ വേറെ രജിസ്റ്റർ ചെയ്യണം. എങ്കിലേ പേര് സ്വന്തമാകൂ.'), ('V', 'wide', 'കമ്പനി രജിസ്ട്രേഷൻ വേറെ, ബ്രാൻഡ് പ്രൊട്ടക്ഷൻ വേറെ. രണ്ടും ചെയ്യണം.')],
 'ബ്രാൻഡ് പേരിന്\nട്രേഡ്മാർക്ക് എടുക്കൂ', topics.CTAS['tm'][0], theme='faq',
 cap_ml='കമ്പനി പേര് രജിസ്റ്റർ ചെയ്തത് കൊണ്ട് മാത്രം നിങ്ങളുടെ ബ്രാൻഡ് പേര് സുരക്ഷിതമാകില്ല. ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ പ്രത്യേകം അപേക്ഷ നൽകണം. നിങ്ങളുടെ ബ്രാൻഡ് പേര് നിങ്ങൾ സ്വന്തമാക്കിയോ?',
 cap_en='Registering a company name does not automatically protect your brand name. You must file separately with the Trade Marks Registry. Have you secured your brand name yet?',
 cap_mg='Company peru register cheythathu kondu mathram ningalude brand peru safe aakilla. Trademark Registry-il prathyekam apeksha nalkanam. Ningalude brand peru ningal swanthamakkiyo?')

duo('tmd136', 'app_founder', 'A', 'library', 'ഗൾഫിൽ ബിസിനസ്സ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'അനൂപേ, നാട്ടിലെ ആപ്പിന്റെ ട്രേഡ്മാർക്ക് കൊണ്ട് ദുബായിൽ ബിസിനസ്സ് ചെയ്യാമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, ട്രേഡ്മാർക്ക് ഓരോ രാജ്യത്തും വെവ്വേറെ എടുക്കേണ്ടി വരും.'), ('A', 'A', 'ഇന്ത്യയിലെ രജിസ്ട്രേഷൻ ഇവിടെ മാത്രമേ സംരക്ഷണം നൽകുകയുള്ളൂ.'), ('V', 'wide', 'പുറത്ത് ബിസിനസ്സ് തുടങ്ങുമ്പോൾ അവിടെയും രജിസ്റ്റർ ചെയ്യാൻ മറക്കരുത്.')],
 'ഗൾഫിൽ ബിസിനസ്സ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ഇന്ത്യയിലെ ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ വിദേശ രാജ്യങ്ങളിൽ ബാധകമല്ല. ഓരോ രാജ്യത്തും പ്രത്യേകം ഫയൽ ചെയ്യണം. ഗൾഫിൽ ബിസിനസ്സ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Indian trademark registration is not valid in foreign countries. You must file separately in each country. Send this to a friend starting a business in the Gulf.',
 cap_mg='Indiayile trademark registration videsha raajyangalil baadhakamalla. Oro raajyathum prathyekam file cheyyanam. Gulf-il business thudangunna suhruthinu ithu ayachu kodukkoo.')

duo('tmt137', 'd2c_brand', 'A', 'classroom', '3 കാര്യം:\nട്രേഡ്മാർക്ക് എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ആദർശേ, ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ആദ്യത്തേത് കറക്റ്റ് ക്ലാസ്സ് തിരഞ്ഞെടുക്കുക. രണ്ടാമത് ലോഗോയും പേരും നോക്കുക.'), ('A', 'A', 'പിന്നെ 10 വർഷം കൂടുമ്പോൾ ഇത് പുതുക്കാൻ മറക്കരുത്. അത് നിർബന്ധമാണ്.'), ('V', 'wide', 'ഫയൽ ചെയ്താൽ ഉടൻ TM ഉപയോഗിക്കാം. 10 വർഷം കഴിഞ്ഞാൽ റിന്യൂ ചെയ്യണം.')],
 '10 വർഷം കൂടുമ്പോൾ\nപുതുക്കാൻ മറക്കരുത്', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് എടുക്കുമ്പോൾ ശരിയായ ക്ലാസ്സ് തിരഞ്ഞെടുക്കുന്നതും 10 വർഷം കൂടുമ്പോൾ പുതുക്കുന്നതും പ്രധാനമാണ്. നിങ്ങളുടെ ബ്രാൻഡ് ദീർഘകാലത്തേക്ക് സുരക്ഷിതമാക്കൂ. ഈ കാര്യങ്ങൾ നിങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Choosing the right class and renewing every 10 years are crucial for trademark protection. Secure your brand for the long term. Are you following these steps?',
 cap_mg='Trademark edukkuonbol shariyaya class thiranjedukkunnathum 10 varsham koodunbol puthukkunnathum pradhanamanu. Ningalude brand long term safe aakkoo. Ee karyangal ningal sradhikkarundo?')

