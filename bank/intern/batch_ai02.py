# intern: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ixd031', 'intern_ip', 'A', 'rooftop', 'ഇന്റേൺ ഉണ്ടാക്കിയ ലോഗോ അവൻ എടുത്തു!', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങൾക്കായി ചെയ്ത ഡിസൈൻ അവൻ പോർട്ട്ഫോളിയോയിൽ ഇട്ടു.'), ('V', 'V', 'ആര്യേ, അത് കുഴപ്പമാണോ?'), ('A', 'A', 'കരാറിൽ വർക്കിന്റെ ഉടമസ്ഥത ആരുടേതാണെന്ന് പറയണം.'), ('V', 'wide', 'രഹസ്യസ്വഭാവവും ഐ.പിയും കത്തിൽ എഴുതണം.')],
 'ഐ.പി കരാർ\nതുടക്കത്തിൽ തന്നെ ഒപ്പിടുക', topics.CTAS['intern'][0], theme='crm',
 cap_ml='ഇന്റേൺ ഉണ്ടാക്കുന്ന വർക്കിന്റെ ഉടമസ്ഥത ആർക്കാണ്? ഇന്റേൺഷിപ്പ് എന്ന കമന്റ് ചെയ്യൂ.',
 cap_en='Who owns the work created by an intern? Comment INTERNSHIP.',
 cap_mg='Intern undakkunna work-nte owner aranu? Comment INTERNSHIP.')

toon('ixx10', 'apprentice_trade', 'B', {'A': 'ലക്ഷ്മി', 'B': 'അമ്മൂമ്മ', 'C': 'അനു'}, 'അപ്രന്റിസിനെ എടുത്തു.\nകരാർ വാക്കാൽ\nഎങ്ങനെ ശരിയാക്കും?', [('A', 'അമ്മൂമ്മേ, അപ്രന്റിസിനെ എടുത്തു.\nകരാർ വാക്കാൽ മതിയോ?'), ('B', 'അനഘേ, അപ്രന്റിസ്ഷിപ്പ് പോർട്ടലിൽ\nകരാർ ഒപ്പിടണം.'), ('A', 'മറ്റെന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('B', 'നിശ്ചയിച്ച സ്റ്റൈപെൻഡ് കൃത്യമായി\nനൽകുക.')],
 {'title': 'അപ്രന്റിസ് നിയമങ്ങൾ', 'rows': [('പോർട്ടൽ', 'കരാർ രജിസ്റ്റർ ചെയ്യുക'), ('സ്റ്റൈപെൻഡ്', 'നിശ്ചിത തുക നൽകുക'), ('സഹായം', 'പദ്ധതി പ്രകാരം തുക നേടാം')], 'total': ('ശ്രദ്ധിക്കുക', 'കരാർ പ്രധാനം')},
 ['അപ്രന്റിസ്ഷിപ്പ് പോർട്ടലിൽ കരാർ ഒപ്പിടുക.', 'നിശ്ചയിച്ച സ്റ്റൈപെൻഡ് നൽകുക.'],
 'അപ്രന്റിസിന് കരാർ വേണം.\nസ്റ്റൈപെൻഡ് ഉറപ്പാക്കുക.', topics.CTAS['intern'][1], mentor='B', series='ലക്ഷ്മിയുടെ ഇന്റേണുകൾ', ep=10, next='ഐപിയും രഹസ്യസ്വഭാവവും', scene='office', theme='new',
 cap_ml='ലക്ഷ്മിയുടെ ഇന്റേണുകൾ, എപ്പിസോഡ് 10:\nഅപ്രന്റിസിനെ എടുക്കുമ്പോൾ പോർട്ടലിൽ കരാർ ചെയ്യേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം.\nഅപ്രന്റിസ് കരാറും സ്റ്റൈപെൻഡും എങ്ങനെ കൈകാര്യം ചെയ്യണം?\nഅടുത്ത എപ്പിസോഡ് മിസ് ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Lakshmiyude Internukal, episode 10:\nLearn how to register apprentice contracts on the portal.\nHow to manage apprentice agreements and stipend?\nFollow so you don't miss the next episode.",
 cap_mg='Lakshmiyude Internukal, episode 10:\nApprentice contract portal registartion tips.\nApprentice contract and stipend details.\nFollow cheyyoo.')

