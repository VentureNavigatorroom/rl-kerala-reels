# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd180', 'insta_only', 'A', 'office', 'ഇൻസ്റ്റഗ്രാം പേജ് മാത്രമാണോ ബിസിനസ്?', [('A', 'wide', 'രാഹുലേ, ഇൻസ്റ്റഗ്രാം പേജ് മാത്രമാണ് കയ്യിലുള്ളത്.'), ('V', 'V', 'നേഹ, അത് പോയാൽ പിന്നെ എന്ത് ചെയ്യും?'), ('A', 'A', 'പേജ് നഷ്ടപ്പെട്ടാൽ കസ്റ്റമേഴ്സിനെ കിട്ടില്ല.'), ('V', 'wide', 'സ്വന്തമായി വെബ്സൈറ്റ് ഉള്ളതാണ് സുരക്ഷിതം.')],
 'ഡിജിറ്റൽ പേജുകൾ മാറും\nവെബ്സൈറ്റ് സ്വന്തമാണ്', topics.CTAS['web'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം ആശ്രയിച്ച് ബിസിനസ് നടത്തുമ്പോൾ ഉള്ള അപകടങ്ങളെക്കുറിച്ച് അറിയാമോ? സ്വന്തമായി ഒരു വെബ്സൈറ്റ് ഉള്ളതിന്റെ പ്രാധാന്യം എന്താണ്?',
 cap_en='Are you relying only on an Instagram page for your business? Discover why having your own website keeps you secure.',
 cap_mg='Instagram page mathram vechu business nadathunnathil ulla avakashangal enthanu? Oru website enthu kondu nallathaanu?')

duo('wbd182', 'app_idea', 'B', 'rooftop', 'ആദ്യം വെബ്സൈറ്റ് വേണോ ആപ്പ് വേണോ?', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ് തുടങ്ങുമ്പോൾ വലിയ ആപ്പ് വേണമെന്ന് തോന്നും.'), ('V', 'V', 'ആര്യേ, രണ്ടും ഒരുമിച്ച് വേണോ?'), ('A', 'A', 'ആവശ്യത്തിന് അനുസരിച്ച് ചെറിയ രീതിയിൽ തുടങ്ങാം.'), ('V', 'wide', 'ആദ്യം വെബ്സൈറ്റോ ചെറുതോ ആയ MVP ചെയ്യാം.')],
 'ആദ്യം ചെറിയ പതിപ്പ്\nപിന്നെ വലുതാക്കാം', topics.CTAS['web'][1], theme='new',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ ആദ്യം വെബ്സൈറ്റ് വേണോ അതോ ആപ്പ് വേണോ എന്ന് ആശയക്കുഴപ്പമുണ്ടോ? ഏറ്റവും ചെറിയ പതിപ്പിൽ നിന്ന് എങ്ങനെ തുടങ്ങാം?',
 cap_en='Confused whether to build a website or an app when starting your business? Learn how to start with the smallest version.',
 cap_mg='Business thudangumbol adhyam website veno app veno ennu aashayakuzhappamundo? Ettavum cheriya pathippil ninnu engane thudangam?')

duo('wbt185', 'mvp_founder', 'A', 'gym', '3 കാര്യം: വെബ്സൈറ്റ് തുടങ്ങും മുമ്പ്', [('A', 'wide', 'ജസ്റ്റിനേ, വെബ്സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'റിയാ, എന്തൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('A', 'A', 'ഡൊമെയ്ൻ പേര്, കോൺടാക്റ്റ് വിവരങ്ങൾ, സ്പീഡ്.'), ('V', 'wide', 'ഇവ കൃത്യമായാൽ കസ്റ്റമർക്ക് വിശ്വാസം കൂടും.')],
 'വിശ്വാസം തരും പേജുകൾ\nബിസിനസ് വളരും', topics.CTAS['web'][1], theme='tip',
 cap_ml='ഒരു പുതിയ വെബ്സൈറ്റ് ലൈവ് ആക്കും മുമ്പ് ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ ചെറിയ കാര്യങ്ങൾ ബിസിനസിനെ എങ്ങനെ ബാധിക്കുന്നു?',
 cap_en='What are the three important things to check before launching a website? See how these small details impact your business.',
 cap_mg='Oru puthiya website live aakkum mumb shradhenda pradhanapetta moonu karyangal enthenthu? Ee cheriya karyangal business-ine engane badhikkunnu?')

