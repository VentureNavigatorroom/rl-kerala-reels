# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd244', 'mudra_dpr', 'B', 'rooftop', 'മുദ്ര ലോണിനും ഡി.പി.ആർ ആവശ്യമുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, ചെറുകിട ബിസിനസിന് മുദ്ര ലോൺ എടുക്കാൻ പദ്ധതി റിപ്പോർട്ട് ആവശ്യമാണ്.'), ('V', 'V', 'ആര്യേ, ചെറിയ തുകയല്ലേ, അപ്പോഴും ഇത് വേണോ?'), ('A', 'A', 'ബിസിനസ് പ്ലാനും ചെലവുകളും കാണിക്കാൻ റിപ്പോർട്ട് വേണം.'), ('V', 'wide', 'വളർച്ച മുൻകൂട്ടി കാണാൻ ഇത് ബാങ്കിനെ സഹായിക്കും.')],
 'ചെറുകിട സംരംഭങ്ങൾക്കും\nറിപ്പോർട്ട് പ്രധാനം', topics.CTAS['dpr'][1], theme='new',
 cap_ml='മുദ്ര ലോൺ എടുക്കുമ്പോൾ പ്രൊജക്ട് റിപ്പോർട്ട് എത്രത്തോളം ആവശ്യമാണെന്ന് അറിയാം.',
 cap_en='Understand if a project report is necessary for Mudra loans.',
 cap_mg='Mudra loan edukumbol project report ethrayolam avashyamannu ariyam.')

duo('dpd246', 'working_capital', 'B', 'metro', 'സി.എം.എ ഡാറ്റ എന്താണെന്ന് അറിയാമോ?', [('A', 'wide', 'കിരണേ, വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിന് ബാങ്ക് സി.എം.എ ഡാറ്റ ചോദിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇത് സാധാരണ പ്രൊജക്ട് റിപ്പോർട്ടിൽ നിന്ന് വ്യത്യാസമുണ്ടോ?'), ('A', 'A', 'സാമ്പത്തിക പ്രൊജക്ഷനുകളും ഫണ്ട് ഫ്ലോയും ഇതിൽ വരും.'), ('V', 'wide', 'കണക്കുകൾ ഒന്നിച്ച് പരിശോധിക്കാൻ ഇത് ബാങ്കിനെ സഹായിക്കും.')],
 'സാമ്പത്തിക കണക്കുകൾ\nകൃത്യമായി നൽകുക', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുകൾക്ക് ചോദിക്കുന്ന സി.എം.എ ഡാറ്റയെക്കുറിച്ച് അറിയാം.',
 cap_en='Know about CMA data requested for working capital loans.',
 cap_mg='Working capital loanukalku chodikkunna CMA data-yeppatri ariyam.')
