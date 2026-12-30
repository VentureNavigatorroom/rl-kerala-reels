# acc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd241', 'nil_filer', 'A', 'home', 'കച്ചവടം പൂട്ടിയാൽ\nGST റദ്ദാക്കണോ?', [('A', 'wide', 'അരുണേ, ബിസിനസ് നിർത്തി, ഇനി GST റിട്ടേൺ ഒന്നും വേണ്ടല്ലോ?'), ('V', 'V', 'സ്നേഹേ, അല്ല, രജിസ്ട്രേഷൻ ഔദ്യോഗികമായി റദ്ദാക്കുന്നത് വരെ ചെയ്യണം.'), ('A', 'A', 'അല്ലെങ്കിൽ ഓരോ മാസവും ലേറ്റ് ഫീ വന്നുകൊണ്ടിരിക്കും.'), ('V', 'wide', 'പൂട്ടിയാലും കണക്കുകൾ കൃത്യമായി ക്ലോസ് ചെയ്യണം.')],
 'റദ്ദാക്കുന്നത് വരെ\nറിട്ടേൺ നൽകണം', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ബിസിനസ് നിർത്തിയാലും GST രജിസ്ട്രേഷൻ റദ്ദാക്കുന്നത് വരെ റിട്ടേൺ നൽകണം. ഇല്ലെങ്കിൽ ഓരോ ദിവസവും ലേറ്റ് ഫീ കൂടിക്കൊണ്ടിരിക്കും. കൃത്യമായ നടപടികൾ സ്വീകരിക്കാൻ ശ്രദ്ധിക്കുമല്ലോ?',
 cap_en='Even if you stop your business, you must file GST returns until the registration is officially cancelled. Otherwise, late fees will keep accumulating. Ensure you close the process correctly.',
 cap_mg='Business nirthiyalum GST registration raddakkunnathu vare return nalkanam. Illengil oro divasavum late fee koodikkondirikkum. Krithyamaya nadapadikal sweekarikkan sradhikkumallo?')

