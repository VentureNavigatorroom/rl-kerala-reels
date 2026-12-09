# web: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('wbd158', 'mvp_founder', 'A', 'rooftop', 'ആദ്യ ദിവസം തന്നെ വലിയ ആപ്പ് വേണ്ട!', [('A', 'wide', 'ശ്യാമേ, ആപ്പിൽ അമ്പത് ഫീച്ചറുകൾ വേണം, വലിയ പ്ലാനാണ്.'), ('V', 'V', 'ആര്യേ, പ്രധാന പ്രശ്നം പരിഹരിക്കുന്ന ചെറിയ പതിപ്പ് പോരേ?'), ('A', 'A', 'അങ്ങനെയും തുടങ്ങാൻ പറ്റുമോ?'), ('V', 'wide', 'അതാണ് MVP, ആദ്യം കസ്റ്റമർ ഉപയോഗിച്ച് പഠിക്കട്ടെ.')],
 'ചെറിയ രീതിയിൽ തുടങ്ങാം\nആവശ്യമനുസരിച്ച് വലുതാക്കാം', topics.CTAS['web'][0], theme='new',
 cap_ml='ആദ്യമേ എല്ലാ ഫീച്ചറുകളും ഉൾപ്പെടുത്തി വലിയ ആപ്പ് ഉണ്ടാക്കേണ്ടതില്ല. പ്രധാന പ്രശ്നം മാത്രം പരിഹരിക്കുന്ന MVP ഉണ്ടാക്കി ഉപഭോക്താക്കളുടെ അഭിപ്രായം അറിയാം. പിന്നീട് ആവശ്യമുള്ള ഫീച്ചറുകൾ ചേർത്താൽ മതി. നിങ്ങളുടെ ആപ്പ് ഐഡിയ എന്താണ്?',
 cap_en="You don't need a huge app with every feature on day one. Start with an MVP that solves the main problem and learn from early users. You can add more features later based on feedback. What is your app idea?",
 cap_mg='Aadhyame ella featuresum ullapeduthy valiya app undakkendathilla. Pradhana prashnam mathram pariherikkunna MVP undakki thudangam. Ningalude app idea enthaanu?')
