# Trademark batch 09 (1 Dec, 04:17 run). "What is X?" explainers for glossary terms: Trade Marks Registry, Trade Marks
# Journal, opposition, objection vs opposition, trademark class. Facts only from topics.FACTS_TM. Never fees, never a promise of registration.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_TRADEMARK, CTA_BRAND = topics.CTA_TRADEMARK, topics.CTA_BRAND

duo("tmd013", "d2c_brand", "A", "library", "\"ട്രേഡ്മാർക്ക്\nരജിസ്ട്രി? അത്\nഏത് ഓഫീസാ?\"", [
 ("A","wide","അനൂപേ, ഹെയർ ഓയിൽ ബ്രാൻഡിന്റെ മെയിലിൽ 'ട്രേഡ് മാർക്ക്സ് രജിസ്ട്രി' എന്ന്. അത് പഞ്ചായത്ത് ഓഫീസ് പോലെ വല്ലതുമാണോ?"),
 ("V","V","ഗ്രീഷ്മേ, അല്ല. ബ്രാൻഡ് പേരുകൾ രജിസ്റ്റർ ചെയ്യുന്ന സർക്കാർ ഓഫീസാണ് ട്രേഡ് മാർക്ക്സ് രജിസ്ട്രി."),
 ("A","A","അപ്പോ ഒബ്ജക്ഷനും അവിടുന്നാണോ?"),
 ("V","V","അതെ. ഫയൽ ചെയ്യുന്നതും, ചോദ്യം വരുന്നതും, മറുപടി കൊടുക്കുന്നതും എല്ലാം അവിടേക്കാണ്."),
 ("A","wide","അപ്പോ ആ മെയിൽ പരസ്യമല്ല, ഒരു ചോദ്യമാണ്."),
 ("V","wide","ബ്രാൻഡിന്റെ ഓഫീസ് രജിസ്ട്രിയാണ്.")],
 "ബ്രാൻഡിന്റെ ഓഫീസ്\nരജിസ്ട്രി", CTA_TRADEMARK, theme="new",
 cap_ml="ട്രേഡ് മാർക്ക്സ് രജിസ്ട്രി എന്നാൽ ബ്രാൻഡ് പേരുകൾ രജിസ്റ്റർ ചെയ്യുന്ന സർക്കാർ ഓഫീസ്. ഫയലിംഗും ഒബ്ജക്ഷനും മറുപടിയും അവിടെയാണ്. രജിസ്ട്രിയിൽ നിന്ന് മെയിൽ വന്നാൽ തുറന്ന് വായിക്കൂ. നിങ്ങൾക്ക് മെയിൽ വന്നോ?",
 cap_en="The Trade Marks Registry is the government office that registers brand names. Filing, objections and replies all go through it. If a mail from the Registry arrives, open and read it. Got one?",
 cap_mg="Trade Marks Registry ennaal brand perukal register cheyyunna sarkkar office. Filing-um objection-um marupadiyum avideyaanu. Registry-il ninnu mail vannaal thurannu vaayikkoo. Ningalkku mail vanno?")

duo("tmd014", "food_brand", "B", "classroom", "\"ബ്രാൻഡ് ജേണലിൽ\nവന്നു. പത്രത്തിൽ\nവാർത്തയായോ?\"", [
 ("A","wide","ആദർശേ, ചമ്മന്തിപ്പൊടി ബ്രാൻഡ് ജേണലിൽ വന്നു എന്ന് മെസേജ്. പത്രത്തിലാണോ?"),
 ("V","V","നിമ്മീ, പത്രമല്ല. ട്രേഡ്മാർക്ക് ജേണൽ എന്നാൽ രജിസ്ട്രി ബ്രാൻഡുകൾ പ്രസിദ്ധീകരിക്കുന്ന ഔദ്യോഗിക പട്ടിക."),
 ("A","A","എന്തിനാ അത് പ്രസിദ്ധീകരിക്കുന്നത്?"),
 ("V","V","ആർക്കെങ്കിലും എതിർപ്പുണ്ടെങ്കിൽ പറയാൻ. പ്രസിദ്ധീകരിച്ച ദിവസം മുതൽ 4 മാസം അതിനുള്ള സമയമാണ്."),
 ("A","wide","അപ്പോ ജേണലിൽ വന്നാൽ പാർട്ടി അല്ല, കാത്തിരിപ്പ്."),
 ("V","wide","ജേണൽ ഫിനിഷ് ലൈൻ അല്ല.")],
 "ജേണൽ ഫിനിഷ്\nലൈൻ അല്ല", CTA_BRAND, theme="faq",
 cap_ml="ട്രേഡ്മാർക്ക് ജേണൽ എന്നാൽ രജിസ്ട്രി ബ്രാൻഡുകൾ പ്രസിദ്ധീകരിക്കുന്ന ഔദ്യോഗിക പട്ടിക. പ്രസിദ്ധീകരിച്ച് 4 മാസത്തിനുള്ളിൽ ആർക്കും എതിർക്കാം. അതുകൊണ്ട് ജേണലിൽ വന്നാൽ രജിസ്ട്രേഷൻ ആയിട്ടില്ല. നിങ്ങളുടെ ബ്രാൻഡ് ജേണലിൽ വന്നോ?",
 cap_en="The Trade Marks Journal is the official list where the Registry publishes brands. For 4 months after publication anyone can oppose. So appearing in the journal is not registration yet. Is your brand in the journal?",
 cap_mg="Trademark journal ennaal Registry brand-ukal prasidheekarikkunna official pattika. Prasidheekarichu 4 maasathinullil aarkkum ethirkkaam. Journal-il vannaal registration aayittilla. Ningalude brand journal-il vanno?")

duo("tmd015", "copied_brand", "A", "metro", "\"ഓപ്പോസിഷൻ\nഫയൽ ചെയ്തു എന്ന്.\nരാഷ്ട്രീയമാണോ?\"", [
 ("A","wide","കിരണേ, ഞങ്ങളുടെ കോഫി ബ്രാൻഡിനെതിരെ ഓപ്പോസിഷൻ. ഇത് ഏത് പാർട്ടിയാ?"),
 ("V","V","അഞ്ജലീ, പാർട്ടിയല്ല. ഓപ്പോസിഷൻ എന്നാൽ മറ്റൊരാൾ നിങ്ങളുടെ ട്രേഡ്മാർക്കിനെ എതിർത്ത് കൊടുക്കുന്ന പരാതി."),
 ("A","A","അവർക്ക് അതിന് അവകാശമുണ്ടോ?"),
 ("V","V","ജേണലിൽ വന്ന് 4 മാസത്തിനുള്ളിൽ ആർക്കും ഫയൽ ചെയ്യാം. അവരുടെ പേരുമായി സാമ്യമുണ്ടെന്ന് തോന്നിയാൽ."),
 ("A","wide","അപ്പോ ഇനി എന്റെ ഭാഗം രേഖകളോടെ പറയണം."),
 ("V","wide","എതിർപ്പ് വന്നാൽ തെളിവ് കൊണ്ട് മറുപടി.")],
 "എതിർപ്പ് വന്നാൽ\nതെളിവ് കൊണ്ട് മറുപടി", CTA_BRAND, theme="faq",
 cap_ml="ട്രേഡ്മാർക്ക് ഓപ്പോസിഷൻ എന്നാൽ മറ്റൊരാൾ നിങ്ങളുടെ ബ്രാൻഡിനെ എതിർത്ത് കൊടുക്കുന്ന പരാതി. ജേണലിൽ പ്രസിദ്ധീകരിച്ച് 4 മാസത്തിനുള്ളിൽ ഫയൽ ചെയ്യാം. എപ്പോൾ മുതൽ ബ്രാൻഡ് ഉപയോഗിക്കുന്നു എന്നതിന്റെ രേഖകൾ സൂക്ഷിക്കൂ. നിങ്ങൾ സൂക്ഷിക്കുന്നുണ്ടോ?",
 cap_en="A trademark opposition is a complaint someone files against your brand. It can be filed within 4 months of journal publication. Keep records of when you started using your brand. Do you keep them?",
 cap_mg="Trademark opposition ennaal mattoraal ningalude brand-ine ethirthu kodukkunna paraathi. Journal-il prasidheekarichu 4 maasathinullil file cheyyaam. Brand upayogikkunnathinte rekhakal sookshikkoo. Sookshikkunnundo?")

duo("tmd016", "salon_clinic", "B", "bakery", "ഒബ്ജക്ഷനും\nഓപ്പോസിഷനും\nഒന്നാണെന്ന് കരുതി", [
 ("A","wide","സാബൂ, ഒബ്ജക്ഷനും ഓപ്പോസിഷനും ഒന്നല്ലേ? രണ്ടിലും 'ഓ' ഉണ്ടല്ലോ."),
 ("V","V","ജിഷേ, ഒബ്ജക്ഷൻ രജിസ്ട്രി ചോദിക്കുന്ന ചോദ്യം. മറുപടി 30 ദിവസത്തിനുള്ളിൽ."),
 ("A","A","അപ്പോ ഓപ്പോസിഷൻ?"),
 ("V","V","അത് വേറൊരാളുടെ എതിർപ്പ്. ജേണലിൽ വന്ന് 4 മാസത്തിനുള്ളിൽ അവർക്ക് ഫയൽ ചെയ്യാം."),
 ("A","wide","അപ്പോ ഒന്ന് ഓഫീസിന്റെ ചോദ്യം, മറ്റേത് എതിരാളിയുടെ പരാതി."),
 ("V","wide","ചോദ്യത്തിന് 30, എതിർപ്പിന് 4 മാസം.")],
 "ചോദ്യത്തിന് 30,\nഎതിർപ്പിന് 4 മാസം", CTA_TRADEMARK, theme="faq",
 cap_ml="ഒബ്ജക്ഷൻ: ട്രേഡ് മാർക്ക്സ് രജിസ്ട്രിയുടെ ചോദ്യം, മറുപടി 30 ദിവസത്തിനുള്ളിൽ. ഓപ്പോസിഷൻ: വേറൊരാളുടെ എതിർപ്പ്, ജേണലിൽ വന്ന് 4 മാസത്തിനുള്ളിൽ. രണ്ടും രണ്ടാണ്. ഇത് അറിയാമായിരുന്നോ?",
 cap_en="Objection: a question from the Trade Marks Registry, reply within 30 days. Opposition: a complaint by someone else, within 4 months of journal publication. Two different things. Did you know?",
 cap_mg="Objection: Trade Marks Registry-yude chodyam, marupadi 30 divasathinullil. Opposition: veroraalude ethirppu, journal-il vannu 4 maasathinullil. Randum randaanu. Ithu ariyaamaayirunno?")

duo("tmd017", "food_brand", "C", "kitchen", "\"ക്ലാസ് 45 ഉണ്ട്.\nഎല്ലാത്തിലും ഫയൽ\nചെയ്യണോ?\"", [
 ("A","wide","രാജേഷേ, ഹോം മെയ്ഡ് ജാമിന് ട്രേഡ്മാർക്ക്. 45 ക്ലാസ് ഉണ്ടെന്ന്. എല്ലാത്തിലും ഫയൽ ചെയ്യണോ?"),
 ("V","V","ബിന്ദൂ, ക്ലാസ് എന്നാൽ സാധനങ്ങളും സേവനങ്ങളും തരം തിരിച്ച 45 കള്ളികൾ. ഭക്ഷണം ഒന്നിൽ, തുണി വേറൊന്നിൽ."),
 ("A","A","അപ്പോ ഞാൻ ഏതിൽ?"),
 ("V","V","നീ വിൽക്കുന്ന സാധനത്തിന്റെ ക്ലാസിൽ. നാളെ കഫേ തുടങ്ങിയാൽ ആ സേവനത്തിന്റെ ക്ലാസും നോക്കണം."),
 ("A","wide","അപ്പോ അലമാരയിലെ ജാറുകൾ പോലെ, ഓരോന്നിനും അതിന്റെ കള്ളി."),
 ("V","wide","വിൽക്കുന്നത് നോക്കി ക്ലാസ്.")],
 "വിൽക്കുന്നത്\nനോക്കി ക്ലാസ്", CTA_BRAND, theme="faq",
 cap_ml="ട്രേഡ്മാർക്ക് ക്ലാസ് എന്നാൽ സാധനങ്ങളും സേവനങ്ങളും തരം തിരിച്ച 45 വിഭാഗങ്ങൾ. നിങ്ങൾ വിൽക്കുന്നതിന്റെ ക്ലാസിലാണ് ഫയൽ ചെയ്യേണ്ടത്; പുതിയ ഉൽപ്പന്നം വന്നാൽ അതിന്റെ ക്ലാസും നോക്കണം. നിങ്ങളുടെ ബ്രാൻഡ് ഏത് ക്ലാസിൽ?",
 cap_en="A trademark class is one of 45 groups that sort goods and services. File in the class of what you actually sell; when you add a new product or service, check its class too. Which class is your brand in?",
 cap_mg="Trademark class ennaal saadhanangalum sevanangalum tharam thiricha 45 vibhaagangal. Ningal vilkkunnathinte class-il file cheyyanam; puthiya product vannaal athinte class-um nokkanam. Ningalude brand ethu class-il?")
