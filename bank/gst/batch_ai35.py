# gst: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd281', 'service_pro', 'B', 'metro', 'GST റിട്ടേൺ 3 വർഷം വൈകിയാൽ?\nപൂർണ്ണമായും നഷ്ടമാണോ?', [('A', 'wide', 'കിരണേ, 3 വർഷത്തിൽ കൂടുതൽ വൈകിയാൽ GST റിട്ടേൺ സമർപ്പിക്കാൻ പോർട്ടൽ അനുവദിക്കില്ല.'), ('V', 'V', 'അഞ്ജലീ, എങ്കിൽ ആ ടാക്സ് ഫയൽ ചെയ്യാൻ മാർഗ്ഗമില്ലേ?'), ('A', 'A', "GSTN പോർട്ടലിൽ 'Application for Unbarring Returns' എന്ന ഓപ്ഷൻ ഉണ്ട്."), ('V', 'wide', 'ഓഫീസർ അനുവദിച്ചാൽ മാത്രമേ റിട്ടേൺ ഫയൽ ചെയ്യാനാകൂ; ഓട്ടോമാറ്റിക് അല്ല.')],
 'Unbarring application\nഅനുവദിക്കപ്പെടണം', topics.CTAS['gst'][0], theme='new',
 cap_ml="GST റിട്ടേൺ സമർപ്പിക്കാൻ 3 വർഷത്തിലേറെ വൈകിയാൽ പോർട്ടൽ ലോക്ക് ചെയ്യപ്പെടുന്നു. എന്നാൽ, 'Application for Unbarring Returns' എന്ന പ്രത്യേക അപേക്ഷ വഴി ഓഫീസറുടെ അനുമതിയോടെ റിട്ടേൺ ഫയൽ ചെയ്യാമെന്ന് ഇപ്പോൾ അനുവദിക്കുന്നു. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇത്തരം ബാക്കി റിട്ടേണുകളുണ്ടോ?",
 cap_en="If you are late by more than 3 years, the GST portal blocks your returns. However, you can now apply for 'Unbarring Returns' to get permission from the officer to file them. It is not automatic. Do you have any pending old returns?",
 cap_mg="GST return samarpikkun 3 varsham-ilerai vaikiyaal portal lock cheythpeyundoo. Ennaale, 'Application for Unbarring Returns' enna prathyaka apeksha vazhiye office-ude inumthiyoe return file cheyyammunnu ippole anuvadikkunoo. Ninge business-il itharamma baki returnukalundo?")

duo('gd282', 'new_company', 'B', 'classroom', 'GST അപേക്ഷ നിർത്തി. REG-03 നോട്ടീസ്.\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'ആദർശേ, GST രജിസ്ട്രേഷൻ അപേക്ഷയിൽ ചോദ്യം ഉണ്ടെങ്കിൽ REG-03 നോട്ടീസ് ലഭിക്കും.'), ('V', 'V', 'നിമ്മീ, എത്ര സമയം ഉണ്ട് മറുപടി നൽകാൻ?'), ('A', 'A', 'REG-04 ഫോമിലൂടെ 7 വർക്കിംഗ് ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം.'), ('V', 'wide', 'മറുപടി നൽകിയാൽ 7 ദിവസത്തിനുള്ളിൽ തീരുമാനം വരും.')],
 '7 ദിവസത്തിനുള്ളിൽ\nREG-04 ഫയൽ ചെയ്യൂ', topics.CTAS['gst'][0], theme='faq',
 cap_ml='GST രജിസ്ട്രേഷൻ നടത്തുമ്പോൾ ഓഫീസർ ചോദ്യം ഉയർത്തിയാൽ REG-03 നോട്ടീസ് ലഭിക്കും. ഇതിന് 7 വർക്കിംഗ് ദിവസത്തിനുള്ളിൽ REG-04 ഫോമിലൂടെ മറുപടി നൽകണം. മറുപടി നൽകിയ ശേഷം 7 ദിവസത്തിനുള്ളിൽ തീരുമാനം ഉണ്ടാകും. നിങ്ങളുടെ അപേക്ഷയിൽ നോട്ടീസ് ലഭിച്ചിട്ടുണ്ടോ?',
 cap_en='If the GST officer raises a query, you will receive a REG-03 notice. You must reply using Form REG-04 within 7 working days. After your reply, the decision is made within another 7 days. Have you received any notice on your application?',
 cap_mg='GST registration nadathumbol officer chodya uthriyila REG-03 notice labikkum. Ithinu 7 working day-unnilil REG-04 form-ilu mareupadi nalakangalum. Mareupadi nalakkiya shesham 7 day-unnilil thiramadam undaakum. Ninge apekshayiil notice labicchittundo?')
