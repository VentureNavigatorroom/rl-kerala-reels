# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd041', 'selling_business', 'A', 'hospital', 'വലിയ ടെൻഡർ കിട്ടാൻ ഈ രേഖകൾ വേണം!', [('A', 'wide', 'ജോസഫേ, വലിയ ക്ലയന്റുകളുമായോ സർക്കാരുമായോ ഉള്ള കരാറുകൾക്ക് ഡാറ്റ റൂം വേണം.'), ('V', 'V', 'ലക്ഷ്മീ, പെട്ടെന്ന് രേഖകൾ ചോദിച്ചാൽ അപ്പോൾ തിരഞ്ഞുപിടിക്കാൻ പറ്റില്ല.'), ('A', 'A', 'ആവശ്യമായ എല്ലാ സർട്ടിഫിക്കറ്റുകളും കമ്പനി രേഖകളും ഒന്നിച്ച് വെക്കണം.'), ('V', 'wide', 'സമയബന്ധിതമായി രേഖകൾ നൽകിയാൽ അവസരങ്ങൾ നഷ്ടപ്പെടില്ല.')],
 'സമയത്തിന് നൽകാം\nമികച്ച അവസരങ്ങൾ', topics.CTAS['dr'][1], theme='crm',
 cap_ml='വലിയ ടെൻഡറുകൾക്കും ഗ്രാന്റുകൾക്കും അപേക്ഷിക്കുമ്പോൾ കൃത്യമായ രേഖകൾ സമർപ്പിക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയൂ.',
 cap_en='Learn how proper document organisation helps you apply for major tenders and grants on time.',
 cap_mg='Valiya tendersinum grantsinum abeshikkumbol krithyamaayi rekakal samarpikkendathu enganeyennu ariyoo.')
