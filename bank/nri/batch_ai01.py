# nri: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('pvd103', 'family_business_nri', 'B', 'office', 'സഹോദരൻ ദുബായിൽ നിന്ന് ഷെയർ വാങ്ങി!', [('A', 'wide', 'രാഹുലേ, എന്റെ കമ്പനിയിൽ സഹോദരൻ ദുബായിൽ നിന്ന് പണം മുടക്കി ഷെയർ എടുത്തു.'), ('V', 'V', 'നേഹ, അതിന് RBI ഫോം വല്ലതും നൽകിയോ?'), ('A', 'A', 'ഇല്ല, ഷെയർ കൊടുത്താൽ പോരേ? ഫോം ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'പുതിയ ഷെയർ നൽകിയാൽ 30 ദിവസത്തിനകം FC-GPR ഫയൽ ചെയ്യണം.')],
 'വിദേശത്ത് നിന്ന് ഷെയർ എടുത്താൽ\nFC-GPR ഫയൽ ചെയ്യാൻ മറക്കരുത്.', topics.CTAS['nri'][0], theme='crm',
 cap_ml='വിദേശത്തുള്ള പ്രവാസികൾ ഇന്ത്യൻ കമ്പനിയിൽ ഷെയർ നിക്ഷേപം നടത്തുമ്പോൾ FEMA നിയമങ്ങൾ പാലിക്കേണ്ടതുണ്ട്. ഷെയർ നൽകി 30 ദിവസത്തിനുള്ളിൽ FC-GPR ഫയൽ ചെയ്യണം. നിങ്ങളുടെ കമ്പനിയിൽ NRI നിക്ഷേപം ഉണ്ടോ?',
 cap_en='When non-residents invest in an Indian company by acquiring fresh shares, FEMA compliance is mandatory. FC-GPR must be filed within 30 days of share allotment. Does your company have NRI investment?',
 cap_mg='Videshathulla pravasikal Indian company-il share nikeshabam nadathumbol FEMA rules paalikkaanam. Share nalki 30 divasathinullil FC-GPR file cheyyaanam. Ningalude company-il NRI investment undo?')
