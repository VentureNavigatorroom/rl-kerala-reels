# cap: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ctd114', 'share_transfer', 'A', 'rooftop', 'പുതിയ ഷെയർ കൊടുത്താൽ PAS-3 ഫോം അയച്ചോ?', [('A', 'wide', 'ശ്യാമേ, പുതിയ ഷെയർ അലോട്ട് ചെയ്താൽ ROC യിൽ വിവരമറിയിക്കണം.'), ('V', 'V', 'ആര്യേ, അതിന് ഏത് ഫോം ആണ് നൽകേണ്ടത്?'), ('A', 'A', 'അലോട്ട്മെന്റ് കഴിഞ്ഞ് PAS-3 ഫോം ഫയൽ ചെയ്യേണ്ടതുണ്ട്.'), ('V', 'wide', 'നിയമപരമായ നടപടികൾ കൃത്യമായി പൂർത്തിയാക്കാൻ ഇത് നിർബന്ധമാണ്.')],
 'ഷെയർ നൽകിയാൽ\nPAS-3 ഫയൽ ചെയ്യണം', topics.CTAS['cap'][1], theme='new',
 cap_ml='കമ്പനിയിൽ പുതിയ ഷെയറുകൾ അലോട്ട് ചെയ്യുമ്പോൾ ROC യിൽ PAS-3 ഫോം സമർപ്പിക്കണം. ഷെയർ അലോട്ട്മെന്റ് വിവരങ്ങൾ കമ്പനി നിയമപ്രകാരം അറിയിക്കാൻ ഇത് ആവശ്യമാണ്. കൃത്യസമയത്ത് ഇത് ഫയൽ ചെയ്യുന്നത് ഭാവി ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കും. ഈ ഫോം സമർപ്പിക്കാൻ വിട്ടുപോയിട്ടുണ്ടോ?',
 cap_en='When new shares are allotted, Form PAS-3 must be filed with the ROC. This form records the return of allotment under company regulations. Timely filing ensures legal compliance. Have you filed all your allotment forms on time?',
 cap_mg='Companyil puthiya shareugal allot cheyyumbol ROC yil PAS-3 form samarpikkanam. Share allotment vivarangal company niyamaprakaram ariyikkaan ithu aavashyamanu. Krithyasamayathu ithu file cheyyunnathu bhaavi buddhimmuttukal ozhivakkum. Ee form samarpikkan vittupoyittundo?')
