# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vt152', 'nri_investor', 'A', 'office', 'പി.എ എസ്-ത്രി ഫയൽ ചെയ്യാതെ പണം തൊടരുത്', [('A', 'wide', 'രാഹുലേ, നിക്ഷേപത്തിന്റെ പണം അക്കൗണ്ടിൽ വന്നു കഴിഞ്ഞു.'), ('V', 'V', 'നേഹ, എന്നാൽ പിന്നെ ആ പണം ഉടൻ എടുത്തോളൂ.'), ('A', 'A', 'പാടില്ല, പി.എ എസ്-ത്രി ഫയൽ ചെയ്യുന്നത് വരെ ആ പണം ഉപയോഗിക്കാൻ പാടില്ല.'), ('V', 'wide', 'നിയമം തെറ്റിച്ചാൽ വലിയ പ്രശ്നമാകും.')],
 'ഫയലിംഗ് പൂർത്തിയാക്കാതെ\nനിക്ഷേപ തുക ഉപയോഗിക്കരുത്.', topics.CTAS['inv'][1], theme='tip',
 cap_ml='പ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റിൽ നിക്ഷേപ തുക അക്കൗണ്ടിൽ വന്നതിന് ശേഷം പി.എ എസ്-ത്രി ഫോർ ഫയൽ ചെയ്യുന്നത് വരെ ആ പണം ബിസിനസ്സിനായി ഉപയോഗിക്കാൻ നിയമപരമായി അനുവാദമില്ല. ഈ സുപ്രധാന നിയമം എല്ലാ സ്ഥാപകരും അറിഞ്ഞിരിക്കണം.',
 cap_en='In private placement, investment money received in the bank account cannot be used until the PAS-3 form is filed. Founders must keep this crucial compliance rule in mind.',
 cap_mg='Private placementil nishadpa thuka accountil vannathinu sesham PAS-3 form file cheyyunnathu vare aa panam businessinayi upayogikkan niyamaparamaaya anumatiyilla.')
