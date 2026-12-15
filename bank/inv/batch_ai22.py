# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd145', 'family_money', 'B', 'home', 'വീട്ടുകാർ തന്ന പണത്തിന് പേപ്പർ വേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്ന് കുറച്ചു പണം വാങ്ങി ബിസിനസ് തുടങ്ങി.'), ('V', 'V', 'സ്നേഹേ, അച്ഛൻ തന്ന പണത്തിന് എന്ത് പേപ്പർ?'), ('A', 'A', 'കുടുംബത്തിൽ നിന്നായാലും പണം നിക്ഷേപമാകുമ്പോൾ രേഖകൾ വേണം.'), ('V', 'wide', 'ഓഹരികളും കൃത്യമായ കരാറും ഇവിടെയും നിർബന്ധമാണ്.')],
 'കുടുംബത്തിന്റെ പണമായാലും\nകരാർ വേണം നിർബന്ധമായും', topics.CTAS['inv'][0], theme='crm',
 cap_ml='കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങിയാലും അത് നിക്ഷേപമാകുമ്പോൾ ഷെയറും കരാറും വേണം. സുഹൃത്തുക്കളുടെ കാര്യവും ഇതുപോലെയാണ്.',
 cap_en='Even money from family as investment requires shares and agreements. The same applies to friends.',
 cap_mg='Kudumbathil ninnu panam vangiyalum athu nishedhamakumbol share-um kararum venam. Suhruthukkalude karyavum ithupoleyanu.')

duo('vd146', 'angel', 'A', 'library', 'ഏഞ്ചൽ ടാക്സ് ഇനി ഇല്ലെന്നത് ശരിയോ', [('A', 'wide', 'അനൂപേ, പുതിയ നിക്ഷേപകൻ വലിയ തുക കമ്പനിയിലേക്ക് തരുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, നമുക്ക് ഇപ്പോൾ ഏഞ്ചൽ ടാക്സ് വരുമോ?'), ('A', 'A', 'സർക്കാർ ആ ടാക്സ് ഒഴിവാക്കിയിട്ടുണ്ട്.'), ('V', 'wide', 'എല്ലാ നിക്ഷേപകർക്കും ഈ ആനുകൂല്യം ബാധകമാണ്.')],
 'ഏഞ്ചൽ ടാക്സ് ഇല്ലാത്ത\nപുതിയ സാമ്പത്തിക വർഷം', topics.CTAS['inv'][1], theme='faq',
 cap_ml='എല്ലാ നിക്ഷേപകർക്കും ഏഞ്ചൽ ടാക്സ് ഒഴിവാക്കിയിട്ടുണ്ട്. പുതിയ നിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.',
 cap_en='Angel tax has been abolished for all investors. Know the new rules before proceeding.',
 cap_mg='Ella nishedhakarkkum angel tax ozhivaakittundu. Puthiya niyamangal arinju pravarthikkuka.')
